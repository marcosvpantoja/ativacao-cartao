"""Gera as imagens SVG dos documentos (docs/img). Sem dependências externas.

Uso: python3 scripts/gerar_graficos.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

DESTINO = Path(__file__).resolve().parent.parent / "docs" / "img"
AZUL, LARANJA = "#257de0", "#f47230"
TEXTO, TEXTO2, GRADE, FUNDO = "#191919", "#666666", "#e6e6e6", "#ffffff"
FONTE = "font-family='Inter, Helvetica, Arial, sans-serif'"


def svg(w, h, corpo, titulo):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(titulo)}'>"
            f"<title>{escape(titulo)}</title><rect width='{w}' height='{h}' fill='{FUNDO}' rx='12'/>{corpo}</svg>")


def t(x, y, s, tam=14, cor=TEXTO, peso=400, anc="start"):
    return f"<text x='{x}' y='{y}' {FONTE} font-size='{tam}' fill='{cor}' font-weight='{peso}' text-anchor='{anc}'>{escape(str(s))}</text>"


def barra_h(x, y, w, h, cor, dica):
    w = max(w, 2)
    r = min(4, h / 2)
    return f"<path d='M{x},{y} h{w - r} a{r},{r} 0 0 1 {r},{r} v{h - 2 * r} a{r},{r} 0 0 1 -{r},{r} h-{w - r} z' fill='{cor}'><title>{escape(dica)}</title></path>"


def barras(nome, titulo, sub, itens, maximo, sufixo="", fonte_txt=""):
    """itens: lista de (rotulo, valor). Barras horizontais, uma série."""
    esq, larg, alt_b, passo = 300, 420, 18, 38
    h = 110 + passo * len(itens) + 40
    c = t(24, 36, titulo, 18, peso=600) + t(24, 60, sub, 13, TEXTO2)
    for i, (rot, v) in enumerate(itens):
        y = 92 + i * passo
        w = larg * v / maximo
        c += t(esq - 12, y + 14, rot, 13, anc="end")
        c += f"<line x1='{esq}' y1='{y - 8}' x2='{esq}' y2='{y + alt_b + 8}' stroke='{GRADE}'/>"
        c += barra_h(esq, y, w, alt_b, AZUL, f"{rot}: {v}{sufixo}")
        c += t(esq + w + 8, y + 14, (f"{v:.1f}" if isinstance(v, float) else f"{v:,}".replace(",", ".")).replace(".", ",") + sufixo, 13, peso=600)
    if fonte_txt:
        c += t(24, h - 18, fonte_txt, 11, TEXTO2)
    (DESTINO / nome).write_text(svg(800, h, c, titulo), encoding="utf-8")


def barras_duplas(nome, titulo, sub, itens, nomes_series, fonte_txt):
    """itens: (rotulo, v1, v2). Duas séries com legenda e rótulos diretos."""
    esq, larg, alt_b, passo = 300, 400, 13, 50
    h = 130 + passo * len(itens) + 30
    c = t(24, 36, titulo, 18, peso=600) + t(24, 60, sub, 13, TEXTO2)
    for j, (n, cor) in enumerate(zip(nomes_series, (AZUL, LARANJA))):
        c += f"<rect x='{24 + j * 240}' y='76' width='12' height='12' rx='3' fill='{cor}'/>" + t(42 + j * 240, 87, n, 13)
    for i, (rot, a, b) in enumerate(itens):
        y = 112 + i * passo
        c += t(esq - 12, y + 18, rot, 13, anc="end")
        for k, (v, cor, n) in enumerate(((a, AZUL, nomes_series[0]), (b, LARANJA, nomes_series[1]))):
            yy = y + k * (alt_b + 2)
            w = larg * v / 45
            c += barra_h(esq, yy, w, alt_b, cor, f"{rot}, {n}: {v}%")
            c += t(esq + w + 6, yy + 11, f"{v}%", 12, peso=600)
    c += t(24, h - 16, fonte_txt, 11, TEXTO2)
    (DESTINO / nome).write_text(svg(800, h, c, titulo), encoding="utf-8")


def etapas(nome, titulo, sub, passos, fonte_txt, destaque_ultimo=True):
    """Infográfico de funil em cartões: (rótulo, número, nota)."""
    n = len(passos)
    lw, gap = 168, 22
    w = 40 + n * lw + (n - 1) * gap
    h = 250
    c = t(24, 36, titulo, 18, peso=600) + t(24, 60, sub, 13, TEXTO2)
    for i, (rot, num, nota) in enumerate(passos):
        x = 20 + i * (lw + gap)
        ult = destaque_ultimo and i == n - 1
        cor_f = AZUL if ult else "#eef4fc"
        cor_t = "#ffffff" if ult else TEXTO
        cor_t2 = "#ffffff" if ult else TEXTO2
        c += f"<rect x='{x}' y='84' width='{lw}' height='120' rx='12' fill='{cor_f}' stroke='{AZUL}' stroke-width='1.5'/>"
        c += t(x + lw / 2, 128, num, 26, cor_t, 700, "middle")
        c += t(x + lw / 2, 156, rot, 13, cor_t, 600, "middle")
        c += t(x + lw / 2, 178, nota, 12, cor_t2, 400, "middle")
        if i < n - 1:
            ax = x + lw + 3
            c += f"<path d='M{ax},144 l{gap - 8},0' stroke='{TEXTO2}' stroke-width='2'/><path d='M{ax + gap - 8},139 l6,5 l-6,5 z' fill='{TEXTO2}'/>"
    c += t(24, h - 18, fonte_txt, 11, TEXTO2)
    (DESTINO / nome).write_text(svg(w, h, c, titulo), encoding="utf-8")


def cartoes(nome, titulo, sub, itens, fonte_txt):
    """Cartões lado a lado: (canal, onde aparece, data)."""
    n, lw, gap = len(itens), 176, 16
    w = 40 + n * lw + (n - 1) * gap
    h = 260
    c = t(24, 36, titulo, 18, peso=600) + t(24, 60, sub, 13, TEXTO2)
    for i, (canal, onde, quando) in enumerate(itens):
        x = 20 + i * (lw + gap)
        c += f"<rect x='{x}' y='84' width='{lw}' height='130' rx='12' fill='#fff4ee' stroke='{LARANJA}' stroke-width='1.5'/>"
        c += t(x + lw / 2, 122, canal, 20, TEXTO, 700, "middle")
        for k, linha in enumerate(onde.split("\n")):
            c += t(x + lw / 2, 152 + k * 17, linha, 12, TEXTO, 400, "middle")
        c += t(x + lw / 2, 200, quando, 11, TEXTO2, 400, "middle")
    c += t(24, h - 18, fonte_txt, 11, TEXTO2)
    (DESTINO / nome).write_text(svg(w, h, c, titulo), encoding="utf-8")


def faixas(nome, titulo, sub, itens, maximo, fonte_txt):
    """itens: (rotulo, minimo, maximo, rotulo_valor, cor). Barras de faixa (mínimo a máximo), horizontais."""
    esq, larg, alt_b, passo = 250, 440, 20, 46
    h = 100 + passo * len(itens) + 40
    c = t(24, 36, titulo, 18, peso=600) + t(24, 60, sub, 13, TEXTO2)
    c += f"<line x1='{esq}' y1='82' x2='{esq}' y2='{h - 44}' stroke='{GRADE}'/>"
    for i, (rot, lo, hi, txt, cor) in enumerate(itens):
        y = 92 + i * passo
        x0 = esq + larg * lo / maximo
        w = larg * (hi - lo) / maximo
        c += t(esq - 12, y + 15, rot, 13, anc="end")
        c += barra_h(x0, y, w, alt_b, cor, f"{rot}: {txt}")
        c += t(x0 + w + 8, y + 15, txt, 13, peso=600)
    c += t(24, h - 18, fonte_txt, 11, TEXTO2)
    (DESTINO / nome).write_text(svg(800, h, c, titulo), encoding="utf-8")


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    etapas("funil-google-play.svg", "Da avaliação negativa ao desbloqueio",
           "Google Play, 40.000 avaliações de jan/2024 a dez/2026",
           [("Negativas", "19.121", "1 ou 2 estrelas"), ("Sobre cartão", "570", "3,0% das negativas"),
            ("Caminho até o uso", "165", "29% das de cartão"), ("Desbloqueio", "35", "21% do caminho")],
           "Fonte: avaliações públicas da Google Play, coletadas em 05/12/2026. Pesquisa 3.")
    barras("caminho-composicao.svg", "O que trava o caminho até o primeiro uso",
           "165 avaliações negativas da Google Play; uma avaliação pode citar mais de um passo",
           [("Acesso ao app", 74), ("Recebimento ou entrega", 44), ("Desbloqueio ou ativação", 35),
            ("Cartão não aparece no app", 24), ("Senha do cartão", 11)], 80,
           fonte_txt="Fonte: avaliações públicas da Google Play, 05/12/2026. Pesquisa 3, seção 1.2.")
    cartoes("instrucoes-desbloqueio.svg", "Quatro instruções oficiais para o mesmo desbloqueio",
            "O canal indicado muda conforme o tipo de cartão e a fonte",
            [("Telefone", "Cartilha do cartão\nconsignado", "sem data"),
             ("App", "Resposta sobre\nsegunda via", "05/2026"),
             ("App ou loja", "Resposta sobre o cartão\nbenefício consignado", "09/2026"),
             ("Só loja", "Resposta sobre o cartão\nmagnético do benefício", "10/2026")],
            "Fonte: cartilha do banco e respostas públicas no Reclame Aqui. Pesquisa 3, seção 3.4.")
    barras_duplas("barreiras-pesquisa-simulacao.svg", "A simulação reproduz as barreiras reais",
                  "Composição das barreiras, % do total",
                  [("Acesso ao app", 39, 37), ("Recebimento", 23, 22), ("Canal que não resolve", 18, 21),
                   ("Cartão não aparece", 13, 13), ("Senha ou política", 6, 7)],
                  ("Pesquisa real (Google Play)", "Simulação"),
                  "Fontes: pesquisa 3 (165 avaliações, normalizadas) e scripts/simular_baseline.py. Etapa 1.")
    barras("cartoes-ativos-bc.svg", "Mais da metade dos cartões emitidos no país não está em uso",
           "Cartões ativos sobre emitidos, Brasil, 3º trimestre de 2026",
           [("Crédito", 41.3), ("Débito", 25.4), ("Pré-pago", 23.0)], 50, "%",
           "Fonte: Banco Central, API de dados abertos (estoque e transações de cartões), 05/12/2026.")
    etapas("linha-de-base.svg", "Linha de base simulada: onde os cartões ficam",
           "10.000 cartões enviados em um mês; números ilustrativos",
           [("Enviados a quem quer", "7.590", "76% dos enviados"), ("Entregues", "7.265", "96%"),
            ("Desbloqueados", "5.841", "80%"), ("Primeiro uso em 30 dias", "4.799", "63,2% dos enviados")],
           "Fonte: scripts/simular_baseline.py, semente 2026. Etapa 1.")

    barras("parados-por-ano.svg", "Onde ficam os 33.492 cartões parados em um ano",
           "Cartões enviados a quem quer, sem primeiro uso em 30 dias; 10.000 enviados por mês, números simulados",
           [("Tentaram e não desbloquearam", 17088), ("Desbloquearam e não usaram", 12504), ("Não receberam o cartão", 3900)], 18000,
           fonte_txt="Fonte: scripts/estimar_impacto.py sobre data/sintetico/baseline.csv (12 meses iguais ao mês simulado).")
    faixas("receita-cenarios.svg", "O problema inteiro e o que cada cenário recupera",
           "Receita bruta por ano, em milhões de reais; teto: todos os cartões com função crédito",
           [("Problema inteiro (33.492 cartões)", 3.48, 10.62, "R$ 3,5 a 10,6 mi", LARANJA),
            ("Cenário otimista (+6 pontos)", 0.57, 1.73, "R$ 0,57 a 1,73 mi", AZUL),
            ("Cenário médio (+4 pontos)", 0.38, 1.16, "R$ 0,38 a 1,16 mi", AZUL),
            ("Cenário cauteloso (+2 pontos)", 0.19, 0.58, "R$ 0,19 a 0,58 mi", AZUL)], 12,
           "Fonte: scripts/estimar_impacto.py; valor por cartão em docs/2-solucao/00-priorizacao.md.")

    barras("rice-beneficio.svg", "Prioridade no cartão do benefício (RICE revisado)",
           "Alcance × impacto × confiança ÷ esforço; alcance da linha de base simulada",
           [("S2 Instrução no envelope", 3062), ("S7 Preparação da ida à loja", 1692), ("S4 Aviso de envio e entrega", 1608),
            ("S3 Consulta do atendente", 930), ("S1 Regra única", 351), ("S5 Cartão na tela inicial", 254),
            ("S8 Situação com motivo", 63), ("S9 Familiar ou procurador", 40), ("S6 Telefone quando o app falha", 30)], 3200,
           fonte_txt="Fonte: docs/2-solucao/00-priorizacao.md. Notas ancoradas em referências externas, ver a régua.")
    barras("rice-emprestimo.svg", "Prioridade no cartão do empréstimo (RICE revisado)",
           "Alcance × impacto × confiança ÷ esforço; alcance da linha de base simulada",
           [("S4 Aviso de envio e entrega", 4464), ("S2 Instrução no envelope", 4281), ("S5 Cartão na tela inicial", 2790),
            ("S1 Regra única", 1404), ("S3 Consulta do atendente", 1365), ("S7 Preparação da ida à loja", 1228),
            ("S6 Telefone quando o app falha", 658), ("S8 Situação com motivo", 244), ("S9 Familiar ou procurador", 56)], 4700,
           fonte_txt="Fonte: docs/2-solucao/00-priorizacao.md. Notas ancoradas em referências externas, ver a régua.")

if __name__ == "__main__":
    main()
