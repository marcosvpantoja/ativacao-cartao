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


# ---------------------------------------------------------------- peças comuns
def raio(x, y, esc, cor=MENTA, extra=""):
    return f"<g transform='translate({x:.1f},{y:.1f}) scale({esc})'{extra}><path d='{RAIO}' fill='{cor}'/></g>"


def bloco(p, x, y, w, h, linhas, ini, estilo="escuro", rx=14, dur=0.55):
    """Caixa com texto centrado. linhas: lista de (texto, fonte, tam, cor|None)."""
    fill, stroke, cor_txt = {"escuro": (CARD, LINHA, NEVOA), "claro": (NEVOA, NEVOA, PROFUNDO), "menta": (MENTA, MENTA, PROFUNDO),
                             "prog": (PROGRESSO, PROGRESSO, PROFUNDO)}[estilo]
    altura = sum(tam * 1.32 for _, _, tam, _ in linhas)
    yy = y + (h - altura) / 2
    partes = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"]
    for texto, fonte, tam, cor in linhas:
        yy += tam * 1.32
        partes.append(p.txt(x + w / 2, yy - tam * 0.3, texto, tam, fonte, cor or cor_txt, "middle"))
    return p.g("pop", ini, dur, *partes)


def aresta(p, d, ini, dur=0.6, cor=LINHA, esp=2.5, tracejado=False):
    tr = " stroke-dasharray='6 7'" if tracejado else ""
    cl = p.a("draw", ini, dur) if not tracejado else p.a("fade", ini, dur, 0, 0)
    pl = " pathLength='1'" if not tracejado else ""
    return f"<path d='{d}'{pl} fill='none' stroke='{cor}' stroke-width='{esp}' stroke-linecap='round'{tr} class='{cl}'/>"


def ponta(p, x, y, ang, ini, cor=LINHA, t=9):
    return (f"<g transform='translate({x},{y}) rotate({ang})'><polygon points='0,0 {-t * 1.5},{-t * .7} {-t * 1.5},{t * .7}' fill='{cor}' class='{p.a('fade', ini + .45, .3, 0, 0)}'/></g>")


# ---------------------------------------------------------------- gráficos
def barras(nome, titulo, sub, itens, maximo, fonte_txt, desc, formato=None, w=800):
    esq, larg_b, alt, passo = 318, 400, 22, 42
    h = 112 + passo * len(itens) + 52
    p = Painel(w, h, titulo, desc, T=10)
    p.add(p.txt(28, 46, titulo, 21, "titulo"), p.txt(28, 72, sub, 13, "Regular", SUAVE))
    p.add(f"<line x1='{esq}' y1='96' x2='{esq}' y2='{h - 56}' stroke='{LINHA}' stroke-width='1.5'/>")
    for i, (rot, v) in enumerate(itens):
        y = 104 + i * passo
        ini = 0.5 + i * 0.2
        wb = larg_b * v / maximo
        texto = formato(v) if formato else fmt(v)
        cor = MENTA if i == 0 else PROGRESSO
        p.add(p.g("fade", ini, 0.5, p.txt(esq - 14, y + 16, rot, 14, "Regular", NEVOA, "end"), dx=-10, dy=0))
        p.add(f"<rect x='{esq}' y='{y}' width='{wb:.1f}' height='{alt}' rx='5' fill='{cor}' class='{p.a('grow', ini, 0.95)}'/>")
        p.add(p.g("fade", ini + 0.8, 0.5, p.txt(esq + wb + 10, y + 16, texto, 14, "SemiBold", BRANCO), dx=-8, dy=0))
    p.add(p.txt(28, h - 20, fonte_txt, 11, "Regular", SUAVE))
    return p.salvar(nome)


def faixas(nome, titulo, sub, itens, maximo, fonte_txt, desc, w=800):
    esq, larg_b, alt, passo = 270, 440, 24, 54
    h = 118 + passo * len(itens) + 70
    p = Painel(w, h, titulo, desc, T=10)
    p.add(p.txt(28, 46, titulo, 21, "titulo"), p.txt(28, 72, sub, 13, "Regular", SUAVE))
    for k in range(0, maximo + 1, 2):
        x = esq + larg_b * k / maximo
        p.add(f"<line x1='{x:.1f}' y1='94' x2='{x:.1f}' y2='{h - 66}' stroke='{LINHA}' stroke-width='1' opacity='.7'/>",
              p.txt(x, h - 46, f"{k}", 11, "Regular", SUAVE, "middle"))
    p.add(p.txt(esq + larg_b, h - 28, "milhões de reais por ano", 11, "Regular", SUAVE, "end"))
    for i, (rot, lo, hi, texto, destaque) in enumerate(itens):
        y = 108 + i * passo
        ini = 0.5 + i * 0.35
        x0, wb = esq + larg_b * lo / maximo, max(larg_b * (hi - lo) / maximo, 4)
        cor = NEVOA if destaque else MENTA
        p.add(p.g("fade", ini, 0.5, p.txt(esq - 14, y + 17, rot, 14, "Regular", NEVOA, "end"), dx=-10, dy=0))
        p.add(f"<rect x='{x0:.1f}' y='{y}' width='{wb:.1f}' height='{alt}' rx='6' fill='{cor}' class='{p.a('grow', ini, 1.0)}'/>")
        p.add(p.g("fade", ini + 0.9, 0.5, p.txt(x0 + wb + 10, y + 17, texto, 14, "SemiBold", BRANCO), dx=-8, dy=0))
    p.add(p.txt(28, h - 12, fonte_txt, 11, "Regular", SUAVE))
    return p.salvar(nome)


