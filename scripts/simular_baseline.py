"""Simula a linha de base (sem solução) da jornada até o primeiro uso do cartão.

Todos os números são ILUSTRATIVOS. Os parâmetros vêm das pesquisas do estudo
quando há evidência pública, e de suposições declaradas quando não há
(ver docs/1-descoberta/06-metricas.md, tabela de parâmetros).

Uso: python3 scripts/simular_baseline.py  (gera data/sintetico/baseline.csv)
"""
import csv
import json
import random
from collections import Counter
from pathlib import Path

SEMENTE = 2026
N_CARTOES = 10_000  # cartões enviados em um mês (suposição de escala)

# --- Parâmetros (S = suposição, E = ancorado em evidência pública) ---
P_BENEFICIO = 0.20            # E: 1,7 milhão de 8,3 milhões de clientes recebem o benefício no banco (Finsiders, 13/11/2026)
P_EMPRESTIMO_SEM_PEDIDO = 0.30  # S: cartões do empréstimo enviados sem o cliente pedir
P_NAO_ENTREGUE = 0.04         # S: cartão que não chega em 30 dias
P_ENTREGA_ATRASADA = 0.15     # S: cartão que chega com atraso (15 a 25 dias); conta como barreira de recebimento
DIAS_ENTREGA_ATRASADA = (15, 25)
P_SEM_APP_BENEFICIO = 0.50    # S: titular do benefício sem conta e sem app
P_TENTA_SEM_QUERER = 0.10     # S: quem não pediu o cartão e mesmo assim tenta desbloquear

# Primeiro canal tentado (S), por tipo de cartão
CANAL_INICIAL = {
    "beneficio": {"loja": 0.45, "app": 0.50, "telefone": 0.05},
    "emprestimo": {"app": 0.85, "telefone": 0.10, "loja": 0.05},
}
# Chance de o desbloqueio dar certo em cada canal.
# E: benefício tem primeiro desbloqueio só presencial (resposta do banco, 10/2026);
# E: acesso ao app é a maior barreira e o telefone falha com frequência (pesquisa 3).
SUCESSO = {
    ("beneficio", "loja"): 0.90,
    ("beneficio", "app"): 0.10,
    ("beneficio", "telefone"): 0.05,
    ("emprestimo", "app"): 0.45,
    ("emprestimo", "telefone"): 0.65,
    ("emprestimo", "loja"): 0.75,
}
# Barreira registrada quando o canal falha (E: categorias da pesquisa 3)
BARREIRA_FALHA = {
    "app": [("acesso_app", 0.75), ("cartao_nao_aparece", 0.25)],
    "telefone": [("atendimento_nao_resolve", 1.0)],
    "loja": [("loja_nao_resolve", 1.0)],
}
P_DESISTE_APOS_FALHA = {"beneficio": 0.25, "emprestimo": 0.30}  # S
MAX_TENTATIVAS = 3
DIAS_ENTREGA = (3, 12)          # S: dias do envio à entrega
DIAS_ENTRE_TENTATIVAS = {"app": (0, 2), "telefone": (1, 3), "loja": (2, 7)}  # S
P_TRAVA_SENHA_OU_POLITICA = 0.07  # E: senha do cartão é 7% do caminho (pesquisa 3)
P_USA_APOS_DESBLOQUEIO = 0.92     # S
DIAS_ATE_USO = (0, 10)            # S
P_FRAUDE_30D = 0.004              # S: fraude ou contestação nos primeiros 30 dias
P_RECLAMA_NAO_SOLICITADO = 0.05   # S: entre quem recebeu sem pedir


def sortear(rng, opcoes):
    r, acc = rng.random(), 0.0
    for valor, p in opcoes:
        acc += p
        if r < acc:
            return valor
    return opcoes[-1][0]


