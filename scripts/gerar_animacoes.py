#!/usr/bin/env python3
"""Gera as figuras animadas do README (docs/img/anim/*.svg), com a paleta e as fontes do livro de marca.

O GitHub não executa JavaScript nem CSS de página no README, mas renderiza SVG animado
(CSS e SMIL dentro do próprio arquivo). Cada figura é um SVG autônomo: as fontes Archivo e
Poppins entram embutidas, só com os caracteres usados. Quem tem "reduzir movimento" no
sistema vê a figura parada, já no estado final.

Requer: pip install fonttools pillow
Uso:    python3 scripts/gerar_animacoes.py
"""
import base64
import io
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
FONTES = RAIZ / "docs" / "3-marca" / "fontes"
SAIDA = RAIZ / "docs" / "img" / "anim"
FOTO = RAIZ / "docs" / "3-marca" / "img" / "f-senhora.jpg"

MENTA, PROFUNDO, NEVOA, ABISMO, BRANCO, PROGRESSO = "#40FFBC", "#003734", "#D2FCE3", "#001410", "#FCFCFC", "#23C48E"
SUAVE, LINHA, CARD = "#9CC9BC", "#1E6159", "#0A4A44"
RAIO = "M50,0 L96,0 L78.12,43.22 Q72,58 88,58 L104,58 L30,150 L41.88,105.46 Q46,90 30,90 L2,90 Z"

# ---------------------------------------------------------------- fontes
_bytes_cache = {}


def _bytes(chave):
    if chave not in _bytes_cache:
        if chave == "titulo":
            f = TTFont(FONTES / "Archivo.ttf")
            f = instancer.instantiateVariableFont(f, {"wght": 600, "wdth": 124})
        else:
            f = TTFont(FONTES / f"Poppins-{chave}.ttf")
        b = io.BytesIO()
        f.save(b)
        _bytes_cache[chave] = b.getvalue()
    return _bytes_cache[chave]


_met = {}


def larg(fonte, texto, tam, ls=0.0):
    """Largura aproximada do texto, pelas métricas da fonte."""
    if fonte not in _met:
        f = TTFont(io.BytesIO(_bytes(fonte)))
        _met[fonte] = (f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm)
    cmap, hmtx, upm = _met[fonte]
    w = sum(hmtx[cmap.get(ord(c), ".notdef")][0] for c in texto)
    return w * tam / upm + ls * len(texto)


def _subset_b64(chave, chars):
    f = TTFont(io.BytesIO(_bytes(chave)))
    o = subset.Options()
    o.flavor, o.hinting, o.name_IDs, o.layout_features = "woff", False, [], ["kern", "ccmp", "locl"]
    s = subset.Subsetter(o)
    s.populate(text="".join(sorted(chars)) + " ")
    s.subset(f)
    f.flavor = "woff"
    b = io.BytesIO()
    f.save(b)
    return base64.b64encode(b.getvalue()).decode()


FAM = {"titulo": ("'Agil Archivo'", 600), "Regular": ("'Agil Poppins'", 400), "SemiBold": ("'Agil Poppins'", 600)}


def fmt(n, casas=0):
    s = f"{n:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- painel
class Painel:
    """Um SVG com animações em ciclo de T segundos (ou uma entrada só, se loop=False)."""

    def __init__(s, w, h, titulo, desc, T=10.0, loop=True, fundo=True):
        s.w, s.h, s.titulo, s.desc, s.T, s.loop = w, h, titulo, desc, T, loop
        s.corpo, s.defs, s.kf = [], [], {}
        s.uso = {"titulo": set(), "Regular": set(), "SemiBold": set()}
        s.css_extra = ""
        if fundo:
            s.defs.append("<radialGradient id='bg' cx='12%' cy='0%' r='95%'><stop offset='0' stop-color='#0B5750'/><stop offset='.55' stop-color='#003734'/><stop offset='1' stop-color='#002A28'/></radialGradient>")
            s.corpo.append(f"<rect width='{w}' height='{h}' rx='20' fill='url(#bg)'/>")

    # -- texto
    def txt(s, x, y, texto, tam=16, fonte="Regular", cor=BRANCO, anc="start", ls=0, cls=""):
        s.uso[fonte].update(texto)
        fam, peso = FAM[fonte]
        l = f" letter-spacing='{ls}'" if ls else ""
        c = f" class='{cls}'" if cls else ""
        return (f"<text x='{x:.1f}' y='{y:.1f}' font-family=\"{fam},Verdana,sans-serif\" font-weight='{peso}' font-size='{tam}' "
                f"fill='{cor}' text-anchor='{anc}'{l}{c}>{escape(texto)}</text>")

    def add(s, *partes):
        s.corpo.extend(partes)

    # -- animações
    def a(s, tipo, ini, dur=0.7, dx=0, dy=10):
        """Registra uma animação e devolve o nome da classe. tipo: fade | pop | grow | draw | dim."""
        chave = (tipo, round(ini, 3), round(dur, 3), dx, dy)
        if chave not in s.kf:
            s.kf[chave] = f"a{len(s.kf)}"
        return s.kf[chave]

    def g(s, tipo, ini, dur, *partes, dx=0, dy=10):
        return f"<g class='{s.a(tipo, ini, dur, dx, dy)}'>" + "".join(partes) + "</g>"

    def _css(s):
        T, out = s.T, []
        pct = lambda t: f"{100 * t / T:.3f}%"
        fim_hold = max(T - 0.7, 0)
        for (tipo, ini, dur, dx, dy), nome in s.kf.items():
            si, ei = pct(ini), pct(ini + dur)
            ease = "animation-timing-function:cubic-bezier(.22,.8,.2,1)"
            if tipo == "fade":
                de, para = f"opacity:0;transform:translate({dx}px,{dy}px)", "opacity:1;transform:none"
            elif tipo == "pop":
                de, para = "opacity:0;transform:scale(.6)", "opacity:1;transform:none"
            elif tipo == "grow":
                de, para = "transform:scaleX(0)", "transform:scaleX(1)"
            elif tipo == "draw":
                de, para = "stroke-dashoffset:1", "stroke-dashoffset:0"
            elif tipo == "dim":
                de, para = "opacity:1", "opacity:.38"
            else:
                raise ValueError(tipo)
            origem = "0% 50%" if tipo == "grow" else "50% 50%"
            base = f".{nome}{{transform-box:fill-box;transform-origin:{origem};"
            if tipo == "draw":
                base += "stroke-dasharray:1;"
            if s.loop:
                if tipo == "dim":
                    kf = f"0%,{si}{{{de};{ease}}}{ei},{pct(fim_hold)}{{{para}}}100%{{{de}}}"
                else:
                    kf = (f"0%,{si}{{{de};opacity:{0 if tipo in ('fade', 'pop') else 1};{ease}}}"
                          f"{ei},{pct(fim_hold)}{{{para};opacity:1}}100%{{{para};opacity:0}}")
                out.append(base + f"animation:{nome} {T}s infinite}}@keyframes {nome}{{{kf}}}")
            else:
                kf = f"0%,{si}{{{de};{ease}}}{ei},100%{{{para}}}"
                out.append(base + f"animation:{nome} {T}s both}}@keyframes {nome}{{{kf}}}")
        out.append("@media (prefers-reduced-motion:reduce){*{animation:none!important}.dot{display:none}}")
        return "".join(out) + s.css_extra

    # -- pontos que percorrem um caminho (SMIL)
    def ponto(s, d, ini, dur, r=5, cor=MENTA):
        T = s.T
        k0, k1, e = ini / T, (ini + dur) / T, min(0.03, dur / T / 4)
        return (f"<circle r='{r}' fill='{cor}' class='dot' opacity='0'>"
                f"<animateMotion dur='{T}s' repeatCount='indefinite' path='{d}' calcMode='linear' keyPoints='0;0;1;1' keyTimes='0;{k0:.4f};{k1:.4f};1'/>"
                f"<animate attributeName='opacity' dur='{T}s' repeatCount='indefinite' values='0;0;1;1;0;0' keyTimes='0;{k0:.4f};{k0 + e:.4f};{k1 - e:.4f};{k1:.4f};1'/></circle>")

    def salvar(s, nome):
        faces = ""
        for chave, chars in s.uso.items():
            if not chars:
                continue
            fam, peso = FAM[chave]
            faces += f"@font-face{{font-family:{fam};font-weight:{peso};src:url(data:font/woff;base64,{_subset_b64(chave, chars)}) format('woff')}}"
        svg = (f"<svg xmlns='http://www.w3.org/2000/svg' xmlns:xlink='http://www.w3.org/1999/xlink' width='{s.w}' height='{s.h}' viewBox='0 0 {s.w} {s.h}' "
               f"role='img' aria-label='{escape(s.titulo, {chr(39): '&apos;'})}'><title>{escape(s.titulo)}</title><desc>{escape(s.desc)}</desc>"
               f"<defs><style>{faces}{s._css()}</style>{''.join(s.defs)}</defs>{''.join(s.corpo)}</svg>")
        SAIDA.mkdir(parents=True, exist_ok=True)
        (SAIDA / nome).write_text(svg, encoding="utf-8")
        return len(svg)


# ---------------------------------------------------------------- sistema de layout
W, PAD = 840, 32          # largura única das figuras (o GitHub exibe o README com cerca de 830 px) e margem
T_TIT, T_SUB, T_CORPO, T_MIN = 22, 14, 14.5, 12.5


def cabeca(p, titulo, sub=None, marca=True):
    p.add(p.txt(PAD, 52, titulo, T_TIT, "titulo"))
    if sub:
        p.add(p.txt(PAD, 78, sub, T_SUB, "Regular", SUAVE))
    if marca:
        p.add(raio(p.w - PAD - 12, 26, 0.12, MENTA, " opacity='.55'"))


def rodape(p, texto):
    p.add(p.txt(PAD, p.h - 24, texto, 11.5, "Regular", SUAVE))


def raio(x, y, esc, cor=MENTA, extra=""):
    return f"<g transform='translate({x:.1f},{y:.1f}) scale({esc})'{extra}><path d='{RAIO}' fill='{cor}'/></g>"