def etapas(nome, titulo, sub, passos, fonte_txt, desc, w=800):
    n = len(passos)
    gap, cw = 26, (w - 56 - 26 * (n - 1)) / n
    h = 292
    p = Painel(w, h, titulo, desc, T=11)
    p.add(p.txt(28, 46, titulo, 21, "titulo"), p.txt(28, 72, sub, 13, "Regular", SUAVE))
    for i, (rot, val, nota) in enumerate(passos):
        x, y, ch = 28 + i * (cw + gap), 100, 140
        ini = 0.5 + i * 0.75
        ultimo = i == n - 1
        fill, stroke, c1, c2 = (MENTA, MENTA, PROFUNDO, PROFUNDO) if ultimo else (CARD, LINHA, MENTA, NEVOA)
        tam = 34
        while larg("titulo", val, tam) > cw - 24:
            tam -= 2
        p.add(p.g("pop", ini, 0.6,
                  f"<rect x='{x:.1f}' y='{y}' width='{cw:.1f}' height='{ch}' rx='16' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>",
                  p.txt(x + cw / 2, y + 58, val, tam, "titulo", c1, "middle"),
                  p.txt(x + cw / 2, y + 90, rot, 14, "SemiBold", c2, "middle"),
                  p.txt(x + cw / 2, y + 114, nota, 12, "Regular", PROFUNDO if ultimo else SUAVE, "middle")))
        if i < n - 1:
            x1, x2, ym = x + cw + 3, x + cw + gap - 3, y + ch / 2
            d = f"M{x1:.1f},{ym} L{x2:.1f},{ym}"
            p.add(aresta(p, d, ini + 0.45, 0.4, MENTA, 2.5), ponta(p, x2 + 2, ym, 0, ini + 0.1, MENTA, 8))
            p.add(p.ponto(d, ini + 0.9, 0.5, 3.5))
    p.add(p.txt(28, h - 24, fonte_txt, 11, "Regular", SUAVE))
    return p.salvar(nome)


def funil(nome, titulo, sub, passos, parados, fonte_txt, desc, w=800):
    """passos: (rótulo, valor, nota). Barras proporcionais ao primeiro valor; parados = (n, texto) desenhado em tracejado."""
    esq, larg_b, alt, passo = 250, 350, 34, 56
    h = 108 + passo * len(passos) + 64
    p = Painel(w, h, titulo, desc, T=11)
    p.add(p.txt(28, 46, titulo, 21, "titulo"), p.txt(28, 72, sub, 13, "Regular", SUAVE))
    base = passos[0][1]
    for i, (rot, v, nota) in enumerate(passos):
        y = 100 + i * passo
        ini = 0.5 + i * 0.6
        wb = larg_b * v / base
        ultimo = i == len(passos) - 1
        p.add(p.g("fade", ini, 0.5, p.txt(esq - 14, y + 22, rot, 14, "Regular", NEVOA, "end"), dx=-10, dy=0))
        p.add(f"<rect x='{esq}' y='{y}' width='{wb:.1f}' height='{alt}' rx='7' fill='{MENTA if ultimo else PROGRESSO}' class='{p.a('grow', ini, 0.9)}'/>")
        p.add(p.g("fade", ini + 0.7, 0.5, p.txt(esq + 14, y + 23, fmt(v), 16, "titulo", PROFUNDO),
                  p.txt(esq + larg_b + 12, y + 23, nota, 12, "Regular", SUAVE), dx=-6, dy=0))
        if ultimo:
            wp = larg_b - wb
            ini2 = ini + 1.2
            p.add(f"<rect x='{esq + wb + 2:.1f}' y='{y}' width='{wp - 2:.1f}' height='{alt}' rx='7' fill='none' stroke='{NEVOA}' stroke-width='1.6' stroke-dasharray='5 5' class='{p.a('fade', ini2, 0.6, 0, 0)}'/>")
            p.add(p.g("fade", ini2 + 0.2, 0.6, p.txt(esq + wb + wp / 2, y + 22, parados[1], 12, "SemiBold", NEVOA, "middle"), dx=0, dy=0))
    p.add(p.txt(28, h - 22, fonte_txt, 11, "Regular", SUAVE))
    return p.salvar(nome)