def simular_cartao(rng, i, par=None):
    par = par or {}
    P_ENTREGA_ATRASADA_ = par.get("P_ENTREGA_ATRASADA", P_ENTREGA_ATRASADA)
    P_DESISTE_ = par.get("P_DESISTE_APOS_FALHA", P_DESISTE_APOS_FALHA)
    P_USA_ = par.get("P_USA_APOS_DESBLOQUEIO", P_USA_APOS_DESBLOQUEIO)
    SUCESSO_ = {**SUCESSO, **par.get("SUCESSO", {})}
    tipo = "beneficio" if rng.random() < P_BENEFICIO else "emprestimo"
    quer = True if tipo == "beneficio" else rng.random() >= P_EMPRESTIMO_SEM_PEDIDO
    tem_app = not (tipo == "beneficio" and rng.random() < P_SEM_APP_BENEFICIO)
    linha = dict(id=i, tipo_cartao=tipo, quer_cartao=quer, tem_app=tem_app,
                 entregue=True, dias_entrega="", tentativas=0, canal_inicial="",
                 canal_desbloqueio="", acerto_primeiro_canal=False, contatos_humanos=0,
                 idas_loja=0, idas_loja_sem_solucao=0, barreiras="", desbloqueado=False,
                 primeiro_uso_30d=False, dias_ate_primeiro_uso="", fraude_30d=False,
                 reclamacao_nao_solicitado=False)
    if rng.random() < P_NAO_ENTREGUE:
        linha.update(entregue=False, barreiras="recebimento")
        return linha
    barreiras = []
    if rng.random() < P_ENTREGA_ATRASADA_:
        dia = rng.randint(*DIAS_ENTREGA_ATRASADA)
        barreiras.append("recebimento")
    else:
        dia = rng.randint(*DIAS_ENTREGA)
    linha["dias_entrega"] = dia
    if not quer:
        linha["reclamacao_nao_solicitado"] = rng.random() < P_RECLAMA_NAO_SOLICITADO
        if rng.random() >= P_TENTA_SEM_QUERER:
            linha["barreiras"] = "|".join(barreiras)
            return linha
    canais = dict(CANAL_INICIAL[tipo])
    if not tem_app:
        canais.pop("app")
    tentados = []
    while linha["tentativas"] < MAX_TENTATIVAS:
        restantes = [(c, p) for c, p in canais.items() if c not in tentados] or list(canais.items())
        total = sum(p for _, p in restantes)
        canal = sortear(rng, [(c, p / total) for c, p in restantes])
        tentados.append(canal)
        linha["tentativas"] += 1
        if linha["tentativas"] == 1:
            linha["canal_inicial"] = canal
        else:
            dia += rng.randint(*DIAS_ENTRE_TENTATIVAS[canal])
        if canal in ("telefone", "loja"):
            linha["contatos_humanos"] += 1
        if canal == "loja":
            linha["idas_loja"] += 1
        if rng.random() < SUCESSO_[(tipo, canal)]:
            linha.update(desbloqueado=True, canal_desbloqueio=canal,
                         acerto_primeiro_canal=linha["tentativas"] == 1)
            break
        barreiras.append(sortear(rng, BARREIRA_FALHA[canal]))
        if canal == "loja":
            linha["idas_loja_sem_solucao"] += 1
        if rng.random() < P_DESISTE_[tipo]:
            break
    if linha["desbloqueado"]:
        if rng.random() < P_TRAVA_SENHA_OU_POLITICA:
            barreiras.append("senha_ou_bloqueio_politica")
        elif rng.random() < P_USA_:
            dia += rng.randint(*DIAS_ATE_USO)
            if dia <= 30:
                linha.update(primeiro_uso_30d=True, dias_ate_primeiro_uso=dia)
                linha["fraude_30d"] = rng.random() < P_FRAUDE_30D
    linha["barreiras"] = "|".join(barreiras)
    return linha


def resumo(linhas):
    def pct(a, b):
        return round(100 * a / b, 1) if b else None

    alvo = [l for l in linhas if l["quer_cartao"]]
    out = {"n_enviados": len(linhas), "n_quer_cartao": len(alvo)}
    for nome, grupo in (("total", alvo),
                        ("beneficio", [l for l in alvo if l["tipo_cartao"] == "beneficio"]),
                        ("emprestimo", [l for l in alvo if l["tipo_cartao"] == "emprestimo"])):
        usados = [l for l in grupo if l["primeiro_uso_30d"]]
        tentaram = [l for l in grupo if l["tentativas"] > 0]
        dias = sorted(l["dias_ate_primeiro_uso"] for l in usados)
        out[nome] = {
            "n": len(grupo),
            "primeiro_uso_30d_pct": pct(len(usados), len(grupo)),
            "mediana_dias_ate_uso": dias[len(dias) // 2] if dias else None,
            "acerto_primeiro_canal_pct": pct(sum(l["acerto_primeiro_canal"] for l in tentaram), len(tentaram)),
            "contatos_por_cartao_ativado": round(sum(l["contatos_humanos"] for l in grupo) / len(usados), 2) if usados else None,
            "idas_loja_sem_solucao": sum(l["idas_loja_sem_solucao"] for l in grupo),
            "fraude_30d_pct": pct(sum(l["fraude_30d"] for l in usados), len(usados)),
        }
    sem_pedido = [l for l in linhas if not l["quer_cartao"]]
    out["nao_solicitado"] = {"n": len(sem_pedido),
                             "reclamacao_pct": pct(sum(l["reclamacao_nao_solicitado"] for l in sem_pedido), len(sem_pedido))}
    cont = Counter(b for l in alvo for b in l["barreiras"].split("|") if b)
    tot = sum(cont.values())
    out["barreiras_pct"] = {k: pct(v, tot) for k, v in cont.most_common()}
    return out


def sensibilidade():
    """Varia as suposições de maior peso e devolve a faixa da métrica principal."""
    cenarios = {
        "base": {},
        "entrega atrasada 8%": {"P_ENTREGA_ATRASADA": 0.08},
        "entrega atrasada 25%": {"P_ENTREGA_ATRASADA": 0.25},
        "desistência baixa (15%)": {"P_DESISTE_APOS_FALHA": {"beneficio": 0.15, "emprestimo": 0.15}},
        "desistência alta (45%)": {"P_DESISTE_APOS_FALHA": {"beneficio": 0.45, "emprestimo": 0.45}},
        "app do empréstimo pior (35%)": {"SUCESSO": {("emprestimo", "app"): 0.35}},
        "app do empréstimo melhor (60%)": {"SUCESSO": {("emprestimo", "app"): 0.60}},
        "uso após desbloqueio 85%": {"P_USA_APOS_DESBLOQUEIO": 0.85},
        "uso após desbloqueio 97%": {"P_USA_APOS_DESBLOQUEIO": 0.97},
    }
    out = {}
    for nome, par in cenarios.items():
        rng = random.Random(SEMENTE)
        linhas = [simular_cartao(rng, i, par) for i in range(1, N_CARTOES + 1)]
        r = resumo(linhas)
        out[nome] = {k: r[k]["primeiro_uso_30d_pct"] for k in ("total", "beneficio", "emprestimo")}
    return out


def main():
    rng = random.Random(SEMENTE)
    linhas = [simular_cartao(rng, i) for i in range(1, N_CARTOES + 1)]
    destino = Path(__file__).resolve().parent.parent / "data" / "sintetico" / "baseline.csv"
    with destino.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)
    r = resumo(linhas)
    r["sensibilidade"] = sensibilidade()
    print(json.dumps(r, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