def quebra(fonte, texto, tam, largura, max_linhas=3):
    linhas, atual = [], ""
    for pal in texto.split():
        cand = (atual + " " + pal).strip()
        if larg(fonte, cand, tam) > largura and atual:
            linhas.append(atual)
            atual = pal
        else:
            atual = cand
    linhas.append(atual)
    return linhas[:max_linhas]


def bloco(p, x, y, w, h, linhas, ini, estilo="escuro", rx=14, dur=0.55):
    """Caixa com o texto centrado na horizontal e na vertical. linhas: (texto, fonte, tam, cor|None).
    Linhas em Archivo se ajustam à largura da caixa."""
    fill, stroke, cor_txt = {"escuro": (CARD, LINHA, NEVOA), "claro": (NEVOA, NEVOA, PROFUNDO), "menta": (MENTA, MENTA, PROFUNDO),
                             "prog": (PROGRESSO, PROGRESSO, PROFUNDO)}[estilo]
    ajustadas = []
    for texto, fonte, tam, cor in linhas:
        while fonte == "titulo" and larg(fonte, texto, tam) > w - 22 and tam > 12:
            tam -= 0.5
        ajustadas.append((texto, fonte, tam, cor))
    alt = sum(t * 1.38 for _, _, t, _ in ajustadas)
    yy = y + (h - alt) / 2
    partes = [f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"]
    for texto, fonte, tam, cor in ajustadas:
        yy += tam * 1.38
        partes.append(p.txt(x + w / 2, yy - tam * 0.36, texto, tam, fonte, cor or cor_txt, "middle"))
    return p.g("pop", ini, dur, *partes)


def aresta(p, d, ini, dur=0.6, cor=LINHA, esp=2.5, tracejado=False):
    """Linha que se desenha (ou, se tracejada, aparece)."""
    if tracejado:
        return f"<path d='{d}' fill='none' stroke='{cor}' stroke-width='{esp}' stroke-linecap='round' stroke-dasharray='6 7' class='{p.a('fade', ini, dur, 0, 0)}'/>"
    return f"<path d='{d}' pathLength='1' fill='none' stroke='{cor}' stroke-width='{esp}' stroke-linecap='round' class='{p.a('draw', ini, dur)}'/>"


def ponta(p, x, y, ang, ini, cor=LINHA, t=9):
    """Ponta de seta em (x, y), apontando para o ângulo ang (graus)."""
    return (f"<g transform='translate({x},{y}) rotate({ang})'><polygon points='0,0 {-t * 1.5},{-t * .7} {-t * 1.5},{t * .7}' "
            f"fill='{cor}' class='{p.a('fade', ini + .45, .3, 0, 0)}'/></g>")


# ---------------------------------------------------------------- gráficos
def barras(nome, titulo, sub, itens, fonte_txt, desc, formato=None, passo=44, alt=24):
    rot_w = max(larg("Regular", r, T_CORPO) for r, _ in itens)
    textos = [(formato(v) if formato else fmt(v)) for _, v in itens]
    val_w = max(larg("SemiBold", t, T_CORPO) for t in textos) + 14
    esq = PAD + rot_w + 20
    larg_b = W - PAD - val_w - esq
    maximo = max(v for _, v in itens)
    h = 104 + passo * len(itens) + 56
    p = Painel(W, h, titulo, desc, T=10)
    cabeca(p, titulo, sub)
    p.add(f"<line x1='{esq}' y1='96' x2='{esq}' y2='{104 + passo * (len(itens) - 1) + alt + 10}' stroke='{LINHA}' stroke-width='1.5'/>")
    for i, ((rot, v), texto) in enumerate(zip(itens, textos)):
        y = 108 + i * passo
        ini = 0.5 + i * 0.2
        wb = larg_b * v / maximo
        base = y + alt / 2 + 5
        p.add(p.g("fade", ini, 0.5, p.txt(esq - 14, base, rot, T_CORPO, "Regular", NEVOA, "end"), dx=-10, dy=0))
        p.add(f"<rect x='{esq}' y='{y}' width='{wb:.1f}' height='{alt}' rx='5' fill='{MENTA if i == 0 else PROGRESSO}' class='{p.a('grow', ini, 0.95)}'/>")
        p.add(p.g("fade", ini + 0.8, 0.5, p.txt(esq + wb + 10, base, texto, T_CORPO, "SemiBold", BRANCO), dx=-8, dy=0))
    rodape(p, fonte_txt)
    return p.salvar(nome)


def faixas(nome, titulo, sub, itens, maximo, fonte_txt, desc, passo=56, alt=26):
    rot_w = max(larg("Regular", r, T_CORPO) for r, *_ in itens)
    val_w = max(larg("SemiBold", t, T_CORPO) for _, _, _, t, _ in itens) + 14
    esq = PAD + rot_w + 20
    larg_b = W - PAD - val_w - esq
    topo = 108
    fim_barras = topo + passo * (len(itens) - 1) + alt
    h = fim_barras + 112
    p = Painel(W, h, titulo, desc, T=10)
    cabeca(p, titulo, sub)
    for k in range(0, maximo + 1, 2):
        x = esq + larg_b * k / maximo
        p.add(f"<line x1='{x:.1f}' y1='96' x2='{x:.1f}' y2='{fim_barras + 14}' stroke='{LINHA}' stroke-width='1' opacity='.75'/>",
              p.txt(x, fim_barras + 34, f"{k}", 12, "Regular", SUAVE, "middle"))
    p.add(p.txt(esq + larg_b / 2, fim_barras + 56, "milhões de reais por ano", 12, "Regular", SUAVE, "middle"))
    for i, (rot, lo, hi, texto, destaque) in enumerate(itens):
        y = topo + i * passo
        ini = 0.5 + i * 0.35
        x0, wb = esq + larg_b * lo / maximo, max(larg_b * (hi - lo) / maximo, 5)
        base = y + alt / 2 + 5
        p.add(p.g("fade", ini, 0.5, p.txt(esq - 14, base, rot, T_CORPO, "Regular", NEVOA, "end"), dx=-10, dy=0))
        p.add(f"<rect x='{x0:.1f}' y='{y}' width='{wb:.1f}' height='{alt}' rx='6' fill='{NEVOA if destaque else MENTA}' class='{p.a('grow', ini, 1.0)}'/>")
        p.add(p.g("fade", ini + 0.9, 0.5, p.txt(x0 + wb + 10, base, texto, T_CORPO, "SemiBold", BRANCO), dx=-8, dy=0))
    rodape(p, fonte_txt)
    return p.salvar(nome)


def etapas(nome, titulo, sub, passos, fonte_txt, desc):
    n, gap, ch = len(passos), 30, 150
    cw = (W - 2 * PAD - gap * (n - 1)) / n
    h = 100 + ch + 74
    p = Painel(W, h, titulo, desc, T=11)
    cabeca(p, titulo, sub)
    for i, (rot, val, nota) in enumerate(passos):
        x, y = PAD + i * (cw + gap), 104
        ini = 0.5 + i * 0.75
        ultimo = i == n - 1
        fill, stroke, c1, c2, c3 = (MENTA, MENTA, PROFUNDO, PROFUNDO, PROFUNDO) if ultimo else (CARD, LINHA, MENTA, BRANCO, SUAVE)
        tam = 36
        while larg("titulo", val, tam) > cw - 28:
            tam -= 1
        p.add(p.g("pop", ini, 0.6,
                  f"<rect x='{x:.1f}' y='{y}' width='{cw:.1f}' height='{ch}' rx='16' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>",
                  p.txt(x + cw / 2, y + 62, val, tam, "titulo", c1, "middle"),
                  p.txt(x + cw / 2, y + 96, rot, 14.5, "SemiBold", c2, "middle"),
                  p.txt(x + cw / 2, y + 122, nota, T_MIN, "Regular", c3, "middle")))
        if i < n - 1:
            x1, x2, ym = x + cw + 5, x + cw + gap - 5, y + ch / 2
            d = f"M{x1:.1f},{ym} L{x2 - 6:.1f},{ym}"
            p.add(aresta(p, d, ini + 0.45, 0.4, MENTA, 2.5), ponta(p, x2, ym, 0, ini + 0.1, MENTA, 8), p.ponto(d, ini + 0.9, 0.5, 3.5))
    rodape(p, fonte_txt)
    return p.salvar(nome)


def funil(nome, titulo, sub, passos, parados, fonte_txt, desc, passo=58, alt=36):
    rot_w = max(larg("Regular", r, T_CORPO) for r, *_ in passos)
    nota_w = max(larg("Regular", n, T_MIN) for *_, n in passos) + 14
    esq = PAD + rot_w + 20
    larg_b = W - PAD - nota_w - esq
    h = 104 + passo * len(passos) + 56
    p = Painel(W, h, titulo, desc, T=11)
    cabeca(p, titulo, sub)
    base_v = passos[0][1]
    for i, (rot, v, nota) in enumerate(passos):
        y = 106 + i * passo
        ini = 0.5 + i * 0.6
        wb = larg_b * v / base_v
        ultimo = i == len(passos) - 1
        cy = y + alt / 2 + 5
        p.add(p.g("fade", ini, 0.5, p.txt(esq - 14, cy, rot, T_CORPO, "Regular", NEVOA, "end"), dx=-10, dy=0))
        p.add(f"<rect x='{esq}' y='{y}' width='{wb:.1f}' height='{alt}' rx='8' fill='{MENTA if ultimo else PROGRESSO}' class='{p.a('grow', ini, 0.9)}'/>")
        p.add(p.g("fade", ini + 0.7, 0.5, p.txt(esq + 16, cy, fmt(v), 17, "titulo", PROFUNDO),
                  p.txt(esq + larg_b + 14, cy, nota, T_MIN, "Regular", SUAVE), dx=-6, dy=0))
        if ultimo:
            ini2 = ini + 1.2
            wp = larg_b - wb
            p.add(f"<rect x='{esq + wb + 3:.1f}' y='{y}' width='{wp - 3:.1f}' height='{alt}' rx='8' fill='none' stroke='{NEVOA}' stroke-width='1.6' stroke-dasharray='5 5' class='{p.a('fade', ini2, 0.6, 0, 0)}'/>")
            p.add(p.g("fade", ini2 + 0.2, 0.6, p.txt(esq + wb + wp / 2 + 1.5, cy, parados, 13, "SemiBold", NEVOA, "middle"), dx=0, dy=0))
    rodape(p, fonte_txt)
    return p.salvar(nome)


def canais(nome):
    cartoes = [("Telefone", "Cartilha do cartão consignado", "sem data"), ("App", "Resposta sobre segunda via", "05/2026"),
               ("App ou loja", "Resposta sobre o cartão benefício consignado", "09/2026"),
               ("Só loja", "Resposta sobre o cartão magnético do benefício", "10/2026")]
    gap, ch = 24, 156
    cw = (W - 2 * PAD - 3 * gap) / 4
    h = 104 + ch + 24 + 48 + 50
    p = Painel(W, h, "Quatro instruções oficiais para o mesmo desbloqueio",
               "Telefone, app, app ou loja e só loja: o banco indica quatro canais diferentes para o mesmo desbloqueio, conforme o documento ou a resposta.", T=11)
    cabeca(p, "Quatro instruções oficiais para o mesmo desbloqueio", "O canal indicado muda conforme o tipo de cartão e a fonte")
    for i, (canal, fonte, data) in enumerate(cartoes):
        x, y = PAD + i * (cw + gap), 104
        ini = 0.5 + i * 0.55
        tam = 22
        while larg("titulo", canal, tam) > cw - 32:
            tam -= 1
        partes = [f"<rect x='{x:.1f}' y='{y}' width='{cw:.1f}' height='{ch}' rx='16' fill='{NEVOA}'/>",
                  p.txt(x + 16, y + 42, canal, tam, "titulo", PROFUNDO)]
        for k, l in enumerate(quebra("Regular", fonte, 13, cw - 32)):
            partes.append(p.txt(x + 16, y + 74 + k * 19, l, 13, "Regular", "#35524D"))
        partes.append(p.txt(x + 16, y + ch - 18, data, T_MIN, "SemiBold", PROFUNDO))
        p.add(p.g("fade", ini, 0.6, *partes, dx=0, dy=22))
    ini = 0.5 + 4 * 0.55 + 0.3
    pw, ph = 470, 48
    px, py = (W - pw) / 2, 104 + ch + 26
    p.add(p.g("pop", ini, 0.6, f"<rect x='{px}' y='{py}' width='{pw}' height='{ph}' rx='24' fill='{MENTA}'/>",
              p.txt(W / 2, py + ph / 2 + 5.5, "Qual vale para o cartão dele? O cliente não sabe", 15.5, "SemiBold", PROFUNDO, "middle")))
    p.add(f"<rect x='{px}' y='{py}' width='{pw}' height='{ph}' rx='24' fill='none' stroke='{MENTA}' stroke-width='2' class='dot'>"
          f"<animate attributeName='stroke-opacity' values='.8;0;.8' dur='2.6s' repeatCount='indefinite'/>"
          f"<animate attributeName='x' values='{px};{px - 10};{px}' dur='2.6s' repeatCount='indefinite'/>"
          f"<animate attributeName='y' values='{py};{py - 10};{py}' dur='2.6s' repeatCount='indefinite'/>"
          f"<animate attributeName='width' values='{pw};{pw + 20};{pw}' dur='2.6s' repeatCount='indefinite'/>"
          f"<animate attributeName='height' values='{ph};{ph + 20};{ph}' dur='2.6s' repeatCount='indefinite'/>"
          f"<animate attributeName='rx' values='24;34;24' dur='2.6s' repeatCount='indefinite'/></rect>")
    rodape(p, "Fonte: cartilha do banco e respostas públicas no Reclame Aqui. Pesquisa 3, seção 3.4.")
    return p.salvar(nome)


# ---------------------------------------------------------------- fluxogramas
MAPA = [("1", "Por que importa"), ("2", "O que mostram as fontes"), ("3", "Como o setor faz"), ("4", "Para quem"), ("5", "Como medir"),
        ("6", "O que fazer primeiro"), ("7", "A solução"), ("8", "A marca"), ("9", "O produto"), ("10", "O que chega ao cliente"),
        ("11", "Quanto vale e como provar")]


def mapa_leitura():
    gap, nh = 20, 90
    nw = (W - 2 * PAD - 5 * gap) / 6
    y1, y2 = 84, 84 + nh + 54
    h = y2 + nh + 64
    p = Painel(W, h, "Mapa de leitura: onze capítulos, do problema à prova",
               "Os capítulos 1 a 6 em uma linha, da esquerda para a direita, e os capítulos 7 a 11 na linha de baixo, da direita para a esquerda. Cada capítulo responde a uma pergunta e leva ao próximo.", T=15)
    cabeca(p, "Mapa de leitura")
    pos = {}
    for i in range(11):
        pos[i] = (PAD + i * (nw + gap), y1) if i < 6 else (PAD + (5 - (i - 6)) * (nw + gap), y2)
    ritmo = 0.9
    for i in range(10):
        (xa, ya), (xb, yb) = pos[i], pos[i + 1]
        ini = 0.6 + i * ritmo
        if i == 5:
            d, ang, fx, fy = f"M{xa + nw / 2},{ya + nh} L{xb + nw / 2},{yb - 8}", 90, xb + nw / 2, yb - 1
        elif i < 5:
            d, ang, fx, fy = f"M{xa + nw},{ya + nh / 2} L{xb - 8},{yb + nh / 2}", 0, xb - 1, yb + nh / 2
        else:
            d, ang, fx, fy = f"M{xa},{ya + nh / 2} L{xb + nw + 8},{yb + nh / 2}", 180, xb + nw + 1, yb + nh / 2
        p.add(aresta(p, d, ini, 0.5, MENTA, 2.5), ponta(p, fx, fy, ang, ini, MENTA, 8), p.ponto(d, ini + 0.3, 0.6, 4))
    for i, (num, rot) in enumerate(MAPA):
        x, y = pos[i]
        ini = 0.3 + i * ritmo
        ultimo = i == 10
        fill, c1, c2 = (MENTA, PROFUNDO, PROFUNDO) if ultimo else (CARD, MENTA, NEVOA)
        linhas = quebra("Regular", rot, 12.5, nw - 24)
        bloco_h = 24 + 8 + 16 * len(linhas)
        y0 = y + (nh - bloco_h) / 2
        partes = [f"<rect x='{x:.1f}' y='{y}' width='{nw:.1f}' height='{nh}' rx='14' fill='{fill}' stroke='{MENTA}' stroke-width='1.5'/>",
                  p.txt(x + 14, y0 + 20, num, 21, "titulo", c1)]
        for k, l in enumerate(linhas):
            partes.append(p.txt(x + 14, y0 + 24 + 8 + 12 + k * 16, l, 12.5, "Regular", c2))
        p.add(p.g("pop", ini, 0.5, *partes))
    # fim: a proposta e o piloto, ao lado do capítulo 11
    x11 = pos[10][0]
    cx, cy = PAD + 54, y2 + nh / 2
    d = f"M{x11},{cy} L{cx + 44},{cy}"
    ini = 0.3 + 10 * ritmo + 0.5
    p.add(aresta(p, d, ini, 0.4, MENTA, 2.5), ponta(p, cx + 36, cy, 180, ini, MENTA, 8), p.ponto(d, ini + 0.2, 0.5, 4))
    p.add(p.g("pop", ini + 0.4, 0.6, f"<circle cx='{cx}' cy='{cy}' r='34' fill='{MENTA}'/>", raio(cx - 14.5, cy - 22, 0.29, PROFUNDO),
              p.txt(cx, cy + 58, "proposta e piloto", 12.5, "SemiBold", NEVOA, "middle")))
    rodape(p, "Cada capítulo responde a uma pergunta e leva ao próximo.")
    return p.salvar("mapa-leitura.svg")


def regra_unica():
    h = 452
    p = Painel(W, h, "Antes e depois da regra única",
               "Hoje, o cliente com cartão recebe quatro instruções diferentes: telefone, app, app ou loja e só loja, e três conjuntos de telefones. Com a regra única, uma tabela por tipo de cartão lida por todos os canais: empréstimo desbloqueia pelo app ou pelo telefone; benefício, na loja com hora marcada.", T=13)
    cabeca(p, "Antes e depois da regra única")
    eixo, meio = 252, W / 2
    p.add(f"<line x1='{meio}' y1='72' x2='{meio}' y2='{h - 50}' stroke='{LINHA}' stroke-width='1.5' stroke-dasharray='4 6'/>")
    # esquerda: hoje
    xl = PAD
    p.add(p.g("fade", 0.3, 0.5, p.txt(xl, 100, "HOJE", 12.5, "SemiBold", SUAVE, ls=2), p.txt(xl, 124, "Quatro canais para um desbloqueio", 15.5, "SemiBold", NEVOA), dx=0, dy=0))
    p.add(bloco(p, xl, eixo - 36, 104, 72, [("Cliente", "SemiBold", 14.5, None), ("com cartão", "Regular", 12.5, None)], 0.6))
    cx0, cwid = meio - 28 - 168, 168
    grupo = []
    for i, c in enumerate(["Telefone", "App", "App ou loja", "Só loja"]):
        y = eixo - 3 * 30 - 24 + i * 60
        ini = 1.0 + i * 0.5
        d = f"M{xl + 104},{eixo} C{xl + 104 + 50},{eixo} {cx0 - 50},{y + 24} {cx0},{y + 24}"
        grupo += [aresta(p, d, ini, 0.5, SUAVE, 2.2, tracejado=True), bloco(p, cx0, y, cwid, 48, [(c, "SemiBold", 14.5, None)], ini + 0.3, rx=12)]
    p.add(p.g("dim", 5.0, 0.8, *grupo))
    p.add(p.g("fade", 3.4, 0.6, p.txt(cx0 + cwid / 2, eixo + 3 * 30 + 24 + 30, "e três conjuntos de telefones", T_MIN, "Regular", SUAVE, "middle"), dx=0, dy=0))
    # direita: com a regra única
    xr, t0 = meio + 28, 5.4
    p.add(p.g("fade", t0, 0.5, p.txt(xr, 100, "COM A REGRA ÚNICA", 12.5, "SemiBold", MENTA, ls=2), p.txt(xr, 124, "Uma tabela, por tipo de cartão", 15.5, "SemiBold", BRANCO), dx=0, dy=0))
    p.add(bloco(p, xr, eixo - 36, 92, 72, [("Cliente", "SemiBold", 14.5, None), ("com cartão", "Regular", 12.5, None)], t0 + 0.2))
    tx, tw, th = xr + 92 + 34, 112, 110
    d1 = f"M{xr + 92},{eixo} L{tx - 8},{eixo}"
    p.add(aresta(p, d1, t0 + 0.7, 0.4, MENTA, 2.8), ponta(p, tx - 2, eixo, 0, t0 + 0.7, MENTA, 9), p.ponto(d1, t0 + 1.1, 0.5, 4))
    p.add(p.g("pop", t0 + 1.0, 0.6, f"<rect x='{tx}' y='{eixo - th / 2}' width='{tw}' height='{th}' rx='16' fill='{MENTA}'/>",
              raio(tx + tw / 2 - 11, eixo - th / 2 + 12, 0.2, PROFUNDO),
              p.txt(tx + tw / 2, eixo + 13, "Tabela única", 13.5, "SemiBold", PROFUNDO, "middle"),
              p.txt(tx + tw / 2, eixo + 30, "lida por todos", 11.5, "Regular", PROFUNDO, "middle"),
              p.txt(tx + tw / 2, eixo + 44, "os canais", 11.5, "Regular", PROFUNDO, "middle")))
    ox, ow, oh = W - PAD - 104, 104, 76
    saidas = [(eixo - 72 - oh / 2, [("Empréstimo", "SemiBold", 13.5, None), ("app ou", "Regular", 12.5, None), ("telefone", "Regular", 12.5, None)]),
              (eixo + 72 - oh / 2, [("Benefício", "SemiBold", 13.5, None), ("loja, com", "Regular", 12.5, None), ("hora marcada", "Regular", 12.5, None)])]
    for k, (y, linhas) in enumerate(saidas):
        ini = t0 + 2.0 + k * 0.7
        d = f"M{tx + tw},{eixo} C{tx + tw + 20},{eixo} {ox - 22},{y + oh / 2} {ox},{y + oh / 2}"
        p.add(aresta(p, d, ini, 0.5, MENTA, 2.5), p.ponto(d, ini + 0.35, 0.6, 4))
        p.add(bloco(p, ox, y, ow, oh, linhas, ini + 0.4, "claro", rx=12))
    rodape(p, "Regra única completa em docs/2-solucao/01-regra-unica.md.")
    return p.salvar("regra-unica.svg")


def conta_financeira():
    h = 376
    p = Painel(W, h, "A conta do impacto financeiro, em seis passos",
               "De 7.590 cartões por mês enviados a quem quer, 4.799 chegam ao primeiro uso e 2.791 ficam parados. Em um ano são 33.492 cartões parados, multiplicados por R$ 104 a R$ 317 de receita bruta por cartão ativo por ano: R$ 3,5 a 10,6 milhões, um teto.", T=14)
    cabeca(p, "A conta do impacto financeiro")
    cw, ch, w6, h6 = 128, 92, 168, 112
    gap = (W - 2 * PAD - 4 * cw - w6) / 4
    xs = [PAD + i * (cw + gap) for i in range(5)]
    ya, yb = 92, 92 + ch + 40            # linha de cima (4.799) e linha de baixo (os demais)
    cya, cyb = ya + ch / 2, yb + ch / 2
    y1 = (cya + cyb) / 2 - ch / 2
    n1, n2, n3, n4, n5 = (xs[0], y1), (xs[1], ya), (xs[1], yb), (xs[2], yb), (xs[3], yb)
    n6 = (xs[4], cyb - h6 / 2)
    cy1 = y1 + ch / 2
    ini = [0.4, 1.8, 2.2, 3.8, 5.2, 6.6]
    E = [(f"M{xs[0] + cw},{cy1 - 10} C{xs[0] + cw + gap * .7},{cy1 - 10} {xs[1] - gap * .7},{cya} {xs[1]},{cya}", 1.2),
         (f"M{xs[0] + cw},{cy1 + 10} C{xs[0] + cw + gap * .7},{cy1 + 10} {xs[1] - gap * .7},{cyb} {xs[1]},{cyb}", 1.6),
         (f"M{xs[1] + cw},{cyb} L{xs[2]},{cyb}", 3.2), (f"M{xs[2] + cw},{cyb} L{xs[3]},{cyb}", 4.6), (f"M{xs[3] + cw},{cyb} L{xs[4]},{cyb}", 6.0)]
    for d, t in E:
        p.add(aresta(p, d, t, 0.5, MENTA, 2.5), p.ponto(d, t + 0.3, 0.8, 4.5))
    p.add(bloco(p, *n1, cw, ch, [("7.590", "titulo", 23, MENTA), ("enviados a quem", "Regular", 12.5, None), ("quer o cartão", "Regular", 12.5, None)], ini[0]))
    p.add(bloco(p, *n2, cw, ch, [("4.799", "titulo", 23, PROFUNDO), ("com primeiro uso", "Regular", 12.5, None), ("63,2% em 30 dias", "SemiBold", 12.5, None)], ini[1], "prog"))
    p.add(bloco(p, *n3, cw, ch, [("2.791", "titulo", 23, PROFUNDO), ("parados por mês", "SemiBold", 12.5, None), ("36,8% do total", "Regular", 12.5, None)], ini[2], "claro"))
    p.add(bloco(p, *n4, cw, ch, [("33.492", "titulo", 23, MENTA), ("parados por ano", "Regular", 12.5, None), ("× 12 meses", "Regular", 12.5, None)], ini[3]))
    p.add(bloco(p, *n5, cw, ch, [("R$ 104–317", "titulo", 18, MENTA), ("por cartão ativo", "Regular", 12.5, None), ("por ano", "Regular", 12.5, None)], ini[4]))
    p.add(bloco(p, *n6, w6, h6, [("R$ 3,5 a 10,6", "titulo", 19, PROFUNDO), ("milhões por ano", "SemiBold", 13.5, None), ("receita bruta, teto", "Regular", 12.5, None)], ini[5], "menta", rx=16))
    rodape(p, "Para cada 10.000 cartões enviados por mês (simulado). Receita bruta, não lucro; supõe cartões com função crédito.")
    return p.salvar("conta-financeira.svg")


def experimento():
    h = 412
    p = Painel(W, h, "Desenho do experimento",
               "Cartões novos pedidos pelo cliente são sorteados, por cartão e dentro de cada tipo, entre controle (como hoje) e pacote novo (regra única, avisos, carta e app). Depois de 30 dias de janela, mede-se o primeiro uso e uma decisão combinada antes diz seguir (ganho dentro da meta e proteções intactas) ou parar (sem ganho ou proteção quebrada).", T=15)
    cabeca(p, "Desenho do experimento")
    ch = 78
    larguras = [122, 136, 156, 92, 178]
    gap = (W - 2 * PAD - sum(larguras)) / 4
    xs, x = [], PAD
    for lw in larguras:
        xs.append(x)
        x += lw + gap
    eixo = 214
    yc = eixo - ch / 2
    A, B, D, E_ = (xs[0], yc, larguras[0]), (xs[1], yc, larguras[1]), (xs[3], yc, larguras[3]), (xs[4], yc, larguras[4])
    C1, C2 = (xs[2], eixo - 70 - ch / 2, larguras[2]), (xs[2], eixo + 70 - ch / 2, larguras[2])
    cc = lambda b: b[1] + ch / 2
    caminhos = [
        (f"M{A[0] + A[2]},{eixo} L{B[0]},{eixo}", 1.0),
        (f"M{B[0] + B[2]},{eixo - 10} C{B[0] + B[2] + 26},{eixo - 10} {C1[0] - 26},{cc(C1)} {C1[0]},{cc(C1)}", 2.0),
        (f"M{B[0] + B[2]},{eixo + 10} C{B[0] + B[2] + 26},{eixo + 10} {C2[0] - 26},{cc(C2)} {C2[0]},{cc(C2)}", 2.4),
        (f"M{C1[0] + C1[2]},{cc(C1)} C{C1[0] + C1[2] + 26},{cc(C1)} {D[0] - 26},{eixo - 10} {D[0]},{eixo - 10}", 3.6),
        (f"M{C2[0] + C2[2]},{cc(C2)} C{C2[0] + C2[2] + 26},{cc(C2)} {D[0] - 26},{eixo + 10} {D[0]},{eixo + 10}", 3.8),
        (f"M{D[0] + D[2]},{eixo} L{E_[0]},{eixo}", 5.0),
        (f"M{E_[0] + E_[2] / 2},{yc} L{E_[0] + E_[2] / 2},{yc - 34}", 6.6),
        (f"M{E_[0] + E_[2] / 2},{yc + ch} L{E_[0] + E_[2] / 2},{yc + ch + 34}", 6.9),
    ]
    for d, t in caminhos:
        p.add(aresta(p, d, t, 0.5, MENTA, 2.5), p.ponto(d, t + 0.3, 0.7, 4.5))
    p.add(bloco(p, *A[:2], A[2], ch, [("Cartões novos", "SemiBold", 13.5, None), ("pedidos pelo", "Regular", 12.5, None), ("cliente", "Regular", 12.5, None)], 0.4))
    p.add(bloco(p, *B[:2], B[2], ch, [("Sorteio", "SemiBold", 14.5, MENTA), ("por cartão, dentro", "Regular", 12.5, None), ("de cada tipo", "Regular", 12.5, None)], 1.4))
    p.add(bloco(p, *C1[:2], C1[2], ch, [("Controle", "SemiBold", 14.5, None), ("como hoje", "Regular", 12.5, None)], 2.6))
    p.add(bloco(p, *C2[:2], C2[2], ch, [("Pacote novo", "SemiBold", 14.5, PROFUNDO), ("regra única, avisos,", "Regular", 12.5, None), ("carta e app", "Regular", 12.5, None)], 2.8, "menta"))
    p.add(bloco(p, *D[:2], D[2], ch, [("30 dias", "SemiBold", 14.5, MENTA), ("de janela", "Regular", 12.5, None)], 4.4))
    p.add(bloco(p, *E_[:2], E_[2], ch, [("Primeiro uso em até", "SemiBold", 12.5, PROFUNDO), ("30 dias, lido por tipo", "SemiBold", 12.5, PROFUNDO), ("decisão combinada antes", "Regular", 12, None)], 5.6, "claro"))
    p.add(bloco(p, E_[0], yc - 34 - 64, E_[2], 64, [("Seguir", "titulo", 16, PROFUNDO), ("ganho dentro da meta e", "Regular", 12, None), ("proteções intactas", "Regular", 12, None)], 7.2, "menta"))
    p.add(bloco(p, E_[0], yc + ch + 34, E_[2], 64, [("Parar", "titulo", 16, NEVOA), ("sem ganho ou", "Regular", 12, None), ("proteção quebrada", "Regular", 12, None)], 7.5, "escuro"))
    rodape(p, "Um plano, não um resultado: nenhum teste foi feito. Detalhes em docs/7-proposta/plano-de-experimento.md.")
    return p.salvar("experimento.svg")


# ---------------------------------------------------------------- capa, números, capítulos
def foto_b64():
    im = Image.open(FOTO).convert("RGB")
    Wf, Hf = 560, 500
    esc = max(Wf / im.width, Hf / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x = round((im.width - Wf) * 0.58)
    y = round((im.height - Hf) * 0.26)
    im = im.crop((x, y, x + Wf, y + Hf))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=70, optimize=True, progressive=True)
    return base64.b64encode(b.getvalue()).decode()


def capa():
    w, h = 1600, 640
    p = Painel(w, h, "O cartão chega. E depois? Estudo de caso de produto sobre desbloqueio e ativação de cartão",
               "Capa do estudo: título, descrição, uma senhora sorrindo e o cartão do banco fictício Ágil.", T=4.6, loop=False)
    p.add(f"<circle cx='1370' cy='210' r='560' fill='none' stroke='{MENTA}' stroke-opacity='.10' stroke-width='1.5'/>",
          f"<circle cx='260' cy='760' r='500' fill='none' stroke='{MENTA}' stroke-opacity='.08' stroke-width='1.5'/>")
    p.add(p.g("fade", 0.0, 0.6, p.txt(96, 100, "ESTUDO DE CASO DE PRODUTO", 21, "titulo", MENTA, ls=4.2), dx=-16, dy=0))
    p.add(p.g("fade", 0.2, 0.9, p.txt(92, 218, "O cartão chega.", 84, "titulo", BRANCO, ls=-1.6), dx=0, dy=34))
    p.add(p.g("fade", 0.55, 0.9, p.txt(92, 308, "E depois?", 84, "titulo", MENTA, ls=-1.6), dx=0, dy=34))
    desc = ["Desbloqueio e ativação de cartão em um banco", "com atendimento digital e presencial: da", "pesquisa à proposta."]
    p.add(p.g("fade", 1.0, 0.8, *[p.txt(96, 380 + i * 36, l, 26, "Regular", NEVOA) for i, l in enumerate(desc)], dx=0, dy=14))
    x = 96
    for i, c in enumerate(["Pesquisa", "Solução", "Marca", "Protótipo", "Peças", "Experimento"]):
        cw = larg("titulo", c, 16) + 30
        p.add(p.g("pop", 1.5 + i * 0.12, 0.5, f"<rect x='{x:.1f}' y='538' width='{cw:.1f}' height='38' rx='19' fill='none' stroke='{MENTA}' stroke-opacity='.55' stroke-width='1.5'/>",
                  p.txt(x + cw / 2, 563, c, 16, "titulo", NEVOA, "middle")))
        x += cw + 8
    p.defs.append("<clipPath id='fotoc'><path d='M0,0 H310 A250,250 0 0 1 560,250 V500 H0 Z'/></clipPath>")
    p.add(p.g("fade", 0.3, 1.0, f"<g transform='translate(944,70)'><g clip-path='url(#fotoc)'><image width='560' height='500' preserveAspectRatio='xMidYMid slice' "
                                  f"xlink:href='data:image/jpeg;base64,{foto_b64()}'/></g></g>", dx=40, dy=0))
    p.add(p.g("fade", 0.4, 0.6, raio(1388, 40, 0.2), p.txt(1420, 66, "Ágil", 30, "SemiBold", BRANCO), dx=0, dy=-10))
    p.css_extra += (".flut{animation:flut 5s ease-in-out infinite alternate}.flut2{animation:flut 4s ease-in-out -2s infinite alternate}"
                    "@keyframes flut{from{transform:translateY(0)}to{transform:translateY(-9px)}}")
    cartao = (f"<g transform='translate(970,415) rotate(-10)'><rect x='-155' y='-100' width='310' height='196' rx='22' fill='url(#cg)'/>"
              + raio(-130, -76, 0.17, PROFUNDO) + p.txt(-104, -56, "Ágil", 26, "SemiBold", PROFUNDO)
              + "<rect x='-130' y='-8' width='46' height='36' rx='8' fill='#D9B86A'/>"
              + p.txt(-130, 76, "•••• 7305", 20, "Regular", PROFUNDO, ls=2.4) + "</g>")
    p.defs.append("<linearGradient id='cg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#5CFFC8'/><stop offset='1' stop-color='#32E5A6'/></linearGradient>")
    p.add(p.g("fade", 1.0, 0.9, f"<g class='flut'>{cartao}</g>", dx=-60, dy=20))
    p.add(p.g("pop", 2.2, 0.5, f"<g class='flut2'><rect x='1283' y='110' width='177' height='48' rx='24' fill='{BRANCO}'/>" + p.txt(1371.5, 142, "Sem pressa", 20, "titulo", PROFUNDO, "middle") + "</g>"))
    p.add(p.g("pop", 2.5, 0.5, f"<g class='flut'><rect x='1373' y='488' width='107' height='48' rx='24' fill='{PROFUNDO}'/>" + p.txt(1426.5, 520, "Perto", 20, "titulo", BRANCO, "middle") + "</g>"))
    return p.salvar("capa.svg")


def numeros():
    pad, gap, ch = 20, 16, 158
    cw = (W - 2 * pad - gap) / 2
    h = 2 * pad + 2 * ch + gap
    p = Painel(W, h, "O estudo em números",
               "63,2% de primeiro uso em 30 dias na linha de base simulada; 33.492 cartões parados por ano para cada 10 mil enviados por mês; R$ 3,5 a 10,6 milhões de receita bruta que deixam de gerar, um teto; e, no cenário médio de +4 pontos, R$ 379 mil a 1,16 milhão por ano.", T=10)
    dados = [("63,2%", "de primeiro uso em 30 dias", "mais de 1 em cada 3 cartões fica parado", "SIMULADO"),
             ("33.492", "cartões parados por ano", "para cada 10 mil enviados por mês", "SIMULADO"),
             ("R$ 3,5 a 10,6 mi", "de receita bruta por ano", "que esses cartões deixam de gerar", "TETO"),
             ("R$ 379 mil a 1,16 mi", "por ano no cenário médio", "+4 pontos de primeiro uso, 3.644 cartões a mais", "HIPÓTESE")]
    for i, (num, l1, l2, tag) in enumerate(dados):
        x, y = pad + (i % 2) * (cw + gap), pad + (i // 2) * (ch + gap)
        ini = 0.3 + i * 0.45
        tam = 50
        while larg("titulo", num, tam) > cw - 60:
            tam -= 1
        tw = larg("SemiBold", tag, 11, 1.2) + 26
        partes = [f"<rect x='{x:.1f}' y='{y}' width='{cw:.1f}' height='{ch}' rx='18' fill='{CARD}' stroke='{LINHA}' stroke-width='1.5'/>",
                  f"<rect x='{x:.1f}' y='{y + 24}' width='6' height='{ch - 48}' rx='3' fill='{MENTA}'/>",
                  f"<rect x='{x + 30:.1f}' y='{y + 18}' width='{tw:.1f}' height='24' rx='12' fill='none' stroke='{MENTA}' stroke-opacity='.6'/>",
                  p.txt(x + 30 + tw / 2, y + 34.5, tag, 11, "SemiBold", NEVOA, "middle", ls=1.2),
                  p.txt(x + 30, y + 90, num, tam, "titulo", MENTA),
                  p.txt(x + 30, y + 118, l1, 16, "SemiBold", BRANCO),
                  p.txt(x + 30, y + 140, l2, 13, "Regular", SUAVE)]
        p.add(p.g("fade", ini, 0.7, *partes, dx=0, dy=18))
    return p.salvar("numeros.svg")


ATOS = {1: "ATO I · O PROBLEMA", 2: "ATO I · O PROBLEMA", 3: "ATO II · CONTEXTO E MÉTRICA", 4: "ATO II · CONTEXTO E MÉTRICA", 5: "ATO II · CONTEXTO E MÉTRICA",
        6: "ATO III · A RESPOSTA", 7: "ATO III · A RESPOSTA", 8: "ATO III · A RESPOSTA", 9: "ATO III · A RESPOSTA", 10: "ATO III · A RESPOSTA", 11: "ATO IV · A PROVA"}


def capitulo(n):
    h = 112
    p = Painel(W, h, f"Capítulo {n} de 11", f"Faixa de progresso da leitura: capítulo {n} de 11. {ATOS[n].title()}.", T=8)
    p.add(p.txt(PAD, 42, ATOS[n], 12.5, "SemiBold", MENTA, ls=2.4))
    num = f"{n:02d}"
    p.add(p.txt(PAD, 90, num, 46, "titulo", BRANCO))
    p.add(p.txt(PAD + larg("titulo", num, 46) + 10, 90, "de 11", 16, "Regular", SUAVE))
    x0, x1, y = 340, W - PAD - 8, 54
    passo = (x1 - x0) / 10
    xa = x0 + (n - 1) * passo
    p.add(f"<line x1='{x0}' y1='{y}' x2='{x1}' y2='{y}' stroke='{LINHA}' stroke-width='3' stroke-linecap='round'/>")
    if n > 1:
        p.add(f"<line x1='{x0}' y1='{y}' x2='{xa:.1f}' y2='{y}' stroke='{MENTA}' stroke-width='3.5' stroke-linecap='round' class='{p.a('grow', 0.3, 1.4)}'/>")
    for i in range(1, 12):
        x = x0 + (i - 1) * passo
        if i < n:
            p.add(f"<circle cx='{x:.1f}' cy='{y}' r='6' fill='{MENTA}'/>")
        elif i > n:
            p.add(f"<circle cx='{x:.1f}' cy='{y}' r='5.5' fill='{PROFUNDO}' stroke='{LINHA}' stroke-width='2'/>")
        p.add(p.txt(x, y + 36, str(i), 12, "SemiBold" if i == n else "Regular", BRANCO if i == n else SUAVE, "middle"))
    p.add(f"<circle cx='{xa:.1f}' cy='{y}' r='13' fill='none' stroke='{MENTA}' stroke-width='2' class='dot'><animate attributeName='r' values='13;24;13' dur='2.6s' repeatCount='indefinite'/><animate attributeName='opacity' values='.8;0;.8' dur='2.6s' repeatCount='indefinite'/></circle>")
    p.add(p.g("pop", 1.2, 0.5, f"<circle cx='{xa:.1f}' cy='{y}' r='15' fill='{MENTA}'/>", raio(xa - 6.2, y - 9.2, 0.123, PROFUNDO)))
    return p.salvar(f"cap-{n:02d}.svg")


# ---------------------------------------------------------------- o que chega ao cliente
RECORTES = RAIZ / "docs" / "img" / "pecas" / "recortes"
ALTERNA = ("@keyframes cf1{0%,44%{opacity:1}50%,94%{opacity:0}100%{opacity:1}}@keyframes cf2{0%,44%{opacity:0}50%,94%{opacity:1}100%{opacity:0}}"
           ".cf1{animation:cf1 14s infinite}.cf2{animation:cf2 14s infinite}"
           ".flut{animation:flut 5s ease-in-out infinite alternate}.flut2{animation:flut 5s ease-in-out -2.5s infinite alternate}"
           "@keyframes flut{from{transform:translateY(0)}to{transform:translateY(-5px)}}")


def img_uri(nome, largura):
    """PNG do recorte, reduzido e com paleta de 256 cores (mantém a transparência), embutido no SVG."""
    im = Image.open(RECORTES / f"{nome}.png").convert("RGBA")
    im = im.resize((largura, round(im.height * largura / im.width)), Image.LANCZOS)
    q = im.quantize(colors=256, method=Image.FASTOCTREE, dither=Image.Dither.NONE)
    b = io.BytesIO()
    q.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode(), im.height


def seletor(p, y):
    """Dois botões, Benefício e Empréstimo, com o destaque alternando junto com as peças.
    Cada botão tem um texto claro (quando está apagado) e um escuro (quando está aceso); nunca os dois ao mesmo tempo."""
    pw, ph, gap = 176, 30, 10
    x0 = (W - 2 * pw - gap) / 2
    for i, rot in enumerate(("Cartão do benefício", "Cartão do empréstimo")):
        x = x0 + i * (pw + gap)
        aceso, apagado = ("cf1", "cf2") if i == 0 else ("cf2", "cf1")
        op_aceso = " opacity='0'" if i else ""
        op_apagado = "" if i else " opacity='0'"
        p.add(f"<rect x='{x}' y='{y}' width='{pw}' height='{ph}' rx='15' fill='none' stroke='{MENTA}' stroke-opacity='.5' stroke-width='1.5'/>",
              f"<g class='{apagado}'{op_apagado}>" + p.txt(x + pw / 2, y + 20, rot, 13, "SemiBold", NEVOA, "middle") + "</g>",
              f"<g class='{aceso}'{op_aceso}><rect x='{x}' y='{y}' width='{pw}' height='{ph}' rx='15' fill='{MENTA}'/>"
              + p.txt(x + pw / 2, y + 20, rot, 13, "SemiBold", PROFUNDO, "middle") + "</g>")


def mesa(p, y, h):
    """A superfície clara em que as peças são mostradas: dá contraste às versões escuras (o interior do envelope do empréstimo)."""
    p.defs.append("<linearGradient id='mesa' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#E9FFF3'/><stop offset='1' stop-color='#D2FCE3'/></linearGradient>")
    p.defs.append("<filter id='sombra' x='-10%' y='-8%' width='120%' height='126%'><feDropShadow dx='0' dy='9' stdDeviation='10' flood-color='#003734' flood-opacity='.24'/></filter>")
    p.add(f"<rect x='{PAD}' y='{y}' width='{W - 2 * PAD}' height='{h}' rx='20' fill='url(#mesa)'/>")


def par_de_pecas(p, nomes, largura, y, legendas, ini):
    """Duas peças lado a lado, para os dois cartões. Devolve a altura da maior; as legendas ficam todas na mesma linha."""
    gap = 28
    x0 = (W - (2 * largura + gap)) / 2
    dados = []
    for v in range(2):
        dados.append([img_uri(nomes[v][k], largura) for k in range(2)])
    alt_max = max(a for par in dados for _, a in par)
    for v, cl in enumerate(("cf1", "cf2")):
        base = " opacity='0'" if v else ""
        partes = []
        for k in range(2):
            uri, alt = dados[v][k]
            x = x0 + k * (largura + gap)
            partes.append(f"<g class='{'flut' if k == 0 else 'flut2'}'><image filter='url(#sombra)' x='{x:.1f}' y='{y + (alt_max - alt) / 2:.1f}' width='{largura}' height='{alt}' xlink:href='{uri}'/></g>")
        legs = "".join(p.txt(x0 + k * (largura + gap) + largura / 2, y + alt_max + 20, legendas[v][k], 14, "SemiBold", PROFUNDO, "middle") for k in range(2))
        p.add(f"<g class='{cl}'{base}>" + p.g("fade", ini, 0.9, *partes, dx=0, dy=24) + legs + "</g>")
    return alt_max


def vitrine_carta():
    dw = 322
    p = Painel(W, 760, "A carta que vai dentro do envelope",
               "Uma folha, frente e verso, para cada tipo de cartão. A faixa tem a cor do cartão. Na frente, os três passos e o telefone; no verso, a senha, o aviso de segurança e o que levar ou o código do app.", T=14)
    cabeca(p, "A carta", "Uma folha, frente e verso. A faixa tem a cor do cartão.")
    p.css_extra += ALTERNA
    seletor(p, 98)
    uris = [img_uri(n, dw)[1] for n in ("carta-ben-frente", "carta-ben-verso", "carta-emp-frente", "carta-emp-verso")]
    alt = max(uris)
    mesa(p, 146, alt + 52)
    par_de_pecas(p, [("carta-ben-frente", "carta-ben-verso"), ("carta-emp-frente", "carta-emp-verso")], dw, 156,
                 [("Frente: três passos e o telefone", "Verso: senha, segurança e o que levar"),
                  ("Frente: três passos e o telefone", "Verso: senha, segurança e o código do app")], 0.4)
    p.h = 146 + alt + 52 + 56
    p.corpo[0] = p.corpo[0].replace("height='760'", f"height='{p.h}'")
    rodape(p, "Peças em docs/6-pecas/index.html; geradas por scripts/gerar_pecas.py.")
    return p.salvar("carta-vitrine.svg")


def vitrine_envelope():
    dw = 352
    p = Painel(W, 560, "O envelope",
               "Fechado, a frente é discreta e não cita o cartão. Aberto, a aba e o forro levam o padrão do raio, que repete a instrução e o telefone.", T=14)
    cabeca(p, "O envelope", "Discreto por fora. Por dentro, a instrução se repete.")
    p.css_extra += ALTERNA
    seletor(p, 98)
    gap, y0 = 28, 160
    x0 = (W - (2 * dw + gap)) / 2
    pares = (("env-ben-fora", "env-ben-dentro"), ("env-emp-fora", "env-emp-dentro"))
    dados = [[img_uri(n, dw) for n in par] for par in pares]
    alt_max = max(a for par in dados for _, a in par)
    mesa(p, 146, alt_max + 52)
    for v, cl in enumerate(("cf1", "cf2")):
        base = " opacity='0'" if v else ""
        partes = []
        for k in range(2):
            uri, alt = dados[v][k]
            x = x0 + k * (dw + gap)
            partes.append(f"<g class='{'flut' if k == 0 else 'flut2'}'><image filter='url(#sombra)' x='{x:.1f}' y='{y0 + (alt_max - alt) / 2:.1f}' width='{dw}' height='{alt}' xlink:href='{uri}'/></g>")
        legs = "".join(p.txt(x0 + k * (dw + gap) + dw / 2, y0 + alt_max + 22, t, 14, "SemiBold", PROFUNDO, "middle")
                       for k, t in enumerate(("Fechado: não diz que há um cartão", "Aberto: a aba e o forro repetem a instrução")))
        p.add(f"<g class='{cl}'{base}>" + p.g("fade", 0.4, 0.9, *partes, dx=0, dy=24) + legs + "</g>")
    p.h = 146 + alt_max + 52 + 56
    p.corpo[0] = p.corpo[0].replace("height='560'", f"height='{p.h}'")
    rodape(p, "Peças em docs/6-pecas/index.html; geradas por scripts/gerar_pecas.py.")
    return p.salvar("envelope-vitrine.svg")


def fluxo_carta():
    linhas = [
        ("Chegou um cartão. É para mim?", ("Saudação com o primeiro nome", "“Cida, seu cartão chegou.”"), "Primeiro nome, como no app"),
        ("O que eu faço agora?", ("Três passos numerados", "Número grande e uma frase por passo"), "Responde à dúvida central do cliente"),
        ("Para quem eu ligo?", ("Telefone do tipo de cartão", "Em destaque, só o do cartão dele"), "Regra única: um telefone por tipo de cartão"),
        ("E se eu não conseguir?", ("Plano B em uma frase", "O que fazer se o passo não der certo"), "Ninguém fica sem saída"),
        ("E se eu não pedi este cartão?", ("“Não pedi”", "Ligue e diga “não pedi”"), "Cancelado, sem cobrança (Súmula 532 do STJ)"),
        ("E a senha? É seguro?", ("Verso da carta", "Senha, segurança e o que levar"), "O banco nunca pede a senha"),
    ]
    rh, rg, y0 = 58, 12, 130
    xs, xa, wa, xb, wb, xc = 44, 76, 204, 306, 274, 608
    wc = W - PAD - xc
    h = y0 + len(linhas) * (rh + rg) + 52 + 64
    p = Painel(W, h, "Para que serve a carta",
               "Cada parte da carta responde a uma dúvida que o cliente tem ao abrir o envelope: se o cartão é dele, o que fazer, para quem ligar, o que fazer se não conseguir, o que fazer se não pediu o cartão e se é seguro. O fim é o cartão pronto para o primeiro uso.", T=17)
    cabeca(p, "Para que serve a carta", "Cada parte responde a uma dúvida que o cliente tem ao abrir o envelope")
    for x, t in ((xa, "O CLIENTE SE PERGUNTA"), (xb, "A CARTA RESPONDE"), (xc, "POR QUÊ")):
        p.add(p.g("fade", 0.3, 0.5, p.txt(x, 116, t, 11.5, "SemiBold", MENTA, ls=1.8), dx=0, dy=0))
    ritmo = 1.6
    n = len(linhas)
    cy = lambda i: y0 + i * (rh + rg) + rh / 2
    ycres = y0 + n * (rh + rg)
    for i, (q, (bt, bd), why) in enumerate(linhas):
        ini = 0.6 + i * ritmo
        c = cy(i)
        # espinha: do círculo desta linha até a próxima (ou até o resultado)
        prox = cy(i + 1) if i + 1 < n else ycres + 26
        d = f"M{xs},{c + 12} L{xs},{prox - 12}"
        p.add(aresta(p, d, ini + 0.9, 0.6, MENTA, 2.5), p.ponto(d, ini + 1.2, 0.8, 4))
        p.add(p.g("pop", ini, 0.5, f"<circle cx='{xs}' cy='{c}' r='12' fill='{MENTA}'/>", p.txt(xs, c + 5, str(i + 1), 13.5, "titulo", PROFUNDO, "middle")))
        # pergunta
        p.add(p.g("fade", ini, 0.5, f"<rect x='{xa}' y='{c - rh / 2}' width='{wa}' height='{rh}' rx='14' fill='{CARD}' stroke='{LINHA}' stroke-width='1.5'/>",
                  *[p.txt(xa + 16, c + 5 - (len(quebra('Regular', q, 14, wa - 32)) - 1) * 9 + k * 18, l, 14, "Regular", NEVOA)
                    for k, l in enumerate(quebra("Regular", q, 14, wa - 32))], dx=-12, dy=0))
        d1 = f"M{xa + wa},{c} L{xb - 8},{c}"
        p.add(aresta(p, d1, ini + 0.4, 0.4, MENTA, 2.2), ponta(p, xb - 2, c, 0, ini + 0.4, MENTA, 8), p.ponto(d1, ini + 0.7, 0.5, 3.5))
        # resposta da carta, como um pedaço de papel com a faixa menta
        p.add(p.g("pop", ini + 0.7, 0.5, f"<rect x='{xb}' y='{c - rh / 2}' width='{wb}' height='{rh}' rx='12' fill='{BRANCO}'/>",
                  f"<path d='M{xb},{c - rh / 2 + 12} a12,12 0 0 1 12,-12 h2 v{rh} h-2 a12,12 0 0 1 -12,-12 z' fill='{MENTA}'/>",
                  p.txt(xb + 20, c - 3, bt, 14, "SemiBold", PROFUNDO), p.txt(xb + 20, c + 16, bd, 12, "Regular", "#35524D")))
        d2 = f"M{xb + wb},{c} L{xc - 8},{c}"
        p.add(aresta(p, d2, ini + 1.1, 0.4, LINHA, 2), p.ponto(d2, ini + 1.3, 0.5, 3, NEVOA))
        ls = quebra("Regular", why, 12.5, wc)
        p.add(p.g("fade", ini + 1.2, 0.5, *[p.txt(xc, c + 4 - (len(ls) - 1) * 8 + k * 16, l, 12.5, "Regular", NEVOA) for k, l in enumerate(ls)], dx=-8, dy=0))
    ini = 0.6 + n * ritmo
    p.add(p.g("pop", ini, 0.7, f"<rect x='{PAD}' y='{ycres}' width='{W - 2 * PAD}' height='52' rx='16' fill='{MENTA}'/>",
              raio(PAD + 18, ycres + 11, 0.2, PROFUNDO), p.txt(W / 2, ycres + 32, "Cartão pronto para o primeiro uso", 16, "titulo", PROFUNDO, "middle")))
    rodape(p, "Textos da carta em docs/2-solucao/03-textos-ao-cliente.md; regras em docs/6-pecas/pecas-e-mensagens.md.")
    return p.salvar("carta-fluxo.svg")


def mini_fechado(p, x, y, w=98, h=64):
    return (f"<g><rect x='{x}' y='{y}' width='{w}' height='{h}' rx='7' fill='{BRANCO}'/>"
            f"<path d='M{x},{y + 7} a7,7 0 0 1 7,-7 h3 v{h} h-3 a7,7 0 0 1 -7,-7 z' fill='{MENTA}'/>"
            + raio(x + 18, y + 8, 0.09, PROFUNDO)
            + f"<rect x='{x + w - 22}' y='{y + 7}' width='14' height='16' rx='2' fill='none' stroke='#9DB5AF' stroke-dasharray='2 2'/>"
            f"<rect x='{x + 40}' y='{y + 30}' width='{w - 50}' height='{h - 40}' rx='4' fill='none' stroke='#C3D3CF'/>"
            f"<rect x='{x + 46}' y='{y + 37}' width='{w - 62}' height='3' rx='1.5' fill='{PROFUNDO}' opacity='.75'/>"
            f"<rect x='{x + 46}' y='{y + 45}' width='{w - 70}' height='3' rx='1.5' fill='{PROFUNDO}' opacity='.4'/></g>")


def mini_aberto(p, x, y, w=98, h=66):
    meio = x + w / 2
    linhas = "".join(f"<rect x='{x + 20}' y='{y + 10 + k * 8}' width='{w - 40}' height='3' rx='1.5' fill='{PROFUNDO}' opacity='.55'/>" for k in range(3))
    return (f"<g><rect x='{x}' y='{y + 22}' width='{w}' height='{h - 22}' rx='7' fill='#F1EDE4'/>"
            f"<polygon points='{meio},{y} {x + w},{y + 30} {meio},{y + 52} {x},{y + 30}' fill='{MENTA}'/>"
            f"<polygon points='{x},{y + 30} {meio},{y + 52} {x + w},{y + 30}' fill='#2FD6A0'/>" + linhas
            + f"<polygon points='{x},{y + 30} {meio},{y + 52} {x + w},{y + 30} {x + w},{y + h - 7} a7,7 0 0 1 -7,7 h-{w - 14} a7,7 0 0 1 -7,-7 z' fill='#F1EDE4' opacity='0'/></g>")


def fluxo_envelope():
    h = 512
    p = Painel(W, h, "Para que serve o envelope",
               "O envelope viaja até a casa com a frente discreta, sem dizer que há um cartão, porque anunciar o conteúdo facilita furto de correspondência. Aberto, a aba e o forro repetem a instrução e o telefone; assim, com ou sem a carta, o cliente sabe o que fazer.", T=17)
    cabeca(p, "Para que serve o envelope", "Protege por fora e repete a instrução por dentro")
    ch = 116
    y1 = 104
    n1, n2, n3 = (32, 190), (275, 290), (618, 190)
    # linha 1
    for a, b, t in ((n1, n2, 1.4), (n2, n3, 3.4)):
        d = f"M{a[0] + a[1]},{y1 + ch / 2} L{b[0] - 8},{y1 + ch / 2}"
        p.add(aresta(p, d, t, 0.5, MENTA, 2.5), ponta(p, b[0] - 2, y1 + ch / 2, 0, t, MENTA, 9), p.ponto(d, t + 0.3, 0.8, 4.5))
    p.add(bloco(p, n1[0], y1, n1[1], ch, [("1", "titulo", 20, MENTA), ("No caminho", "SemiBold", 14.5, None), ("o envelope viaja até", "Regular", 12.5, None), ("a casa do cliente", "Regular", 12.5, None)], 0.4))
    p.add(p.g("pop", 2.2, 0.6, f"<rect x='{n2[0]}' y='{y1}' width='{n2[1]}' height='{ch}' rx='14' fill='{CARD}' stroke='{LINHA}' stroke-width='1.5'/>",
              mini_fechado(p, n2[0] + 16, y1 + 26), p.txt(n2[0] + 128, y1 + 34, "2", 20, "titulo", MENTA),
              p.txt(n2[0] + 128, y1 + 55, "Frente discreta", 14.5, "SemiBold", NEVOA),
              p.txt(n2[0] + 128, y1 + 73, "Logo, destinatário", 12, "Regular", NEVOA),
              p.txt(n2[0] + 128, y1 + 88, "e remetente.", 12, "Regular", NEVOA),
              p.txt(n2[0] + 128, y1 + 104, "Não cita o cartão.", 12, "SemiBold", MENTA)))
    p.add(p.g("fade", 3.0, 0.6, p.txt(n2[0] + n2[1] / 2, y1 + ch + 22, "Anunciar o conteúdo facilita furto de correspondência", 12, "Regular", SUAVE, "middle"), dx=0, dy=6))
    p.add(bloco(p, n3[0], y1, n3[1], ch, [("3", "titulo", 20, MENTA), ("O cliente abre", "SemiBold", 14.5, None), ("e levanta a aba", "Regular", 12.5, None)], 4.2))
    # volta para a linha 2
    y2 = 300
    c2 = y2 + ch / 2
    d = f"M{n3[0] + n3[1] / 2},{y1 + ch} L{n3[0] + n3[1] / 2},268 L{n1[0] + 111},268 L{n1[0] + 111},{y2 - 6}"
    p.add(aresta(p, d, 5.0, 1.0, MENTA, 2.5), ponta(p, n1[0] + 111, y2 - 1, 90, 5.4, MENTA, 9), p.ponto(d, 5.4, 1.4, 4.5))
    n4 = (32, 244)
    p.add(p.g("pop", 6.4, 0.6, f"<rect x='{n4[0]}' y='{y2}' width='{n4[1]}' height='{ch}' rx='14' fill='{CARD}' stroke='{LINHA}' stroke-width='1.5'/>",
              mini_aberto(p, n4[0] + 12, y2 + 28, 84, 58), p.txt(n4[0] + 112, y2 + 36, "4", 20, "titulo", MENTA),
              p.txt(n4[0] + 112, y2 + 58, "Aba e forro", 14.5, "SemiBold", NEVOA),
              p.txt(n4[0] + 112, y2 + 77, "repetem a instrução", 12, "Regular", NEVOA),
              p.txt(n4[0] + 112, y2 + 93, "e o telefone", 12, "Regular", NEVOA)))
    p.add(p.g("fade", 7.0, 0.6, p.txt(n4[0] + n4[1] / 2, y2 + ch + 20, "“Marque a hora em uma loja", 11.5, "Regular", SUAVE, "middle"),
              p.txt(n4[0] + n4[1] / 2, y2 + ch + 36, "· Ligue 0800 000 0002”", 11.5, "Regular", SUAVE, "middle"), dx=0, dy=6))
    # decisão
    dx0, dw = 300, 140
    ydc = c2
    d = f"M{n4[0] + n4[1]},{c2} L{dx0 - 4},{c2}"
    p.add(aresta(p, d, 7.2, 0.5, MENTA, 2.5), ponta(p, dx0 + 1, c2, 0, 7.2, MENTA, 9), p.ponto(d, 7.5, 0.6, 4.5))
    p.add(p.g("pop", 7.8, 0.6, f"<polygon points='{dx0 + dw / 2},{ydc - 58} {dx0 + dw},{ydc} {dx0 + dw / 2},{ydc + 58} {dx0},{ydc}' fill='{NEVOA}'/>",
              p.txt(dx0 + dw / 2, ydc - 4, "A carta se", 12.5, "SemiBold", PROFUNDO, "middle"), p.txt(dx0 + dw / 2, ydc + 13, "perdeu?", 12.5, "SemiBold", PROFUNDO, "middle")))
    ox, ow, oh = 488, 176, 64
    saidas = [(c2 - 52 - oh / 2, "Sim", ["A instrução continua", "no envelope"]), (c2 + 52 - oh / 2, "Não", ["Carta e envelope dizem", "a mesma coisa"])]
    fx, fw = 690, 118
    for k, (yy, rot, ls) in enumerate(saidas):
        ini = 8.6 + k * 0.7
        cyk = yy + oh / 2
        d = f"M{dx0 + dw - 6},{c2 - 12 + k * 24} C{dx0 + dw + 20},{c2 - 12 + k * 24} {ox - 24},{cyk} {ox},{cyk}"
        p.add(aresta(p, d, ini, 0.5, MENTA, 2.5), p.ponto(d, ini + 0.3, 0.6, 4))
        p.add(p.g("fade", ini + 0.2, 0.4, f"<rect x='{ox - 66}' y='{cyk - 11 - (14 if k == 0 else -14)}' width='44' height='22' rx='11' fill='{MENTA}'/>",
                  p.txt(ox - 44, cyk + 4 - (14 if k == 0 else -14), rot, 12, "SemiBold", PROFUNDO, "middle"), dx=0, dy=0))
        p.add(bloco(p, ox, yy, ow, oh, [(ls[0], "SemiBold", 12.5, None), (ls[1], "Regular", 12.5, None)], ini + 0.3, "claro", rx=12))
        d2 = f"M{ox + ow},{cyk} C{ox + ow + 12},{cyk} {fx - 14},{c2} {fx},{c2}"
        p.add(aresta(p, d2, ini + 0.9, 0.5, MENTA, 2.2), p.ponto(d2, ini + 1.1, 0.6, 3.5))
    p.add(p.g("pop", 10.8, 0.7, f"<rect x='{fx}' y='{c2 - 44}' width='{fw}' height='88' rx='16' fill='{MENTA}'/>",
              p.txt(fx + fw / 2, c2 - 8, "O cliente", 13.5, "SemiBold", PROFUNDO, "middle"), p.txt(fx + fw / 2, c2 + 10, "sabe o que", 13.5, "SemiBold", PROFUNDO, "middle"),
              p.txt(fx + fw / 2, c2 + 28, "fazer", 13.5, "SemiBold", PROFUNDO, "middle")))
    rodape(p, "Frente e interior em docs/6-pecas/pecas-e-mensagens.md. Os textos do interior mudam conforme o tipo de cartão.")
    return p.salvar("envelope-fluxo.svg")


# ---------------------------------------------------------------- principal
def main():
    tam = {"capa": capa(), "numeros": numeros()}
    for n in range(1, 12):
        tam[f"cap-{n:02d}"] = capitulo(n)
    tam["mapa"] = mapa_leitura()
    tam["regra"] = regra_unica()
    tam["conta"] = conta_financeira()
    tam["experimento"] = experimento()
    tam["carta-vitrine"] = vitrine_carta()
    tam["carta-fluxo"] = fluxo_carta()
    tam["env-vitrine"] = vitrine_envelope()
    tam["env-fluxo"] = fluxo_envelope()
    tam["funil-google"] = etapas("funil-google-play.svg", "Da avaliação negativa ao desbloqueio", "Google Play, 40.000 avaliações de jan/2024 a dez/2026",
                                 [("Negativas", "19.121", "1 ou 2 estrelas"), ("Sobre cartão", "570", "3,0% das negativas"),
                                  ("Caminho até o uso", "165", "29% das de cartão"), ("Desbloqueio", "35", "21% do caminho")],
                                 "Fonte: avaliações públicas da Google Play, coletadas em 05/12/2026. Pesquisa 3.",
                                 "Das 19.121 avaliações negativas, 570 são sobre cartão, 165 tratam do caminho até o primeiro uso e 35 do desbloqueio.")
    tam["canais"] = canais("instrucoes-desbloqueio.svg")
    tam["caminho"] = barras("caminho-composicao.svg", "O que trava o caminho até o primeiro uso",
                            "165 avaliações negativas da Google Play; uma avaliação pode citar mais de um passo",
                            [("Acesso ao app", 74), ("Recebimento ou entrega", 44), ("Desbloqueio ou ativação", 35), ("Cartão não aparece no app", 24), ("Senha do cartão", 11)],
                            "Fonte: avaliações públicas da Google Play, 05/12/2026. Pesquisa 3, seção 1.2.",
                            "Acesso ao app 74, recebimento ou entrega 44, desbloqueio ou ativação 35, cartão que não aparece no app 24 e senha do cartão 11 avaliações.")
    tam["base"] = funil("linha-de-base.svg", "Linha de base simulada: onde os cartões ficam", "10.000 cartões enviados em um mês; números ilustrativos",
                        [("Enviados a quem quer", 7590, "76% dos enviados"), ("Entregues", 7265, "96% da etapa anterior"),
                         ("Desbloqueados", 5841, "80% da etapa anterior"), ("Primeiro uso em 30 dias", 4799, "63,2% de quem quer")],
                        "2.791 parados", "Fonte: scripts/simular_baseline.py, semente 2026. Etapa 1.",
                        "De 7.590 cartões enviados a quem quer, 7.265 são entregues, 5.841 desbloqueados e 4.799 chegam ao primeiro uso em 30 dias; 2.791 ficam parados por mês.")
    tam["rice"] = barras("rice-emprestimo.svg", "Prioridade no cartão do empréstimo (RICE revisado)",
                         "Alcance × impacto × confiança ÷ esforço; alcance da linha de base simulada",
                         [("S4 Aviso de envio e entrega", 4464), ("S2 Instrução no envelope", 4281), ("S5 Cartão na tela inicial", 2790), ("S1 Regra única", 1404),
                          ("S3 Consulta do atendente", 1365), ("S7 Preparação da ida à loja", 1228), ("S6 Telefone quando o app falha", 658),
                          ("S8 Situação com motivo", 244), ("S9 Familiar ou procurador", 56)],
                         "Fonte: docs/2-solucao/00-priorizacao.md. Notas ancoradas em referências externas, ver a régua.",
                         "Pontuação RICE: aviso de envio e entrega 4.464, instrução no envelope 4.281, cartão na tela inicial 2.790, regra única 1.404 e demais soluções abaixo de 1.400.",
                         passo=40, alt=22)
    tam["parados"] = barras("parados-por-ano.svg", "Onde ficam os 33.492 cartões parados em um ano",
                            "Cartões enviados a quem quer, sem primeiro uso em 30 dias; 10.000 enviados por mês, números simulados",
                            [("Tentaram e não desbloquearam", 17088), ("Desbloquearam e não usaram", 12504), ("Não receberam o cartão", 3900)],
                            "Fonte: scripts/estimar_impacto.py sobre data/sintetico/baseline.csv (12 meses iguais ao mês simulado).",
                            "17.088 cartões tentaram e não desbloquearam, 12.504 desbloquearam e não usaram e 3.900 não receberam o cartão.")
    tam["receita"] = faixas("receita-cenarios.svg", "O problema inteiro e o que cada cenário recupera",
                            "Receita bruta por ano; teto: todos os cartões com função crédito",
                            [("Problema inteiro (33.492 cartões)", 3.48, 10.62, "R$ 3,5 a 10,6 mi", True), ("Cenário otimista (+6 pontos)", 0.57, 1.73, "R$ 0,57 a 1,73 mi", False),
                             ("Cenário médio (+4 pontos)", 0.38, 1.16, "R$ 0,38 a 1,16 mi", False), ("Cenário cauteloso (+2 pontos)", 0.19, 0.58, "R$ 0,19 a 0,58 mi", False)], 12,
                            "Fonte: scripts/estimar_impacto.py; valor por cartão em docs/2-solucao/00-priorizacao.md.",
                            "O problema inteiro vale R$ 3,5 a 10,6 milhões por ano; o cenário otimista recupera R$ 0,57 a 1,73 milhão, o médio R$ 0,38 a 1,16 milhão e o cauteloso R$ 0,19 a 0,58 milhão.")
    for k, v in tam.items():
        print(f"{k:14s} {v / 1024:6.1f} KB")


if __name__ == "__main__":
    main()