def canais(nome):
    cartoes = [("Telefone", "Cartilha do cartão consignado", "sem data"), ("App", "Resposta sobre segunda via", "05/2026"),
               ("App ou loja", "Resposta sobre o cartão benefício consignado", "09/2026"),
               ("Só loja", "Resposta sobre o cartão magnético do benefício", "10/2026")]
    w, h = 800, 372
    p = Painel(w, h, "Quatro instruções oficiais para o mesmo desbloqueio",
               "Telefone, app, app ou loja e só loja: o banco indica quatro canais diferentes para o mesmo desbloqueio, conforme o documento ou a resposta.", T=11)
    p.add(p.txt(28, 46, "Quatro instruções oficiais para o mesmo desbloqueio", 21, "titulo"),
          p.txt(28, 72, "O canal indicado muda conforme o tipo de cartão e a fonte", 13, "Regular", SUAVE))
    cw, gap = 172, 24
    for i, (canal, fonte, data) in enumerate(cartoes):
        x, y = 28 + i * (cw + gap), 100
        ini = 0.5 + i * 0.55
        partes = [f"<rect x='{x}' y='{y}' width='{cw}' height='150' rx='16' fill='{NEVOA}'/>",
                  p.txt(x + 16, y + 40, canal, 22, "titulo", PROFUNDO)]
        palavras, linha, linhas = fonte.split(), "", []
        for pal in palavras:
            if larg("Regular", (linha + " " + pal).strip(), 12.5) > cw - 32 and linha:
                linhas.append(linha)
                linha = pal
            else:
                linha = (linha + " " + pal).strip()
        linhas.append(linha)
        for k, l in enumerate(linhas):
            partes.append(p.txt(x + 16, y + 70 + k * 18, l, 12.5, "Regular", "#35524D"))
        partes.append(p.txt(x + 16, y + 132, data, 12, "SemiBold", PROFUNDO))
        p.add(p.g("fade", ini, 0.6, *partes, dx=0, dy=22))
    ini = 0.5 + 4 * 0.55 + 0.3
    ym = 296
    p.add(p.g("pop", ini, 0.6,
              f"<rect x='{w / 2 - 224}' y='{ym - 22}' width='448' height='44' rx='22' fill='{MENTA}'/>",
              p.txt(w / 2, ym + 6, "Qual vale para o cartão dele? O cliente não sabe", 15, "SemiBold", PROFUNDO, "middle")))
    p.add(f"<circle cx='{w / 2 - 224}' cy='{ym}' r='22' fill='none' stroke='{MENTA}' stroke-width='2' class='dot'><animate attributeName='r' values='22;34;22' dur='2.4s' repeatCount='indefinite'/><animate attributeName='opacity' values='.7;0;.7' dur='2.4s' repeatCount='indefinite'/></circle>")
    p.add(p.txt(28, h - 16, "Fonte: cartilha do banco e respostas públicas no Reclame Aqui. Pesquisa 3, seção 3.4.", 11, "Regular", SUAVE))
    return p.salvar(nome)


# ---------------------------------------------------------------- fluxogramas
MAPA = [("1", "Por que importa"), ("2", "O que mostram as fontes"), ("3", "Como o setor faz"), ("4", "Para quem"), ("5", "Como medir"),
        ("6", "O que fazer primeiro"), ("7", "A solução"), ("8", "A marca"), ("9", "O produto"), ("10", "O que chega ao cliente"),
        ("11", "Quanto vale e como provar")]


def mapa_leitura():
    w, h = 900, 330
    p = Painel(w, h, "Mapa de leitura: onze capítulos, do problema à prova",
               "Os capítulos 1 a 6 em uma linha, da esquerda para a direita, e os capítulos 7 a 11 na linha de baixo, da direita para a esquerda. Cada capítulo responde a uma pergunta e leva ao próximo.", T=15)
    nw, nh, gap, x0 = 124, 74, 24, 18
    pos = {}
    for i in range(11):
        if i < 6:
            pos[i] = (x0 + i * (nw + gap), 70)
        else:
            pos[i] = (x0 + (5 - (i - 6)) * (nw + gap), 214)
    p.add(p.txt(28, 40, "Mapa de leitura", 20, "titulo"))
    ritmo = 0.9
    for i in range(10):
        (xa, ya), (xb, yb) = pos[i], pos[i + 1]
        ini = 0.6 + i * ritmo
        if i == 5:
            d = f"M{xa + nw / 2},{ya + nh} L{xb + nw / 2},{yb}"
            ang, fx, fy = 90, xb + nw / 2, yb - 1
        elif i < 5:
            d = f"M{xa + nw},{ya + nh / 2} L{xb},{yb + nh / 2}"
            ang, fx, fy = 0, xb - 1, yb + nh / 2
        else:
            d = f"M{xa},{ya + nh / 2} L{xb + nw},{yb + nh / 2}"
            ang, fx, fy = 180, xb + nw + 1, yb + nh / 2
        p.add(aresta(p, d, ini, 0.5, MENTA, 2.5), ponta(p, fx, fy, ang, ini, MENTA, 8), p.ponto(d, ini + 0.3, 0.6, 4))
    for i, (num, rot) in enumerate(MAPA):
        x, y = pos[i]
        ini = 0.3 + i * ritmo
        ultimo = i == 10
        fill, c1, c2 = (MENTA, PROFUNDO, PROFUNDO) if ultimo else (CARD, MENTA, NEVOA)
        palavras, linha, linhas = rot.split(), "", []
        for pal in palavras:
            if larg("Regular", (linha + " " + pal).strip(), 12.5) > nw - 16 and linha:
                linhas.append(linha)
                linha = pal
            else:
                linha = (linha + " " + pal).strip()
        linhas.append(linha)
        partes = [f"<rect x='{x}' y='{y}' width='{nw}' height='{nh}' rx='14' fill='{fill}' stroke='{MENTA if not ultimo else MENTA}' stroke-width='1.5'/>",
                  p.txt(x + 14, y + 28, num, 20, "titulo", c1)]
        for k, l in enumerate(linhas[:2]):
            partes.append(p.txt(x + 14, y + 47 + k * 15, l, 12.5, "Regular", c2))
        p.add(p.g("pop", ini, 0.5, *partes))
    # marcador do fim, na primeira coluna da linha de baixo
    fx, fy = pos[10][0] - (nw + gap), 214
    p.add(p.g("fade", 0.3 + 10 * ritmo + 0.4, 0.6, raio(fx + nw / 2 - 18, fy + 6, 0.36), p.txt(fx + nw / 2, fy + 68, "proposta e piloto", 12, "Regular", SUAVE, "middle"), dx=-10, dy=0))
    p.add(p.txt(28, h - 18, "Cada capítulo responde a uma pergunta e leva ao próximo.", 12, "Regular", SUAVE))
    return p.salvar("mapa-leitura.svg")


