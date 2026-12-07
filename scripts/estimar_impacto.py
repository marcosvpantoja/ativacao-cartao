"""Estimativa financeira do problema, a partir da linha de base simulada.

Lê data/sintetico/baseline.csv (10.000 cartões enviados em um mês) e as faixas de
receita por cartão ativo por ano (docs/2-solucao/00-priorizacao.md). Imprime as tabelas
do documento docs/1-descoberta/07-estimativa-financeira.md.

Uso: python3 scripts/estimar_impacto.py
"""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
MESES = 12

# Receita bruta por cartão ativo, por ano (R$): (mínimo, máximo)
# Crédito: gasto anual médio R$ 12.214 x intercâmbio 1,71%, a 50% e 100% do gasto; anuidade R$ 8,99 x 12.
# Débito: gasto anual médio R$ 6.262 x intercâmbio 0,5%, a 50% e 100% do gasto.
VALOR = {"credito_intercambio": (104, 209), "credito_anuidade": (212, 317), "debito": (16, 31)}
TETO = (104, 317)  # faixa usada no estudo: todos os cartões com função crédito, sem e com anuidade


def carregar():
    with open(RAIZ / "data" / "sintetico" / "baseline.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def v(r, c):
    return r[c] == "True"


def main():
    base = carregar()
    quer = [r for r in base if v(r, "quer_cartao")]
    uso = [r for r in quer if v(r, "primeiro_uso_30d")]
    parados = [r for r in quer if not v(r, "primeiro_uso_30d")]
    nao_entregue = [r for r in parados if not v(r, "entregue")]
    tentou = [r for r in parados if v(r, "entregue") and not v(r, "desbloqueado")]
    desbloq = [r for r in parados if v(r, "desbloqueado")]
    print("enviados", len(base), "querem", len(quer), "uso", len(uso), "parados", len(parados))
    print("parados/mês: não entregue", len(nao_entregue), "| entregue e não desbloqueou", len(tentou), "| desbloqueou e não usou", len(desbloq))
    ano = lambda n: n * MESES
    print("\nPor ano: querem", ano(len(quer)), "uso", ano(len(uso)), "parados", ano(len(parados)))
    for nome, n in (("não entregue", len(nao_entregue)), ("não desbloqueou", len(tentou)), ("desbloqueou e não usou", len(desbloq)), ("TODOS parados", len(parados)), ("em uso", len(uso))):
        print(f"  {nome}: {ano(n):,} cartões; receita R$ {ano(n)*TETO[0]:,.0f} a {ano(n)*TETO[1]:,.0f}")
    for tipo in ("beneficio", "emprestimo"):
        q = [r for r in quer if r["tipo_cartao"] == tipo]
        u = [r for r in q if v(r, "primeiro_uso_30d")]
        c = sum(int(r["contatos_humanos"]) for r in u)
        print(f"\n{tipo}: querem {len(q)} uso {len(u)} ({len(u)/len(q):.1%}) parados {len(q)-len(u)}; /ano parados {ano(len(q)-len(u)):,}; contatos (dos ativados) {c} -> {c/len(u):.2f} por ativado")
    cont_ativ = sum(int(r["contatos_humanos"]) for r in uso)
    cont_todos = sum(int(r["contatos_humanos"]) for r in quer)
    print("\ncontatos dos ativados/mês", cont_ativ, "/ano", ano(cont_ativ), "| de todos os que querem/mês", cont_todos, "/ano", ano(cont_todos))
    print("idas à loja sem solução/mês", sum(int(r["idas_loja_sem_solucao"]) for r in quer))

    print("\nCenários (cartões a mais por ano = pontos x 911):")
    por_ponto = round(len(quer) * MESES / 100)
    print("por ponto:", por_ponto)
    for pts in (2, 4, 6):
        n = por_ponto * pts
        print(f"  +{pts}: {n:,}  teto R$ {n*TETO[0]:,.0f} a {n*TETO[1]:,.0f}")
        for k, (lo, hi) in VALOR.items():
            print(f"      {k}: R$ {n*lo:,.0f} a {n*hi:,.0f}")
    n = por_ponto * 4
    print("\nSensibilidade ao mix (+4): parcela de crédito")
    for p in (1.0, 0.75, 0.5):
        lo = n * (p * VALOR["credito_intercambio"][0] + (1 - p) * VALOR["debito"][0])
        hi = n * (p * VALOR["credito_anuidade"][1] + (1 - p) * VALOR["debito"][1])
        print(f"  crédito {p:.0%}: R$ {lo:,.0f} a {hi:,.0f}")
    print("\nPor ponto: R$", por_ponto * TETO[0], "a", por_ponto * TETO[1])
    print("fração do parado recuperada:", {p: f"{por_ponto*p/ano(len(parados)):.1%}" for p in (2, 4, 6)})
    print("\nbase em uso por ano (receita teto): R$", f"{ano(len(uso))*TETO[0]:,.0f} a {ano(len(uso))*TETO[1]:,.0f}")


if __name__ == "__main__":
    main()
