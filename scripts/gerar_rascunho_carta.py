"""Rascunho visual da carta do envelope (Banco Sereno, fictício). Gera docs/img/pecas/*.svg."""
from pathlib import Path
from xml.sax.saxutils import escape as e

D = Path(__file__).resolve().parent.parent / "docs" / "img" / "pecas"
PETROLEO, AREIA, TEXTO = "#1F4E5F", "#F6F0E4", "#1B2A30"
SANS = "font-family='Atkinson Hyperlegible, Verdana, Arial, sans-serif'"
CURSIVA = "font-family='Caveat, Segoe Script, Brush Script MT, cursive'"


def ramo(x, y, rot, cor, escala=1.0):
    """Raminho com três folhas e nervura, no espírito das estampas botânicas."""
    folha = "<path d='M0,0 C6,-9 18,-9 24,0 C18,9 6,9 0,0 z'/><path d='M0,0 L24,0' stroke='{f}' stroke-width='.8'/>"
    g = f"<g transform='translate({x},{y}) rotate({rot}) scale({escala})' fill='{cor}' opacity='.6'>"
    g += f"<path d='M0,0 C20,-4 40,-4 64,0' stroke='{cor}' stroke-width='1.6' fill='none'/>"
    for fx, fr in [(14, -35), (30, 35), (46, -35)]:
        g += f"<g transform='translate({fx},-1) rotate({fr})'>" + folha.format(f=AREIA) + "</g>"
    return g + "</g>"


def envelope_interno(nome, cor_fundo, cor_traco, frase):
    """Interior do envelope: estampa botânica repetida com a instrução do cartão."""
    w, h = 900, 520
    tile = (f"<pattern id='p' width='460' height='120' patternUnits='userSpaceOnUse'>"
            f"<rect width='460' height='120' fill='{cor_fundo}'/>"
            + ramo(12, 36, -12, cor_traco) + ramo(330, 96, 168, cor_traco, .9)
            + f"<text x='96' y='42' {SANS} font-size='13' fill='{cor_traco}' opacity='.85'>{e(frase[0])}</text>"
            + f"<text x='14' y='100' {SANS} font-size='13' fill='{cor_traco}' opacity='.85'>{e(frase[1])}</text>"
            + "</pattern>")
    c = f"<defs>{tile}</defs><path d='M0,0 H{w} V{h - 180} L{w // 2},{h} L0,{h - 180} Z' fill='url(#p)'/>"
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' role='img' "
           f"aria-label='Rascunho do interior do envelope'><title>Rascunho do interior do envelope</title>{c}</svg>")
    (D / nome).write_text(svg, encoding="utf-8")


def carta(nome, tipo, cor_tipo, saudacao, passos, telefone, plano_b, rodape):
    w, h = 620, 880
    c = f"<rect width='{w}' height='{h}' rx='14' fill='{AREIA}'/>"
    c += f"<rect x='0' y='0' width='{w}' height='14' fill='{cor_tipo}'/>"
    for x, y, r in [(470, 64, -15), (512, 104, 20), (40, 840, 8)]:
        c += ramo(x, y, r, PETROLEO)
    c += f"<text x='40' y='70' {SANS} font-size='20' font-weight='700' fill='{PETROLEO}'>Banco Sereno</text>"
    c += f"<text x='40' y='96' {SANS} font-size='15' fill='{TEXTO}'>{e(tipo)}</text>"
    c += f"<text x='40' y='170' {CURSIVA} font-size='46' fill='{PETROLEO}'>{e(saudacao)}</text>"
    c += f"<path d='M40,190 h200 m10,0 c6,-8 14,-8 20,0 c6,8 14,8 20,0 m10,0 h200' stroke='{PETROLEO}' stroke-width='1.5' fill='none'/>"
    c += f"<text x='40' y='235' {SANS} font-size='22' fill='{TEXTO}'>Para usar o seu cartão, são 3 passos:</text>"
    y = 280
    for i, (titulo, sub) in enumerate(passos, 1):
        c += f"<circle cx='68' cy='{y + 10}' r='26' fill='{cor_tipo}'/>"
        c += f"<text x='68' y='{y + 19}' {SANS} font-size='26' font-weight='700' fill='{TEXTO}' text-anchor='middle'>{i}</text>"
        c += f"<text x='112' y='{y + 6}' {SANS} font-size='23' font-weight='700' fill='{TEXTO}'>{e(titulo)}</text>"
        c += f"<text x='112' y='{y + 34}' {SANS} font-size='18' fill='{TEXTO}'>{e(sub)}</text>"
        y += 92
    c += f"<rect x='40' y='{y + 4}' width='540' height='110' rx='14' fill='{PETROLEO}'/>"
    c += f"<text x='310' y='{y + 44}' {SANS} font-size='19' fill='#ffffff' text-anchor='middle'>Telefone do seu cartão</text>"
    c += f"<text x='310' y='{y + 92}' {SANS} font-size='40' font-weight='700' fill='#ffffff' text-anchor='middle'>{e(telefone)}</text>"
    c += f"<text x='40' y='{y + 160}' {SANS} font-size='18' fill='{TEXTO}'>{e(plano_b)}</text>"
    c += f"<text x='40' y='{y + 196}' {SANS} font-size='15' fill='{TEXTO}'>{e(rodape)}</text>"
    c += f"<text x='580' y='{h - 30}' {SANS} font-size='12' fill='{TEXTO}' text-anchor='end'>Rascunho · banco fictício · estudo de caso</text>"
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' role='img' "
           f"aria-label='Rascunho da carta: {e(tipo)}'><title>Rascunho da carta: {e(tipo)}</title>{c}</svg>")
    (D / nome).write_text(svg, encoding="utf-8")


D.mkdir(parents=True, exist_ok=True)
carta("carta-beneficio.svg", "Cartão do benefício do INSS", "#C9C1EA", "Cida, seu cartão chegou!",
      [("Ligue e marque a hora", "Escolhemos com você a loja que desbloqueia."),
       ("Vá à loja no dia marcado", "Leve o cartão e um documento com foto."),
       ("Crie a sua senha", "Pronto: use o chip e a senha nas compras.")],
      "0800 000 0002", "Não pode ir à loja? Ligue: explicamos como um familiar pode ajudar.",
      "Não pediu este cartão? Ligue no mesmo número. Nada será cobrado.")
carta("carta-emprestimo.svg", "Cartão de crédito do empréstimo", "#A9D6E5", "Valdir, seu cartão chegou!",
      [("Abra o app do Banco Sereno", "O cartão aparece logo na tela inicial."),
       ("Toque em Desbloquear", "Confirme os números do cartão e crie a senha."),
       ("Faça a primeira compra", "Use o chip e a senha que você criou.")],
      "0800 000 0001", "O app não abriu? Ligue no número acima ou vá a uma loja com documento.",
      "Não pediu este cartão? Ligue no mesmo número. Nada será cobrado.")
envelope_interno("envelope-beneficio.svg", "#C9C1EA", "#2E2A5C",
                 ("ligue 0800 000 0002 e marque a hora", "vá à loja com documento com foto"))
envelope_interno("envelope-emprestimo.svg", "#A9D6E5", "#12384A",
                 ("abra o app e toque em Desbloquear", "app falhou? ligue 0800 000 0001"))