def regra_unica():
    w, h = 900, 446
    p = Painel(w, h, "Antes e depois da regra única",
               "Hoje, o cliente com cartão recebe quatro instruções diferentes: telefone, app, app ou loja e só loja, e três conjuntos de telefones. Com a regra única, uma tabela por tipo de cartão lida por todos os canais: empréstimo desbloqueia pelo app ou pelo telefone; benefício, na loja com hora marcada.", T=13)
    p.add(p.txt(28, 40, "Antes e depois da regra única", 20, "titulo"))
    p.add(f"<line x1='450' y1='64' x2='450' y2='{h - 24}' stroke='{LINHA}' stroke-width='1.5' stroke-dasharray='4 6'/>")
    # lado esquerdo: hoje
    p.add(p.g("fade", 0.3, 0.5, p.txt(28, 88, "HOJE", 13, "SemiBold", SUAVE, ls=2), p.txt(28, 108, "Quatro canais para um desbloqueio", 15, "SemiBold", NEVOA), dx=0, dy=0))
    p.add(bloco(p, 28, 200, 104, 70, [("Cliente", "SemiBold", 14, None), ("com cartão", "Regular", 12, None)], 0.6))
    grupo = []
    for i, c in enumerate(["Telefone", "App", "App ou loja", "Só loja"]):
        y = 126 + i * 66
        ini = 1.0 + i * 0.5
        d = f"M132,235 C190,235 200,{y + 24} 262,{y + 24}"
        grupo += [aresta(p, d, ini, 0.5, SUAVE, 2.2, tracejado=True), bloco(p, 262, y, 150, 48, [(c, "SemiBold", 14, None)], ini + 0.3, rx=12)]
    p.add(p.g("dim", 5.0, 0.8, *grupo))
    p.add(p.g("fade", 3.4, 0.6, p.txt(337, 402, "e três conjuntos de telefones", 12.5, "Regular", SUAVE, "middle"), dx=0, dy=0))
    # lado direito: com a regra única
    t0 = 5.4
    p.add(p.g("fade", t0, 0.5, p.txt(478, 88, "COM A REGRA ÚNICA", 13, "SemiBold", MENTA, ls=2), p.txt(478, 108, "Uma tabela, por tipo de cartão", 15, "SemiBold", BRANCO), dx=0, dy=0))
    p.add(bloco(p, 478, 200, 104, 70, [("Cliente", "SemiBold", 14, None), ("com cartão", "Regular", 12, None)], t0 + 0.2))
    d1 = "M584,235 L626,235"
    p.add(aresta(p, d1, t0 + 0.7, 0.4, MENTA, 2.8), ponta(p, 628, 235, 0, t0 + 0.7, MENTA, 9), p.ponto(d1, t0 + 1.1, 0.5, 4))
    p.add(p.g("pop", t0 + 1.0, 0.6,
              f"<rect x='630' y='190' width='120' height='90' rx='16' fill='{MENTA}'/>", raio(669, 199, 0.2, PROFUNDO),
              p.txt(690, 248, "Tabela única", 13, "SemiBold", PROFUNDO, "middle"),
              p.txt(690, 265, "lida por todos os canais", 9.5, "Regular", PROFUNDO, "middle")))
    saidas = [(150, [("Empréstimo", "SemiBold", 13, None), ("app ou", "Regular", 12, None), ("telefone", "Regular", 12, None)]),
              (290, [("Benefício", "SemiBold", 13, None), ("loja, com", "Regular", 12, None), ("hora marcada", "Regular", 12, None)])]
    for k, (y, linhas) in enumerate(saidas):
        ini = t0 + 2.0 + k * 0.7
        d = f"M750,235 C768,235 762,{y + 36} 780,{y + 36}"
        p.add(aresta(p, d, ini, 0.5, MENTA, 2.5), p.ponto(d, ini + 0.35, 0.6, 4))
        p.add(bloco(p, 780, y, 100, 72, linhas, ini + 0.4, "claro", rx=12))
    p.add(p.txt(28, h - 14, "Regra única completa em docs/2-solucao/01-regra-unica.md.", 11, "Regular", SUAVE))
    return p.salvar("regra-unica.svg")


def conta_financeira():
    w, h = 900, 356
    p = Painel(w, h, "A conta do impacto financeiro, em seis passos",
               "De 7.590 cartões por mês enviados a quem quer, 4.799 chegam ao primeiro uso e 2.791 ficam parados. Em um ano são 33.492 cartões parados, multiplicados por R$ 104 a R$ 317 de receita bruta por cartão ativo por ano: R$ 3,5 a 10,6 milhões, um teto.", T=14)
    p.add(p.txt(28, 40, "A conta do impacto financeiro", 20, "titulo"))
    cw, ch = 140, 88
    n1, n2, n3 = (22, 140), (190, 66), (190, 222)
    n4, n5, n6 = (362, 222), (534, 222), (706, 212)
    w6, h6 = 172, 108
    ini = [0.4, 1.8, 2.2, 3.8, 5.2, 6.6]
    E = [(f"M{n1[0] + cw},{n1[1] + ch / 2 - 12} C{n1[0] + cw + 22},{n1[1] + 10} {n2[0] - 22},{n2[1] + ch / 2} {n2[0]},{n2[1] + ch / 2}", 1.2),
         (f"M{n1[0] + cw},{n1[1] + ch / 2 + 12} C{n1[0] + cw + 22},{n1[1] + ch - 8} {n3[0] - 22},{n3[1] + ch / 2} {n3[0]},{n3[1] + ch / 2}", 1.6),
         (f"M{n3[0] + cw},{n3[1] + ch / 2} L{n4[0]},{n4[1] + ch / 2}", 3.2),
         (f"M{n4[0] + cw},{n4[1] + ch / 2} L{n5[0]},{n5[1] + ch / 2}", 4.6),
         (f"M{n5[0] + cw},{n5[1] + ch / 2} L{n6[0]},{n6[1] + h6 / 2}", 6.0)]
    for d, t in E:
        p.add(aresta(p, d, t, 0.5, MENTA, 2.5), p.ponto(d, t + 0.3, 0.8, 4.5))
    p.add(bloco(p, *n1, cw, ch, [("7.590", "titulo", 22, MENTA), ("por mês, enviados", "Regular", 12, None), ("a quem quer o cartão", "Regular", 12, None)], ini[0]))
    p.add(bloco(p, *n2, cw, ch, [("4.799", "titulo", 22, PROFUNDO), ("com primeiro uso", "Regular", 12, None), ("63,2% em 30 dias", "SemiBold", 12, None)], ini[1], "prog"))
    p.add(bloco(p, *n3, cw, ch, [("2.791", "titulo", 22, PROFUNDO), ("parados por mês", "SemiBold", 12.5, None), ("36,8% do total", "Regular", 12, None)], ini[2], "claro"))
    p.add(bloco(p, *n4, cw, ch, [("33.492", "titulo", 22, MENTA), ("parados por ano", "Regular", 12, None), ("× 12 meses", "Regular", 12, None)], ini[3]))
    p.add(bloco(p, *n5, cw, ch, [("R$ 104–317", "titulo", 17, MENTA), ("por cartão ativo", "Regular", 12, None), ("por ano", "Regular", 12, None)], ini[4]))
    p.add(bloco(p, n6[0], n6[1], w6, h6, [("R$ 3,5 a 10,6", "titulo", 18, PROFUNDO), ("milhões por ano", "SemiBold", 13, None), ("receita bruta, teto", "Regular", 12, None)], ini[5], "menta", rx=16))
    p.add(p.txt(28, h - 18, "Para cada 10.000 cartões enviados por mês (simulado). Receita bruta, não lucro; supõe cartões com função crédito.", 11.5, "Regular", SUAVE))
    return p.salvar("conta-financeira.svg")


def experimento():
    w, h = 1000, 396
    p = Painel(w, h, "Desenho do experimento",
               "Cartões novos pedidos pelo cliente são sorteados, por cartão e dentro de cada tipo, entre controle (como hoje) e pacote novo (regra única, avisos, carta e app). Depois de 30 dias de janela, mede-se o primeiro uso e uma decisão combinada antes diz seguir (ganho dentro da meta e proteções intactas) ou parar (sem ganho ou proteção quebrada).", T=15)
    p.add(p.txt(28, 40, "Desenho do experimento", 20, "titulo"))
    ch = 78
    A, B = (22, 170, 150), (212, 170, 150)
    C1, C2 = (404, 102, 196), (404, 234, 196)
    D, E_ = (632, 170, 108), (772, 170, 200)
    cc = lambda b: b[1] + ch / 2
    caminhos = [
        (f"M{A[0] + A[2]},{cc(A)} L{B[0]},{cc(B)}", 1.0),
        (f"M{B[0] + B[2]},{cc(B) - 14} C{B[0] + B[2] + 24},{B[1] + 10} {C1[0] - 26},{cc(C1)} {C1[0]},{cc(C1)}", 2.0),
        (f"M{B[0] + B[2]},{cc(B) + 14} C{B[0] + B[2] + 24},{B[1] + ch - 6} {C2[0] - 26},{cc(C2)} {C2[0]},{cc(C2)}", 2.4),
        (f"M{C1[0] + C1[2]},{cc(C1)} C{C1[0] + C1[2] + 24},{cc(C1)} {D[0] - 26},{cc(D) - 12} {D[0]},{cc(D) - 8}", 3.6),
        (f"M{C2[0] + C2[2]},{cc(C2)} C{C2[0] + C2[2] + 24},{cc(C2)} {D[0] - 26},{cc(D) + 12} {D[0]},{cc(D) + 8}", 3.8),
        (f"M{D[0] + D[2]},{cc(D)} L{E_[0]},{cc(E_)}", 5.0),
        (f"M{E_[0] + E_[2] / 2},{E_[1]} L{E_[0] + E_[2] / 2},{E_[1] - 34}", 6.6),
        (f"M{E_[0] + E_[2] / 2},{E_[1] + ch} L{E_[0] + E_[2] / 2},{E_[1] + ch + 34}", 6.9),
    ]
    for d, t in caminhos:
        p.add(aresta(p, d, t, 0.5, MENTA, 2.5), p.ponto(d, t + 0.3, 0.7, 4.5))
    p.add(bloco(p, *A, ch, [("Cartões novos", "SemiBold", 13.5, None), ("pedidos pelo", "Regular", 12, None), ("cliente", "Regular", 12, None)], 0.4))
    p.add(bloco(p, *B, ch, [("Sorteio", "SemiBold", 14, MENTA), ("por cartão, dentro", "Regular", 12, None), ("de cada tipo", "Regular", 12, None)], 1.4))
    p.add(bloco(p, *C1, ch, [("Controle", "SemiBold", 14, None), ("como hoje", "Regular", 12, None)], 2.6))
    p.add(bloco(p, *C2, ch, [("Pacote novo", "SemiBold", 14, PROFUNDO), ("regra única, avisos,", "Regular", 11.5, None), ("carta e app", "Regular", 11.5, None)], 2.8, "menta"))
    p.add(bloco(p, *D, ch, [("30 dias", "SemiBold", 14, MENTA), ("de janela", "Regular", 12, None)], 4.4))
    p.add(bloco(p, *E_, ch, [("Primeiro uso em até", "SemiBold", 12.5, PROFUNDO), ("30 dias, lido por tipo", "SemiBold", 12.5, PROFUNDO), ("decisão combinada antes", "Regular", 11.5, None)], 5.6, "claro"))
    p.add(bloco(p, 772, 72, 200, 64, [("Seguir", "titulo", 16, PROFUNDO), ("ganho dentro da meta e", "Regular", 11.5, None), ("proteções intactas", "Regular", 11.5, None)], 7.2, "menta", rx=14))
    p.add(bloco(p, 772, 248 + 34, 200, 64, [("Parar", "titulo", 16, NEVOA), ("sem ganho ou", "Regular", 11.5, None), ("proteção quebrada", "Regular", 11.5, None)], 7.5, "escuro", rx=14))
    p.add(p.txt(28, h - 18, "Um plano, não um resultado: nenhum teste foi feito. Detalhes em docs/7-proposta/plano-de-experimento.md.", 11.5, "Regular", SUAVE))
    return p.salvar("experimento.svg")


# ---------------------------------------------------------------- capa, números, capítulos
def foto_b64():
    im = Image.open(FOTO).convert("RGB")
    W, H = 560, 500
    esc = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
    x = round((im.width - W) * 0.58)
    y = round((im.height - H) * 0.26)
    im = im.crop((x, y, x + W, y + H))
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
    # foto
    p.defs.append("<clipPath id='fotoc'><path d='M0,0 H310 A250,250 0 0 1 560,250 V500 H0 Z'/></clipPath>")
    p.add(p.g("fade", 0.3, 1.0, f"<g transform='translate(944,70)'><g clip-path='url(#fotoc)'><image width='560' height='500' preserveAspectRatio='xMidYMid slice' "
                                  f"xlink:href='data:image/jpeg;base64,{foto_b64()}'/></g></g>", dx=40, dy=0))
    # logo no canto
    p.add(p.g("fade", 0.4, 0.6, raio(1388, 40, 0.2), p.txt(1420, 66, "Ágil", 30, "SemiBold", BRANCO), dx=0, dy=-10))
    # cartão, com flutuação própria
    p.css_extra += (".flut{animation:flut 5s ease-in-out infinite alternate}.flut2{animation:flut 4s ease-in-out -2s infinite alternate}"
                    "@keyframes flut{from{transform:translateY(0)}to{transform:translateY(-9px)}}")
    cartao = (f"<g transform='translate(970,415) rotate(-10)'><rect x='-155' y='-100' width='310' height='196' rx='22' fill='url(#cg)'/>"
              + raio(-130, -76, 0.17, PROFUNDO)
              + p.txt(-104, -56, "Ágil", 26, "SemiBold", PROFUNDO)
              + "<rect x='-130' y='-8' width='46' height='36' rx='8' fill='#D9B86A'/>"
              + p.txt(-130, 76, "•••• 7305", 20, "Regular", PROFUNDO, ls=2.4) + "</g>")
    p.defs.append("<linearGradient id='cg' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#5CFFC8'/><stop offset='1' stop-color='#32E5A6'/></linearGradient>")
    p.add(p.g("fade", 1.0, 0.9, f"<g class='flut'>{cartao}</g>", dx=-60, dy=20))
    # selos
    p.add(p.g("pop", 2.2, 0.5, f"<g class='flut2'><rect x='1283' y='110' width='177' height='48' rx='24' fill='{BRANCO}'/>" + p.txt(1371.5, 142, "Sem pressa", 20, "titulo", PROFUNDO, "middle") + "</g>"))
    p.add(p.g("pop", 2.5, 0.5, f"<g class='flut'><rect x='1373' y='488' width='107' height='48' rx='24' fill='{PROFUNDO}'/>" + p.txt(1426.5, 520, "Perto", 20, "titulo", BRANCO, "middle") + "</g>"))
    return p.salvar("capa.svg")


def numeros():
    w, h = 1000, 330
    p = Painel(w, h, "O estudo em números",
               "63,2% de primeiro uso em 30 dias na linha de base simulada; 33.492 cartões parados por ano para cada 10 mil enviados por mês; R$ 3,5 a 10,6 milhões de receita bruta que deixam de gerar, um teto; e, no cenário médio de +4 pontos, R$ 379 mil a 1,16 milhão por ano.", T=10)
    dados = [("63,2%", "de primeiro uso em 30 dias", "mais de 1 em cada 3 cartões fica parado", "SIMULADO"),
             ("33.492", "cartões parados por ano", "para cada 10 mil cartões enviados por mês", "SIMULADO"),
             ("R$ 3,5 a 10,6 mi", "de receita bruta por ano", "que esses cartões deixam de gerar", "TETO"),
             ("R$ 379 mil a 1,16 mi", "por ano no cenário médio", "+4 pontos de primeiro uso, 3.644 cartões a mais", "HIPÓTESE")]
    cw, ch, gap = 488, 146, 24
    for i, (num, l1, l2, tag) in enumerate(dados):
        x, y = (i % 2) * (cw + gap), 0 if i < 2 else ch + gap
        ini = 0.3 + i * 0.45
        tam = 54
        while larg("titulo", num, tam) > cw - 56:
            tam -= 2
        tw = larg("SemiBold", tag, 10.5, 1.2) + 22
        partes = [f"<rect x='{x + 4}' y='{y + 4}' width='{cw - 8}' height='{ch - 8}' rx='20' fill='{CARD}' stroke='{LINHA}' stroke-width='1.5'/>",
                  f"<rect x='{x + 4}' y='{y + 4}' width='7' height='{ch - 8}' rx='3.5' fill='{MENTA}'/>",
                  p.txt(x + 34, y + 70, num, tam, "titulo", MENTA),
                  p.txt(x + 34, y + 100, l1, 16, "SemiBold", BRANCO),
                  p.txt(x + 34, y + 122, l2, 13, "Regular", SUAVE),
                  f"<rect x='{x + cw - 22 - tw:.1f}' y='{y + ch - 50}' width='{tw:.1f}' height='24' rx='12' fill='none' stroke='{MENTA}' stroke-opacity='.6'/>",
                  p.txt(x + cw - 22 - tw / 2, y + ch - 33.5, tag, 10.5, "SemiBold", NEVOA, "middle", ls=1.2)]
        p.add(p.g("fade", ini, 0.7, *partes, dx=0, dy=18))
    return p.salvar("numeros.svg")


ATOS = {1: "ATO I · O PROBLEMA", 2: "ATO I · O PROBLEMA", 3: "ATO II · CONTEXTO E MÉTRICA", 4: "ATO II · CONTEXTO E MÉTRICA", 5: "ATO II · CONTEXTO E MÉTRICA",
        6: "ATO III · A RESPOSTA", 7: "ATO III · A RESPOSTA", 8: "ATO III · A RESPOSTA", 9: "ATO III · A RESPOSTA", 10: "ATO III · A RESPOSTA", 11: "ATO IV · A PROVA"}


def capitulo(n):
    w, h = 1000, 104
    p = Painel(w, h, f"Capítulo {n} de 11", f"Faixa de progresso da leitura: capítulo {n} de 11. {ATOS[n].title()}.", T=8)
    p.add(p.txt(32, 38, ATOS[n], 12.5, "SemiBold", MENTA, ls=2.4))
    p.add(p.txt(32, 86, f"{n:02d}", 46, "titulo", BRANCO))
    p.add(p.txt(32 + larg("titulo", f"{n:02d}", 46) + 10, 86, "de 11", 16, "Regular", SUAVE))
    x0, x1, y = 380, 960, 58
    passo = (x1 - x0) / 10
    xa = x0 + (n - 1) * passo
    p.add(f"<line x1='{x0}' y1='{y}' x2='{x1}' y2='{y}' stroke='{LINHA}' stroke-width='3' stroke-linecap='round'/>")
    p.add(f"<line x1='{x0}' y1='{y}' x2='{xa:.1f}' y2='{y}' stroke='{MENTA}' stroke-width='3.5' stroke-linecap='round' class='{p.a('grow', 0.3, 1.4)}'/>" if n > 1 else "")
    for i in range(1, 12):
        x = x0 + (i - 1) * passo
        if i < n:
            p.add(f"<circle cx='{x:.1f}' cy='{y}' r='6' fill='{MENTA}'/>")
        elif i > n:
            p.add(f"<circle cx='{x:.1f}' cy='{y}' r='5.5' fill='{PROFUNDO}' stroke='{LINHA}' stroke-width='2'/>")
    # nó ativo e raio
    p.add(f"<circle cx='{xa:.1f}' cy='{y}' r='13' fill='none' stroke='{MENTA}' stroke-width='2' class='dot'><animate attributeName='r' values='13;24;13' dur='2.6s' repeatCount='indefinite'/><animate attributeName='opacity' values='.8;0;.8' dur='2.6s' repeatCount='indefinite'/></circle>")
    p.add(p.g("pop", 1.2, 0.5, f"<circle cx='{xa:.1f}' cy='{y}' r='15' fill='{MENTA}'/>", raio(xa - 6.2, y - 9.2, 0.123, PROFUNDO)))
    p.add(p.txt(xa, y + 42, f"capítulo {n}", 12, "SemiBold", NEVOA, "middle"))
    return p.salvar(f"cap-{n:02d}.svg")


# ---------------------------------------------------------------- principal
def main():
    tam = {}
    tam["capa"] = capa()
    tam["numeros"] = numeros()
    for n in range(1, 12):
        tam[f"cap-{n:02d}"] = capitulo(n)
    tam["mapa"] = mapa_leitura()
    tam["regra"] = regra_unica()
    tam["conta"] = conta_financeira()
    tam["experimento"] = experimento()
    tam["funil-google"] = etapas("funil-google-play.svg", "Da avaliação negativa ao desbloqueio", "Google Play, 40.000 avaliações de jan/2024 a dez/2026",
                                 [("Negativas", "19.121", "1 ou 2 estrelas"), ("Sobre cartão", "570", "3,0% das negativas"),
                                  ("Caminho até o uso", "165", "29% das de cartão"), ("Desbloqueio", "35", "21% do caminho")],
                                 "Fonte: avaliações públicas da Google Play, coletadas em 05/12/2026. Pesquisa 3.",
                                 "Das 19.121 avaliações negativas, 570 são sobre cartão, 165 tratam do caminho até o primeiro uso e 35 do desbloqueio.")
    tam["canais"] = canais("instrucoes-desbloqueio.svg")
    tam["caminho"] = barras("caminho-composicao.svg", "O que trava o caminho até o primeiro uso",
                            "165 avaliações negativas da Google Play; uma avaliação pode citar mais de um passo",
                            [("Acesso ao app", 74), ("Recebimento ou entrega", 44), ("Desbloqueio ou ativação", 35), ("Cartão não aparece no app", 24), ("Senha do cartão", 11)], 80,
                            "Fonte: avaliações públicas da Google Play, 05/12/2026. Pesquisa 3, seção 1.2.",
                            "Acesso ao app 74, recebimento ou entrega 44, desbloqueio ou ativação 35, cartão que não aparece no app 24 e senha do cartão 11 avaliações.")
    tam["base"] = funil("linha-de-base.svg", "Linha de base simulada: onde os cartões ficam", "10.000 cartões enviados em um mês; números ilustrativos",
                        [("Enviados a quem quer", 7590, "76% dos enviados"), ("Entregues", 7265, "96% da etapa anterior"),
                         ("Desbloqueados", 5841, "80% da etapa anterior"), ("Primeiro uso em 30 dias", 4799, "63,2% de quem quer")],
                        (2791, "2.791 parados por mês"), "Fonte: scripts/simular_baseline.py, semente 2026. Etapa 1.",
                        "De 7.590 cartões enviados a quem quer, 7.265 são entregues, 5.841 desbloqueados e 4.799 chegam ao primeiro uso em 30 dias; 2.791 ficam parados.")
    tam["rice"] = barras("rice-emprestimo.svg", "Prioridade no cartão do empréstimo (RICE revisado)",
                         "Alcance × impacto × confiança ÷ esforço; alcance da linha de base simulada",
                         [("S4 Aviso de envio e entrega", 4464), ("S2 Instrução no envelope", 4281), ("S5 Cartão na tela inicial", 2790), ("S1 Regra única", 1404),
                          ("S3 Consulta do atendente", 1365), ("S7 Preparação da ida à loja", 1228), ("S6 Telefone quando o app falha", 658),
                          ("S8 Situação com motivo", 244), ("S9 Familiar ou procurador", 56)], 4700,
                         "Fonte: docs/2-solucao/00-priorizacao.md. Notas ancoradas em referências externas, ver a régua.",
                         "Pontuação RICE: aviso de envio e entrega 4.464, instrução no envelope 4.281, cartão na tela inicial 2.790, regra única 1.404 e demais soluções abaixo de 1.400.")
    tam["parados"] = barras("parados-por-ano.svg", "Onde ficam os 33.492 cartões parados em um ano",
                            "Cartões enviados a quem quer, sem primeiro uso em 30 dias; 10.000 enviados por mês, números simulados",
                            [("Tentaram e não desbloquearam", 17088), ("Desbloquearam e não usaram", 12504), ("Não receberam o cartão", 3900)], 18000,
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
