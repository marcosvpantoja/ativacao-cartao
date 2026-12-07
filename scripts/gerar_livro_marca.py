"""Monta docs/3-marca/index.html: livro de marca do Ágil (banco fictício) em lâminas de 1400 px.
Composição e ordem das lâminas seguem a referência Kollab (Behance); logotipo, textos, símbolo e peças são próprios.
Fotos: Unsplash (ver docs/3-marca/creditos-imagens.md)."""
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
CAB = (RAIZ / "scripts" / "marca_cabeca.html").read_text(encoding="utf-8")
RAIO = "<svg viewBox='0 0 106 150'><use href='#raio'/></svg>"

def homografia(src, dst):
    """Matriz 3x3 que leva os 4 pontos src aos 4 pontos dst (eliminação de Gauss)."""
    A = []
    for (x, y), (X, Y) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y, X]); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y, Y])
    n = 8
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[piv] = A[piv], A[i]
        d = A[i][i]; A[i] = [v / d for v in A[i]]
        for r in range(n):
            if r != i:
                f = A[r][i]; A[r] = [a - f * b for a, b in zip(A[r], A[i])]
    h = [A[i][8] for i in range(n)] + [1]
    return h
def matrix3d(w, h, quad):
    H = homografia([(0, 0), (w, 0), (w, h), (0, h)], quad)
    a, b, c, d, e, f, g, i, j = H
    return "matrix3d(%s)" % ",".join("%.8f" % v for v in [a, d, 0, g, b, e, 0, i, 0, 0, 1, 0, c, f, 0, j])

def P(txt, cls, x, y, extra=""):
    return "<span class='p %s' style='left:%spx;top:%spx;%s'>%s</span>" % (cls, x, y, extra, txt)
def LG(tam, cls="", style=""):
    return "<span class='lg %s' style='font-size:%spx;%s'>%sÁgil</span>" % (cls, tam, style, RAIO)
def ARC(cx, cy, r):
    return "<i class='arco' style='left:%spx;top:%spx;width:%spx;height:%spx'></i>" % (cx - r, cy - r, 2 * r, 2 * r)
def TAGS(esq, dir_="/ 2026 / Marca", y=80):
    return "<span class='a t' style='left:80px;top:%spx'>%s</span><span class='a t' style='right:80px;top:%spx'>%s</span>" % (y, esq, y, dir_)
def LAM(h, cls, corpo, id_=""):
    return "<section class='lam %s' style='height:%spx' %s>%s</section>\n" % (cls, h, ("id='%s'" % id_) if id_ else "", corpo)
def Q(w, h, cls, corpo, style=""):
    return "<div class='q %s' style='width:%spx;height:%spx;%s'>%s</div>" % (cls, w, h, style, corpo)
def AV(img, x, y, s, extra=""):
    return "<i class='av' style='left:%spx;top:%spx;width:%spx;height:%spx;background-image:url(img/%s);%s'></i>" % (x, y, s, s, img, extra)
def CARTAO(x, y, rot, esc=1.0, extra=""):
    return ("<div class='cartao' style='left:%spx;top:%spx;transform-origin:0 0;transform:rotate(%sdeg) scale(%s);%s'>"
            "<svg class='sim' viewBox='0 0 106 150'><use href='#raio'/></svg><i class='chip'></i><i class='onda'></i><b class='nome'>Ágil</b></div>") % (x, y, rot, esc, extra)
def NAV(x, y, esc=1.0):
    return ("<div class='nav' style='left:%spx;top:%spx;transform-origin:0 0;transform:scale(%s)'><div class='pts'><u></u><u></u><u></u></div>"
            "<div class='aba'><i>%s</i>Ágil<b>×</b></div><div class='barra'><span>‹</span><span style='opacity:.4'>›</span><span>↻</span><span>⌂</span>"
            "<div class='url'><span>&#128274;&#xFE0E;</span>bancoagil.exemplo</div></div></div>") % (x, y, esc, RAIO)
def LOJA(x, y, esc=1.0):
    return ("<div class='loja' style='left:%spx;top:%spx;transform-origin:0 0;transform:scale(%s)'><div class='ic'>%s</div><h4>Ágil</h4><small>Banco</small>"
            "<span class='get'>OBTER</span><div class='lin'><div>98 mil avaliações<b>4,9</b>★★★★★</div><div>Idade<b>4+</b>anos</div><div>Ranking<b>Nº 3</b>Finanças</div></div></div>") % (x, y, esc, RAIO)
def PESSOA(img, x, y, h, extra=""):
    return "<img class='a' src='img/%s' alt='' style='left:%spx;top:%spx;height:%spx;%s'>" % (img, x, y, h, extra)

def FOTO(img, x, y, w, h, raio, pos="50% 30%", extra=""):
    return "<i class='foto' style='left:%spx;top:%spx;width:%spx;height:%spx;border-radius:%s;background-image:url(img/%s);background-position:%s;%s'></i>" % (x, y, w, h, raio, img, pos, extra)
CUNHA = "<i class='cunha'></i>"

# ---- arte do anúncio (1000 x 420), reutilizada ----
def ARTE_OUTDOOR():
    return ("<div class='prof' style='position:absolute;inset:0;overflow:hidden'>"
            + FOTO("f-senhora.jpg", 560, 40, 392, 340, "0 196px 0 0", "58% 28%") + CUNHA
            + LG(44, "", "position:absolute;left:48px;top:42px;color:#FCFCFC")
            + "<div class='a d' style='left:48px;top:150px;font-size:44px;color:#FCFCFC;line-height:1.05'><em>Seu cartão</em> chegou.<br>Falta só um passo.</div>"
            "<p class='a' style='left:48px;top:262px;width:330px;font-size:14px;line-height:1.3;color:#FCFCFC;font-weight:400'>Desbloqueie pelo aplicativo, pelo telefone ou na loja. A gente explica com calma.</p>"
            + P("bancoagil.exemplo", "m x", 48, 338, "font-size:11px;padding:7px 16px")
            + P("Humano", "b s", 500, 64) + P("Sem pressa", "e s", 850, 318)
            + "</div>")

# ---- tela do app (280 x 598) ----
def TELA_APP():
    return ("<div class='prof' style='position:absolute;left:0;top:0;right:0;height:300px;border-radius:0 0 30px 30px'>"
            + LG(21, "", "position:absolute;left:22px;top:54px;color:#FCFCFC") + P("Em dia", "m x", 196, 54)
            + "<span class='a' style='left:22px;top:104px;font-size:11px;opacity:.8'>Olá, Valdir</span>"
            "<span class='a d' style='left:22px;top:122px;font-size:29px'>Seu cartão<br>chegou.</span>"
            "<span class='a' style='left:22px;top:196px;font-size:11px;opacity:.8'>Falta só um passo para usar.</span>"
            "<span class='a men' style='left:22px;top:226px;width:236px;height:50px;border-radius:14px;display:grid;place-items:center;font:600 14px Poppins'>Desbloquear o cartão</span></div>"
            "<span class='a' style='left:22px;top:322px;font:500 12px Poppins'>Precisa de ajuda?</span><span class='a nev' style='right:22px;top:318px;font:500 10px Poppins;padding:4px 10px;border-radius:99px'>Ouvir 🔊</span>"
            "<div class='a' style='left:22px;top:352px;right:22px;display:flex;justify-content:space-between'>"
            + "".join("<div style='text-align:center;font-size:9px;font-weight:400'><i style='display:block;width:46px;height:46px;border-radius:50%%;background:url(img/%s) center/cover;margin-bottom:5px'></i>%s</div>" % (f, n)
                      for f, n in [("equipe-a.jpg", "Ana"), ("equipe-b.jpg", "Rafa"), ("equipe-c.jpg", "Lia"), ("equipe-d.jpg", "Téo")])
            + "</div><span class='a' style='left:22px;top:436px;font:500 12px Poppins'>Seu cartão</span>"
            "<div class='a' style='left:22px;right:22px;top:462px;display:flex;justify-content:space-between;font-size:11px;font-weight:400'><span>◉ Entregue em casa</span><b style='color:#23C48E;font-weight:600'>07/12</b></div>"
            "<div class='a' style='left:22px;right:22px;top:488px;display:flex;justify-content:space-between;font-size:11px;font-weight:400'><span>◉ Telefone do cartão</span><b style='font-weight:600'>0800 000 0001</b></div>"
            "<div class='a prof' style='left:16px;right:16px;bottom:16px;height:52px;border-radius:18px;display:flex;justify-content:space-around;align-items:center;font-size:8.5px;color:#D2FCE3'><span>⌂<br>Início</span><span>▤<br>Cartão</span><span>☏<br>Ajuda</span><span>◔<br>Perfil</span></div>")

L = []
# 01 capa
L.append(LAM(1000, "prof", ARC(-60, -220, 760) + ARC(1500, 1240, 760)
             + FOTO("f-senhora.jpg", 700, 110, 620, 780, "0 310px 0 0", "58% 30%") + CUNHA
             + LG(44, "", "position:absolute;left:80px;top:74px;color:#FCFCFC") + "<span class='a t' style='right:80px;top:80px'>/ 2026 / Marca</span>"
             + CARTAO(488, 508, -11, .68, "box-shadow:0 30px 60px rgba(0,0,0,.5)")
             + "<h1 class='a d' style='left:80px;top:318px;font-size:84px;line-height:1.0'>Identidade<br>de <em>marca</em></h1>"
             "<p class='a c' style='left:80px;top:848px;width:380px'>Banco fictício do estudo de caso de ativação de cartão.</p>"
             + P("Humano", "b s", 1150, 190, "font-size:16px;padding:10px 20px") + P("Sem pressa", "m s", 640, 300, "font-size:16px;padding:10px 20px"), "capa"))
# 02 colagem
t = lambda x, y, w, h, cls, c, st="": "<div class='a %s' style='left:%spx;top:%spx;width:%spx;height:%spx;border-radius:26px;overflow:hidden;%s'>%s</div>" % (cls, x, y, w, h, st, c)
col = (t(79, 81, 384, 420, "nev", FOTO("f-senhor.jpg", 44, 44, 296, 376, "0 148px 0 0", "54% 30%") + P("Confiável", "e x", 252, 70) + P("Claro", "b x", 22, 250))
       + t(79, 545, 384, 375, "prof", ARC(380, -60, 300) + CARTAO(118, 34, 12, .64, "box-shadow:0 20px 40px rgba(0,0,0,.45)"))
       + t(507, 81, 249, 246, "men", "<div class='a' style='left:44px;top:44px;width:340px;height:340px;border-radius:54px;background:#0c1110;transform:rotate(-14deg)'><i class='a prof' style='left:44px;top:60px;width:92px;height:92px;border-radius:22px;display:grid;place-items:center'><svg viewBox='0 0 106 150' style='width:38px;fill:#40FFBC'><use href='#raio'/></svg></i><i class='a bra' style='left:156px;top:60px;width:92px;height:92px;border-radius:22px'></i><i class='a' style='left:44px;top:172px;width:92px;height:92px;border-radius:22px;background:#23C48E'></i><i class='a' style='left:156px;top:172px;width:92px;height:92px;border-radius:22px;background:#1f2a28'></i></div>")
       + t(798, 81, 523, 246, "prof", NAV(112, 76, 1.0))
       + t(507, 370, 386, 258, "men", "<svg viewBox='0 0 106 150' style='position:absolute;left:144px;top:54px;width:106px;fill:#003734'><use href='#raio'/></svg>" + P("Calma", "b x", 96, 60) + P("Movimento", "b x", 244, 118) + P("Humano", "b x", 92, 182))
       + t(937, 367, 384, 218, "prof", "<div style='position:absolute;left:0;top:0;transform-origin:0 0;top:28px;transform:scale(.384)'><div style='position:relative;width:1000px;height:420px'>" + ARTE_OUTDOOR() + "</div></div>")
       + t(507, 674, 386, 246, "prof", LOJA(100, 54, .76))
       + t(937, 630, 384, 290, "men", "", "overflow:visible")
       + PESSOA("equipe-b.webp", 960, 560, 360, "clip-path:inset(0 0 0 0 round 0 0 26px 26px)") + P("Humano", "b x", 1230, 640) + P("Perto", "n x", 948, 760) + P("Sem pressa", "e x", 1220, 800))
L.append(LAM(1000, "bra", col))
# 03 logo
L.append(LAM(1000, "prof", ARC(0, -120, 760) + ARC(1560, -60, 760) + ARC(-120, 1180, 760) + ARC(1540, 1160, 760)
             + "<div class='a' style='inset:0;display:grid;place-items:center'>" + LG(118, "", "color:#FCFCFC") + "</div>"))
# 04 manifesto
L.append(LAM(1000, "prof", TAGS("Ágil · Banco para quem recebe benefício e crédito")
             + "<h1 class='a d' style='left:80px;top:205px;width:1240px;font-size:66px'><em>Ágil</em> é um banco <em>simples</em>, criado para <em>aproximar as pessoas</em> do seu dinheiro, do seu cartão e de um <em>atendimento de verdade.</em></h1>"
             "<p class='a c' style='left:80px;top:590px;width:460px'>A marca une a confiança que se espera de um banco com a familiaridade de quem explica com calma.</p>"
             "<div class='a c' style='left:800px;top:700px;width:520px'><div class='rot'>O desafio</div>Receber um cartão pelo correio pode ser confuso: é pelo aplicativo, pelo telefone ou na loja?<br><br>O Ágil precisava mostrar solidez e capacidade digital sem parecer frio nem apressado. A marca tinha de deixar o banco mais próximo e continuar firme, segura e confiável.</div>"))
# 05 três camadas
lin = lambda x: "<i class='a' style='left:%spx;top:322px;width:1px;height:130px;background:linear-gradient(#003734,transparent)'></i>" % x
L.append(LAM(1000, "nev", "<span class='a t' style='left:80px;top:80px'>Sistema de três camadas</span>"
             "<p class='a c' style='left:910px;top:74px;width:420px'>Observamos primeiro. A estratégia define a posição, a identidade a torna reconhecível e a aplicação a mantém consistente.</p>"
             "<b class='a d' style='left:128px;top:270px;font-size:25px'>Estratégia</b><b class='a d' style='left:626px;top:270px;font-size:25px'>Identidade</b><b class='a d' style='left:1040px;top:270px;font-size:25px'>Aplicação</b>"
             + lin(180) + lin(672) + lin(1105)
             + P("Posicionamento", "e", 126, 494) + P("Direção estratégica", "m", 196, 598) + P("Sistema de logotipo", "e", 560, 494) + P("Sistema de cores", "b", 660, 598)
             + P("Sistema tipográfico", "e", 560, 698) + P("Mensagens da marca", "m", 386, 792) + P("Identidade visual", "g", 760, 792)
             + P("Mensagens e redes", "e", 1010, 494) + P("Aplicações da marca", "b", 975, 598)))
# 06 oportunidade e solução
L.append(LAM(1000, "prof", "<span class='a t' style='right:80px;top:80px'>/ 2026 / Marca</span>"
             "<div class='a c' style='left:80px;top:74px;width:500px'><div class='rot'>A oportunidade</div>Muitos bancos digitais falam primeiro de tecnologia, velocidade e funções.<br><br>O Ágil tinha a chance de falar primeiro de clareza: uma experiência que acompanha, explica e fica perto de quem usa.</div>"
             "<div class='a c' style='left:80px;top:334px;width:500px'><div class='rot'>A solução</div>O resultado é um sistema de identidade que equilibra confiança financeira e energia digital acessível.<br><br>Um símbolo de formas encaixadas, um logotipo firme e uma paleta sólida, do Abismo à Menta, trabalham com composições modulares e mensagens claras em produtos, cartas e telas.</div>"
             "<p class='a d' style='left:80px;top:676px;width:1250px;font-size:37px;line-height:1.14'><em>Energia calma</em> é o papel do Ágil: juntar pessoas, dinheiro, cartão e atendimento em uma experiência só.</p>"
             "<p class='a d' style='left:80px;top:800px;width:1250px;font-size:37px;line-height:1.14'><em>Clareza</em> comunica acesso e apoio. <em>Movimento</em> representa o cartão que chega e funciona. Juntos, deixam o banco mais simples, mais perto e <em>mais humano.</em></p>"))
# 07 conceito
L.append(LAM(683, "prof", ARC(-40, -420, 760) + ARC(1560, -330, 760) + ARC(-40, 1210, 760) + ARC(1620, 1130, 760)
             + "<div class='a c' style='left:80px;top:74px;width:520px'><div class='rot'>Conceito do logotipo</div>O símbolo usa duas formas encaixadas para construir um raio.<br><br>A estrutura unida representa pessoas, dinheiro e atendimento funcionando como um sistema. A geometria inclinada traz movimento: o cartão que chega, o desbloqueio, o primeiro uso.</div>"
             "<div class='a c' style='left:825px;top:428px;width:510px'><div class='rot'>O nome</div>A palavra em negrito dá ao Ágil uma presença firme e acessível.<br><br>A construção forte sustenta a credibilidade de um banco; a forma direta mantém a marca simpática, fácil de reconhecer e legível em qualquer tela.</div>"))
# 08 propósito e pessoas
L.append(LAM(920, "nev", "<span class='a t' style='left:80px;top:80px'>Seu banco, com calma</span><span class='a t' style='right:80px;top:80px'>Uma experiência financeira mais clara</span>"
             "<h2 class='a d' style='left:80px;top:222px;width:1250px;font-size:57px'>Para que o <em>dia a dia com o banco</em> fique mais claro, mais <em>próximo</em> e fácil de resolver.</h2>"
             + AV("f-senhor.jpg", 636, 474, 144, "background-size:auto 230%;background-position:56% 16%") + P("Humano", "e", 736, 558)
             + AV("f-senhora.jpg", 260, 626, 144, "background-size:auto 230%;background-position:59% 18%") + P("Calmo", "m", 358, 714)
             + AV("f-telefone.jpg", 974, 626, 144, "background-size:auto 210%;background-position:44% 30%") + P("Confiável", "b", 1070, 714)))

# ---------- ícones ----------
IC = {"escudo": "<path d='M12 3l7 3v5c0 5-3.500 8-7 9.500C8.500 19 5 16 5 11V6z'/><path d='M9 11.500l2.200 2.200L15.500 9.500'/>",
      "banco": "<path d='M4 10h16L12 4zM6 10v7M10 10v7M14 10v7M18 10v7M4 19h16'/>",
      "sobe": "<path d='M4 16l5-5 4 3 6-7M14 7h5v5'/>",
      "cartao": "<rect x='3.500' y='6' width='17' height='12' rx='2.500'/><path d='M3.500 10.500h17M7 15h4'/>",
      "ciclo": "<path d='M19 9a7.500 7.500 0 0 0-13.500-2M5 4v4h4M5 15a7.500 7.500 0 0 0 13.500 2M19 20v-4h-4'/>",
      "etiqueta": "<path d='M4 5h7l9 9-6 6-9-9z'/><circle cx='8' cy='9' r='1.200'/>",
      "moeda": "<circle cx='12' cy='12' r='8.500'/><path d='M14.500 9.500c-.500-1-1.500-1.500-2.500-1.500-1.500 0-2.500.800-2.500 2s1 1.700 2.500 2 2.500.800 2.500 2-1 2-2.500 2c-1.200 0-2.200-.600-2.700-1.600M12 6.500v11'/>",
      "loja": "<path d='M4 10l1.500-5h13L20 10M5 10v9h14v-9M4 10h16M10 19v-5h4v5'/>",
      "fone": "<path d='M6 4h3l1.500 4-2 1.500a11 11 0 0 0 6 6l1.500-2 4 1.500v3c0 1-1 2-2 2C10 20 4 14 4 6c0-1 1-2 2-2z'/>",
      "som": "<path d='M4 10v4h3l5 4V6L7 10zM15.500 9a4 4 0 0 1 0 6M18 6.500a7.500 7.500 0 0 1 0 11'/>",
      "carta": "<rect x='3.500' y='6' width='17' height='12' rx='2'/><path d='M4 7l8 6 8-6'/>",
      "cadeado": "<rect x='5.500' y='10.500' width='13' height='9' rx='2'/><path d='M8.500 10.500V8a3.500 3.500 0 0 1 7 0v2.500'/>",
      "pessoa": "<circle cx='12' cy='8.500' r='3.500'/><path d='M5 19.500c1-4 4-5.500 7-5.500s6 1.500 7 5.500'/>",
      "agenda": "<rect x='4' y='5.500' width='16' height='14' rx='2'/><path d='M4 10h16M8.500 3.500v4M15.500 3.500v4'/>"}
def ICO(nome, cor, tam=24):
    return "<svg viewBox='0 0 24 24' style='width:%spx;height:%spx;fill:none;stroke:%s;stroke-width:1.900;stroke-linecap:round;stroke-linejoin:round;flex:none'>%s</svg>" % (tam, tam, cor, IC[nome].replace(".500", ".5").replace(".200", ".2").replace(".700", ".7").replace(".600", ".6").replace(".800", ".8").replace(".900", ".9"))
def PI(txt, ico, cls, x, y):
    cor = "#003734"
    return "<span class='p %s' style='left:%spx;top:%spx;display:flex;align-items:center;gap:11px;padding:13px 26px 13px 20px;font-size:21px'>%s%s</span>" % (cls, x, y, ICO(ico, "#23C48E" if cls in ("b", "n") else cor, 27), txt)
def CIRC(x, y, s, bg, ico, cor):
    return "<i class='a' style='left:%spx;top:%spx;width:%spx;height:%spx;border-radius:50%%;background:%s;display:grid;place-items:center'>%s</i>" % (x, y, s, s, bg, ICO(ico, cor, int(s * .46)))

# 09 construção do símbolo
S, OX, OY = 2.47, 596, 312
X = lambda x: OX + x * S
Y = lambda y: OY + y * S
def ext(p, q, k=1.9):
    (x1, y1), (x2, y2) = p, q; mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f'/>" % (X(mx + (x1 - mx) * k), Y(my + (y1 - my) * k), X(mx + (x2 - mx) * k), Y(my + (y2 - my) * k))
g = "<svg class='a' style='left:0;top:0' width='1400' height='991' viewBox='0 0 1400 991'><g stroke='#40FFBC' stroke-opacity='.3' stroke-width='1'>"
for yy in (0, 58, 90, 150): g += "<line x1='90' y1='%.1f' x2='1310' y2='%.1f'/>" % (Y(yy), Y(yy))
for a, b in [((2, 90), (50, 0)), ((96, 0), (59, 90)), ((104, 58), (30, 150)), ((46, 90), (30, 150)), ((54, 58), (46, 90))]: g += ext(a, b, 2.6)
for xx in (50, 96): g += "<line x1='%.1f' y1='150' x2='%.1f' y2='860'/>" % (X(xx), X(xx))
g += "</g><g fill='#23C48E' fill-opacity='.42'><polygon points='%s'/><polygon points='%s'/></g>" % (
    " ".join("%.1f,%.1f" % (X(a), Y(b)) for a, b in [(50, 0), (96, 0), (59, 90), (2, 90)]),
    " ".join("%.1f,%.1f" % (X(a), Y(b)) for a, b in [(54, 58), (104, 58), (30, 150), (46, 90)]))
g += "<g fill='#40FFBC'>"
for a, b in [(50, 0), (96, 0), (104, 58), (30, 150), (2, 90), (59, 90), (54, 58)]: g += "<circle cx='%.1f' cy='%.1f' r='7.5'/>" % (X(a), Y(b))
for a, b in [(72, 58), (46, 90), (78.1, 43.2), (88, 58), (41.9, 105.5), (30, 90), (66, 74)]: g += "<circle cx='%.1f' cy='%.1f' r='4.5'/>" % (X(a), Y(b))
g += "</g><g fill='#FCFCFC' font-family='Poppins' font-size='13' font-weight='400'>"
for tx, x, y in [("1x", 690, 165), ("1.25x", 975, 165), ("0.75x", 285, 388), ("1.25x", 1060, 388), ("2.75x", 285, 560), ("2.75x", 1060, 560), ("1x", 640, 836), ("1.25x", 905, 836)]:
    g += "<text x='%s' y='%s'>%s</text>" % (x, y, tx)
L.append(LAM(991, "prof", g + "</g></svg>", "construcao"))

# 10 pessoa + navegador
L.append(LAM(800, "", Q(700, 800, "nev",
    FOTO("f-senhor-celular.jpg", 196, 150, 308, 500, "154px", "76% 30%")
    + P("Sem pressa", "e s", 150, 340, "font-size:16px;padding:10px 20px") + P("Perto", "e s", 440, 410, "font-size:16px;padding:10px 20px") + P("Acessível", "m s", 128, 474, "font-size:16px;padding:10px 20px"))
    + Q(700, 800, "prof", NAV(140, 336, 1.4))))

# 11 ícones + telefone
pos = [("Cartão", "cartao", "b", 171, 112), ("Benefício", "banco", "n", 372, 112), ("Empréstimo", "moeda", "m", 126, 194), ("Segurança", "escudo", "b", 370, 194),
       ("Desbloqueio", "cadeado", "n", 156, 276), ("Loja", "loja", "m", 420, 276), ("Telefone", "fone", "m", 114, 358), ("Atendimento", "pessoa", "b", 330, 358),
       ("Entrega", "carta", "n", 180, 440), ("Ouvir", "som", "m", 392, 440), ("Marcar hora", "agenda", "b", 258, 522)]
app = lambda x, y, c, inner="", nome="": ("<i class='a' style='left:%spx;top:%spx;width:150px;height:150px;border-radius:36px;background:%s;display:grid;place-items:center;overflow:hidden'>%s</i>"
                                           "<span class='a' style='left:%spx;top:%spx;width:150px;text-align:center;color:#fff;font:400 22px Poppins'>%s</span>") % (x, y, c, inner, x, y + 160, nome)
tel = ("<div class='a' style='left:150px;top:118px;width:760px;height:1000px;border-radius:120px;background:#0b0f0e;box-shadow:inset 0 0 0 5px #2c3231,-16px 6px 0 #1a1f1e,-17px 7px 0 #454b4a;transform:rotate(-23deg);transform-origin:20% 20%'>"
       "<span class='a' style='left:96px;top:66px;color:#fff;font:600 28px Poppins'>11:52</span><i class='a' style='left:270px;top:56px;width:220px;height:50px;border-radius:30px;background:#000'></i>"
       + app(92, 190, "#003734", "<svg viewBox='0 0 106 150' style='width:58px;fill:#40FFBC'><use href='#raio'/></svg>", "Ágil")
       + app(282, 190, "#fff", "<div style='text-align:center;font-family:Poppins;color:#1c1c1e'><div style='font-size:20px;color:#e0483e;font-weight:500;margin-top:8px'>Segunda</div><div style='font-size:76px;font-weight:300;line-height:.95'>7</div></div>", "Agenda")
       + app(472, 190, "linear-gradient(135deg,#ffd76a,#ff8a5c 50%,#c86bd6)", "", "Fotos")
       + app(92, 430, "linear-gradient(160deg,#d7f0c2,#8fd0a0 60%,#7fb6e8)", "", "Mapas")
       + app(282, 430, "#16191a", "<div style='width:118px;height:118px;border-radius:50%;background:#fff;position:relative'><i style='position:absolute;left:58px;top:16px;width:3px;height:46px;background:#111;transform-origin:50% 100%;transform:rotate(20deg)'></i><i style='position:absolute;left:58px;top:28px;width:3px;height:34px;background:#111;transform-origin:50% 100%;transform:rotate(-58deg)'></i></div>", "Relógio")
       + app(472, 430, "linear-gradient(135deg,#59a8ff,#2f6fed)", "", "Loja")
       + "</div>")
L.append(LAM(688, "", Q(700, 688, "prof", "".join(PI(*x) for x in pos)) + Q(700, 688, "men", tel)))

# 12 atributos
itens = ["Em sintonia", "Confiável", "Acessível", "Humano", "Claro", "Presente", "Seguro", "Intuitivo", "Próximo", "Firme", "Simples"]
lst = "".join("<div style='height:79px;color:%s'>%s</div>" % ("#FCFCFC" if i == 5 else "rgba(210,252,227,.36)", n) for i, n in enumerate(itens))
L.append(LAM(800, "prof", LG(56, "", "position:absolute;left:372px;top:372px;color:#FCFCFC") + "<div class='a d' style='left:678px;top:-24px;font-size:55px;line-height:79px'>%s</div>" % lst))

# 13 cores
def COR(x, y, w, h, bg, nome, cods, tx, cx=None):
    return ("<div class='a' style='left:%spx;top:%spx;width:%spx;height:%spx;background:%s;color:%s'><b class='a d' style='left:80px;top:76px;font-size:18px'>%s</b>"
            "<span class='a' style='left:%spx;top:74px;font:400 10.500px/1.25 Poppins;white-space:pre'>%s</span></div>").replace("10.500", "10.5") % (x, y, w, h, bg, tx, nome, cx or (w - 170), cods)
L.append(LAM(800, "bra",
    COR(0, 0, 933, 400, "#40FFBC", "Menta", "HEX: 40FFBC\nRGB: 64, 255, 188\nCMYK: 75, 0, 26, 0", "#003734", 760)
    + COR(933, 0, 467, 400, "#003734", "Verde-profundo", "HEX: 003734\nRGB: 0, 55, 52\nCMYK: 100, 0, 5, 78", "#40FFBC", 305)
    + COR(0, 400, 467, 400, "#D2FCE3", "Névoa", "HEX: D2FCE3\nRGB: 210, 252, 227\nCMYK: 17, 0, 10, 1", "#003734", 300)
    + COR(467, 400, 466, 400, "#001410", "Abismo", "HEX: 001410\nRGB: 0, 20, 16\nCMYK: 100, 0, 20, 92", "#40FFBC", 300)
    + COR(933, 400, 467, 196, "#FCFCFC", "Branco", "HEX: FCFCFC\nRGB: 252, 252, 252\nCMYK: 0, 0, 0, 1", "#003734", 305)
    + COR(933, 596, 467, 204, "#23C48E", "Progresso", "HEX: 23C48E\nRGB: 35, 196, 142\nCMYK: 82, 0, 28, 23", "#003734", 305), "cores"))

# 14 tipografia
L.append(LAM(800, "men", "<span class='a t' style='left:80px;top:80px'>Archivo Expandida</span><span class='a t' style='left:466px;top:80px'>Poppins</span><span class='a t' style='right:80px;top:80px'>Tipografia</span>"
    "<span class='a t' style='left:80px;top:176px;line-height:1.25'>Regular<br>Medium<br>Semibold</span><span class='a t' style='left:466px;top:176px;line-height:1.25'>Light<br>Regular</span>"
    "<div class='a d' style='left:70px;top:372px;font-size:384px;line-height:1;letter-spacing:-.035em;white-space:nowrap'>AaO1</div>", "tipografia"))

# 15 anúncio
L.append(LAM(800, "nev", "<span class='a t' style='left:80px;top:60px'>Anúncio</span><span class='a t' style='right:80px;top:60px'>Mídia externa e digital</span>"
    "<div class='a' style='left:100px;top:136px;width:1200px;height:504px;box-shadow:0 30px 60px rgba(0,55,52,.22)'><div style='position:absolute;left:0;top:0;transform-origin:0 0;transform:scale(1.2)'><div style='position:relative;width:1000px;height:420px'>" + ARTE_OUTDOOR() + "</div></div></div>"
    "<p class='a c' style='left:100px;top:684px;width:560px'>Uma foto dentro da forma de canto arredondado, a luz em diagonal e uma frase curta. O mesmo modelo serve para painel, banner e capa.</p>"))

# 16 notebook
site = ("<div class='prof' style='position:absolute;inset:10px;border-radius:8px;overflow:hidden'>" + ARC(520, -60, 300)
        + LG(22, "", "position:absolute;left:26px;top:24px;color:#FCFCFC")
        + "<span class='a' style='left:230px;top:30px;font-size:8.500px;color:#D2FCE3;word-spacing:14px'>Cartão Benefício Lojas Ajuda</span>".replace("8.500", "8.5")
        + P("Abrir conta", "m x", 452, 22, "font-size:8px")
        + "<span class='a' style='left:26px;top:96px;font-size:8px;color:#D2FCE3'>Seu banco, com calma</span>"
        "<div class='a d' style='left:26px;top:112px;font-size:29px;color:#FCFCFC;line-height:1.04'>Seu banco,<br>mais perto<br><em>e mais claro.</em></div>"
        "<p class='a' style='left:26px;top:236px;width:170px;font-size:7px;line-height:1.3;color:#D2FCE3'>Um lugar só para entender seu dinheiro, resolver o cartão e falar com gente de verdade.</p>"
        + P("Peça seu cartão", "m x", 26, 290, "font-size:8px")
        + FOTO("f-senhora-celular.jpg", 336, 66, 176, 244, "0 88px 0 0", "56% 30%")
        + "<div class='a bra' style='left:258px;top:176px;width:112px;height:140px;border-radius:14px;box-shadow:0 8px 20px rgba(0,0,0,.3);padding:12px;color:#003734;font-size:6.500px'>".replace("6.500", "6.5")
        + LG(10, "esc", "") + "<div style='margin-top:10px'>Seu cartão</div><b style='font:600 15px Poppins'>Chegou</b><div class='men' style='margin-top:10px;border-radius:7px;padding:7px;text-align:center;font-weight:600'>Desbloquear</div><div style='margin-top:8px'>◉ Telefone 0800 000 0001</div></div>"
        + P("Humano", "b x", 480, 96, "font-size:7px;padding:3px 8px") + "</div>")
teclas = "".join("<i style='background:#17191a;border-radius:3px'></i>" for _ in range(70))
note = ("<div class='a' style='left:0;top:0;width:1400px;height:1000px;perspective:2400px;perspective-origin:50%% 30%%'>"
        "<div class='a' style='left:420px;top:470px;width:560px;height:372px;transform-style:preserve-3d;transform:rotateX(63deg) rotateZ(-33deg)'>"
        "<div class='a' style='inset:0;border-radius:20px;background:linear-gradient(120deg,#e6e8e8,#b4b8b8);box-shadow:0 0 0 1px #9da1a1,14px 20px 0 -2px #8f9494,30px 50px 60px rgba(0,0,0,.55)'>"
        "<div style='position:absolute;left:34px;top:22px;right:34px;height:196px;border-radius:8px;background:#0c0e0f;padding:6px;display:grid;grid-template-columns:repeat(14,1fr);grid-auto-rows:1fr;gap:4px'>%s</div>"
        "<div style='position:absolute;left:182px;top:236px;width:196px;height:116px;border-radius:8px;background:linear-gradient(#cfd2d2,#bcc0c0);box-shadow:inset 0 0 0 1px #a5a9a9'></div></div>"
        "<div class='a' style='left:0;top:-372px;width:560px;height:372px;transform-origin:50%% 100%%;transform:rotateX(-76deg);background:#0b0d0d;border-radius:16px;box-shadow:0 0 0 2px #7c8080'>%s</div>"
        "</div></div>") % (teclas, site)
L.append(LAM(1000, "men", "<div class='a' style='inset:0;background:linear-gradient(170deg,#052a26,#00100d);clip-path:polygon(0 33%,9% 32%,98% 72%,98% 100%,0 100%)'></div>"
    "<div class='a' style='inset:0;background:repeating-linear-gradient(60deg,rgba(64,255,188,.05) 0 2px,transparent 2px 6px);clip-path:polygon(0 33%,9% 32%,98% 72%,98% 100%,0 100%)'></div>" + note))

# 17 loja de apps + símbolo ampliado
z = "<svg class='a' style='left:0;top:0' width='700' height='800' viewBox='0 0 700 800'><g transform='translate(-560,-250) scale(13)'><polygon points='50,0 96,0 59,90 2,90' fill='#23C48E' fill-opacity='.55'/><polygon points='54,58 104,58 30,150 46,90' fill='#23C48E' fill-opacity='.55'/><g stroke='#003734' stroke-width='.09' fill='none'><path d='M50,0 L2,90 M96,0 L59,90 M104,58 L30,150 M46,90 L30,150 M0,58 H120 M0,90 H120 M54,58 L46,90'/><path d='M78.100,43.200 Q72,58 88,58 M41.900,105.500 Q46,90 30,90'/></g><g fill='#003734'>".replace(".100", ".1").replace(".200", ".2").replace(".900", ".9").replace(".500", ".5")
for a, b, r in [(59, 90, 1.5), (54, 58, 1.5), (72, 58, 1.5), (46, 90, 1.5), (66, 74, 1.1), (78.1, 43.2, 1.0), (88, 58, 1.0), (62, 58, 1.0), (52, 68, 1.0), (58, 74, .9), (70, 90, 1.0)]:
    z += "<circle cx='%s' cy='%s' r='%s'/>" % (a, b, r)
z += "</g></g></svg>"
L.append(LAM(800, "", Q(700, 800, "prof", LOJA(160, 259, 1.55)) + Q(700, 800, "men", z)))

# 18 painel na parede
arte2 = ("<div class='a prof' style='inset:0;overflow:hidden'>" + LG(40, "", "position:absolute;left:56px;top:48px;color:#FCFCFC")
         + "<div class='a d' style='left:56px;top:158px;font-size:43px;color:#FCFCFC;line-height:1.05'>Tudo <em>claro.</em><br>Tudo perto.</div>"
         "<p class='a' style='left:56px;top:300px;width:330px;font-size:14px;line-height:1.3;color:#FCFCFC;font-weight:400'>Seu dinheiro, seu cartão e seu atendimento em uma experiência só.</p>"
         + P("Peça seu cartão", "m x", 56, 420, "font-size:11px;padding:7px 16px")
         + "<i class='a' style='left:582px;top:48px;width:422px;height:412px;border-radius:0 212px 0 0;background:url(img/casal.jpg) 45% 20%/cover'></i>"
         "<i class='a' style='inset:0;background:linear-gradient(118deg,transparent 52%,rgba(0,0,0,.32) 52.200%,rgba(0,0,0,.18) 100%)'></i></div>".replace("52.200", "52.2"))
L.append(LAM(800, "", "<div class='a' style='inset:0;background:repeating-linear-gradient(90deg,#f1f2f2 0 10px,#c7c9c9 10px 14px,#8d9090 14px 19px,#3d4040 19px 22px,#b9bbbb 22px 26px)'></div>"
    "<div class='a' style='inset:0;background:linear-gradient(120deg,rgba(0,0,0,.05) 30%,rgba(0,0,0,.5) 100%)'></div>"
    "<div class='a' style='left:155px;top:128px;width:1085px;height:533px;background:#8f9292;box-shadow:0 30px 30px rgba(0,0,0,.5),inset 0 0 0 3px #b9bcbc'><div class='a' style='inset:12px'>" + arte2 + "</div></div>"))

# 19 telefone com o app
L.append(LAM(1000, "men", "<div class='a' style='inset:0;background:linear-gradient(165deg,#04221f,#000c0a);clip-path:polygon(23% 87%,100% 65%,100% 100%,36% 100%,23.500% 93%)'></div>".replace("23.500", "23.5")
    + "<div class='a' style='left:0;top:0;width:1400px;height:1000px;perspective:2200px'><div class='fone' style='left:540px;top:150px;transform:rotateY(24deg) rotateX(4deg) rotateZ(-7deg) scale(1.16);box-shadow:inset 0 0 0 2px #3c4443,inset 0 0 0 5px #0c1110,-9px 2px 0 #c9cccc,-10px 3px 0 #8a8e8e,-30px 40px 50px rgba(0,30,20,.35)'><div class='tela'><i class='ilha'></i>"
    + TELA_APP() + "</div></div></div>"))

# 20 loja
loja = ("<div class='a' style='inset:0;background:linear-gradient(#0d0e0e 0,#1a1c1c 22%,#2a2c2c 60%,#3a3d3d 66%,#232525 100%)'></div>"
        "<div class='a' style='left:0;top:0;width:100%;height:150px;background:repeating-linear-gradient(100deg,#0a0b0b 0 60px,#161818 60px 64px)'></div>"
        "<div class='a' style='left:1010px;top:150px;width:390px;height:520px;background:linear-gradient(90deg,#e9eaea,#f6f6f6);clip-path:polygon(0 0,100% 6%,100% 100%,0 86%)'></div>"
        "<div class='a' style='left:150px;top:0;width:1250px;height:230px;background:radial-gradient(ellipse at 60% 100%,rgba(64,255,188,.55),transparent 65%);filter:blur(12px)'></div>"
        "<div class='a men' style='left:270px;top:222px;width:720px;height:386px;overflow:hidden;box-shadow:0 0 90px rgba(64,255,188,.55)'>"
        + ARC(560, -420, 520) + ARC(-60, 560, 420)
        + "<b class='a' style='left:84px;top:44px;font:600 38px Poppins;letter-spacing:-.025em'>Ágil</b><span class='a d' style='left:410px;top:54px;font-size:14px;line-height:1.05'>Banco que<br>explica com calma</span>"
        "<p class='a' style='left:84px;top:300px;width:170px;font-size:9px;line-height:1.25;font-weight:400'>Para que o dia a dia com o banco fique mais claro, mais próximo e fácil de resolver.</p></div>"
        "<div class='a' style='left:990px;top:190px;width:140px;height:420px;background:linear-gradient(90deg,rgba(64,255,188,.95),rgba(190,255,232,.9) 60%,#f1f2f2);box-shadow:0 0 60px rgba(64,255,188,.5)'>"
        "<svg viewBox='0 0 106 150' style='position:absolute;left:14px;top:22px;width:20px;fill:#003734'><use href='#raio'/></svg><span class='a' style='right:12px;top:26px;font-size:8px;font-weight:400'>©2026</span>"
        "<span class='a' style='left:14px;top:100px;font-size:8px;line-height:1.2;font-weight:400'>bancoagil.exemplo<br>@bancoagil</span><span class='a' style='left:14px;top:190px;font-size:8px;line-height:1.2;font-weight:400'>Telefone do cartão<br>0800 000 0001</span></div>"
        "<div class='a prof' style='left:834px;top:444px;width:160px;height:96px;display:grid;place-items:center;box-shadow:0 10px 20px rgba(0,0,0,.4)'>" + LG(22, "", "color:#FCFCFC") + "</div>"
        "<i class='a' style='left:906px;top:540px;width:6px;height:74px;background:#111'></i><i class='a' style='left:870px;top:612px;width:80px;height:5px;background:#111;border-radius:3px'></i>"
        "<div class='a' style='left:0;top:606px;width:100%;height:194px;background:linear-gradient(#2d3030,#191b1b)'></div>"
        "<div class='a' style='left:180px;top:604px;width:900px;height:150px;background:radial-gradient(ellipse at 50% 0,rgba(64,255,188,.6),transparent 68%);filter:blur(6px)'></div>"
        "<div class='a' style='left:150px;top:692px;width:1070px;height:10px;background:#0c0d0d'></div>")
L.append(LAM(800, "abi", loja))

# 21 placa escura + cartões de visita
placa = ("<div class='a' style='inset:0;background:linear-gradient(160deg,#151616,#050606)'></div>"
         "<div class='a' style='inset:0;background:repeating-linear-gradient(150deg,transparent 0 120px,rgba(255,255,255,.035) 120px 190px)'></div>"
         "<div class='a' style='left:150px;top:420px;width:700px;height:460px;background:radial-gradient(ellipse at 60% 60%,rgba(35,196,142,.55),transparent 62%);filter:blur(20px)'></div>"
         "<div class='a' style='left:96px;top:330px;width:604px;height:132px;background:linear-gradient(#232525,#1a1c1c);box-shadow:0 20px 30px rgba(0,0,0,.6),inset 0 1px 0 #3a3d3d'>"
         "<b class='a' style='left:48px;top:20px;font:600 78px Poppins;letter-spacing:-.03em;color:#7b7f7e;text-shadow:0 2px 0 #0a0a0a,0 -1px 0 #9da1a0'>Ágil</b>"
         "<span class='a d' style='left:266px;top:74px;font-size:19px;color:#5d6160'>Seu banco, com calma</span></div>"
         "<div class='a' style='left:0;top:560px;width:700px;height:3px;background:#000;transform:rotate(14deg);transform-origin:0 0'></div>")
iso = "rotate(-30deg) skewX(30deg) scaleY(.864)"
frente = ("<div class='a' data-pilha='74' style='left:230px;top:320px;width:330px;height:196px;background:#04302c;transform:%s;color:#FCFCFC'>" % iso
          + "<b class='a' style='left:34px;top:52px;font:600 70px Poppins;letter-spacing:-.03em'>Ágil</b></div>")
verso = ("<div class='a' data-pilha='108' style='left:162px;top:150px;width:330px;height:196px;background:#04302c;transform:%s;color:#D2FCE3'>" % iso
         + "<svg viewBox='0 0 106 150' style='position:absolute;right:22px;top:18px;width:15px;fill:#40FFBC'><use href='#raio'/></svg>"
         "<b class='a d' style='left:22px;top:22px;font-size:13px'>Ana Prado</b><span class='a' style='left:22px;top:40px;font-size:8px'>Gerente de atendimento</span>"
         "<span class='a' style='left:22px;top:104px;font-size:8px;line-height:1.3'>ana@bancoagil.exemplo<br>0800 000 0001</span>"
         "<span class='a' style='left:22px;top:152px;font-size:8px;line-height:1.3'>bancoagil.exemplo</span><b class='a' style='right:22px;bottom:18px;font:600 15px Poppins'>Ágil</b></div>")
L.append(LAM(800, "", Q(700, 800, "abi", placa) + Q(700, 800, "men", "<div class='a' style='left:0;top:60px;width:700px;height:700px'>" + verso + frente + "</div>")))

# 22 posts
pe = "<div class='pe'><svg viewBox='0 0 24 24'><use href='#coracao'/></svg><svg viewBox='0 0 24 24'><use href='#balao'/></svg><svg viewBox='0 0 24 24'><use href='#aviao'/></svg><svg viewBox='0 0 24 24'><use href='#marca'/></svg></div>"
topo = "<div class='top'><i>%s</i>Ágil</div>" % RAIO
def POST(x, arte):
    return "<div class='post' style='left:%spx;top:140px;transform-origin:0 0;transform:scale(1.55)'>%s<div class='arte'>%s</div>%s</div>" % (x, topo, arte, pe)
a1 = "<div class='men' style='position:absolute;inset:0'></div>" + FOTO("f-avo-neta.jpg", 40, 46, 300, 316, "150px 150px 0 0", "62% 40%") + P("Humano", "b x", 196, 40) + P("Sem pressa", "e x", 150, 250)
a2 = ("<div class='prof' style='position:absolute;inset:0'></div>" + ARC(330, -60, 250) + ARC(40, 520, 300)
      + LG(19, "", "position:absolute;left:26px;top:24px;color:#FCFCFC")
      + "<div class='a d' style='left:26px;top:104px;font-size:34px;color:#FCFCFC;line-height:1.04'>Um banco<br><em>mais claro</em><br>para você</div>" + P("bancoagil.exemplo", "m x", 26, 300))
a3 = ("<div class='prof' style='position:absolute;inset:0'></div>" + FOTO("f-telefone.jpg", 0, 0, 300, 240, "0 0 120px 0", "40% 35%") + P("Presente", "e x", 22, 44)
      + "<div class='a prof' style='left:0;right:0;top:240px;bottom:0'><div class='a d' style='left:18px;top:22px;font-size:25px;color:#FCFCFC;line-height:1.06;white-space:nowrap'>Seu cartão<br><em>chegou. Falta</em><br>só um passo.</div></div>")
L.append(LAM(1000, "nev", POST(-190, a1) + POST(468, a2) + POST(1125, a3)))

# 23 quem atende
def NOME(x, y, w, n, cargo):
    return ("<div class='a nev' style='left:%spx;top:%spx;width:%spx;height:132px;border-radius:66px;padding:36px 0 0 60px;color:#003734'><b class='d' style='font-size:27px;display:block'>%s</b>"
            "<span style='font-size:16px;font-weight:400'>%s</span></div>") % (x, y, w, n, cargo)
eq = (CIRC(81, 81, 132, "#40FFBC", "escudo", "#003734") + AV("equipe-a.jpg", 249, 81, 132) + NOME(415, 81, 375, "Ana Prado", "Gerente de atendimento")
      + CIRC(81, 249, 132, "#0b5a52", "banco", "#D2FCE3") + "<i class='a men' style='left:249px;top:249px;width:199px;height:132px;border-radius:66px;display:grid;place-items:center'>" + ICO("sobe", "#003734", 62) + "</i>"
      + CIRC(490, 249, 132, "#0b5a52", "cartao", "#D2FCE3") + CIRC(658, 249, 132, "#D2FCE3", "ciclo", "#23C48E")
      + AV("equipe-b.jpg", 81, 417, 132) + NOME(249, 417, 375, "Rafael Lima", "Atendente de loja") + CIRC(658, 417, 132, "#40FFBC", "etiqueta", "#003734")
      + CIRC(81, 587, 132, "#40FFBC", "moeda", "#003734") + AV("equipe-d.jpg", 249, 587, 132) + NOME(415, 587, 375, "Téo Martins", "Central de ajuda"))
L.append(LAM(800, "prof", eq + "<span class='a t' style='left:896px;top:84px'>2026</span>"
    "<h2 class='a d' style='left:896px;top:176px;font-size:53px;line-height:1.04'>Quem atende<br>você no<br><em>Ágil</em></h2>"
    "<p class='a c' style='left:896px;top:466px;width:330px'>Gente, tecnologia e paciência juntas, para que cuidar do dinheiro fique mais claro e mais perto.</p>"
    "<span class='a t' style='left:896px;top:712px'>bancoagil.exemplo</span>"))

# 24 crachá + placa na fachada
cracha = ("<i class='a' style='left:290px;top:0;width:118px;height:196px;background:linear-gradient(90deg,#02110e,#082620 50%,#02110e)'></i>"
          "<div class='a' style='left:192px;top:174px;width:310px;height:530px;border-radius:24px;background:linear-gradient(120deg,#2a2e2d,#0b0d0d 40%,#1c1f1e);box-shadow:20px 30px 40px rgba(0,60,40,.35),inset 0 0 0 2px #4a4f4e'>"
          "<i class='a men' style='left:92px;top:20px;width:126px;height:13px;border-radius:9px'></i><i class='a' style='left:26px;top:14px;width:16px;height:16px;border-radius:50%;background:#3d4241'></i><i class='a' style='right:26px;top:14px;width:16px;height:16px;border-radius:50%;background:#3d4241'></i>"
          "<div class='a prof' style='left:30px;top:52px;right:30px;bottom:30px;border-radius:6px'>" + LG(27, "", "position:absolute;left:22px;top:26px;color:#FCFCFC")
          + "<b class='a d' style='left:22px;top:100px;font-size:18px;color:#FCFCFC'>Ana Prado</b><span class='a' style='left:22px;top:124px;font-size:10px;color:#40FFBC'>Gerente de atendimento</span>"
          "<i class='a' style='left:22px;top:160px;right:22px;bottom:22px;border-radius:14px;background:#cfd3d2 url(img/equipe-a.jpg) 12% center/cover'></i></div></div>")
fach = ("<div class='a' style='inset:0;background:linear-gradient(90deg,#3a3e42,#2a2d31 55%)'></div>"
        "<div class='a' style='left:0;top:330px;width:440px;height:2px;background:#16181a;transform:rotate(-9deg);transform-origin:0 0'></div><div class='a' style='left:190px;top:0;width:2px;height:800px;background:#1b1d20'></div>"
        "<div class='a' style='left:426px;top:0;width:274px;height:800px;background:linear-gradient(90deg,#b9b5ae,#d8d5cf)'></div>"
        "<div class='a' style='left:426px;top:300px;width:274px;height:340px;background:linear-gradient(160deg,#5d6a70,#9fb1b6 60%,#e9eeee);clip-path:polygon(0 0,100% 14%,100% 100%,0 100%);box-shadow:inset 0 0 0 6px #1d2023'></div>"
        "<div class='a' style='left:0;top:520px;width:430px;height:280px;background:linear-gradient(170deg,transparent 40%,rgba(0,0,0,.35))'></div>"
        "<div class='a' style='left:262px;top:64px;width:22px;height:628px;background:#17a878;transform:skewY(26deg);transform-origin:100% 0'></div>"
        "<div class='a' style='left:284px;top:64px;width:142px;height:628px;background:linear-gradient(100deg,#49ffc0,#35e2a6);transform:skewY(9deg);transform-origin:0 0;box-shadow:24px 30px 40px rgba(0,0,0,.4)'>"
        "<svg viewBox='0 0 106 150' style='position:absolute;left:42px;top:36px;width:60px;fill:#003734'><use href='#raio'/></svg>"
        "<span class='a d' style='left:92px;top:330px;font-size:17px;color:#003734;transform:rotate(90deg);transform-origin:0 0;white-space:nowrap'>Seu banco, com calma</span></div>")
L.append(LAM(800, "", Q(700, 800, "men", cracha) + Q(700, 800, "abi", fach)))

# 25 (do estudo) dois cartões
def CART2(x, y, escuro, tipo, tel):
    bg, tx, sim = ("linear-gradient(155deg,#0b5a52,#003734 60%)", "#FCFCFC", "#40FFBC") if escuro else ("linear-gradient(155deg,#63ffca,#40FFBC 45%,#33e6a8)", "#003734", "#003734")
    return ("<div class='a' style='left:%spx;top:%spx;width:470px;height:296px;border-radius:24px;background:%s;color:%s;box-shadow:0 30px 50px rgba(0,30,20,.35);overflow:hidden'>"
            "<svg viewBox='0 0 106 150' style='position:absolute;right:-30px;top:-20px;width:250px;fill:%s;opacity:.09'><use href='#raio'/></svg>"
            "<span class='lg' style='position:absolute;left:34px;top:32px;font-size:30px'><svg viewBox='0 0 106 150' style='fill:%s'><use href='#raio'/></svg>Ágil</span>"
            "<i class='a' style='left:34px;top:104px;width:54px;height:42px;border-radius:8px;background:linear-gradient(135deg,#f3e3b0,#c9ab62)'></i>"
            "<span class='a' style='left:34px;top:188px;font:500 23px Poppins;letter-spacing:.14em'>•••• •••• •••• 4821</span>"
            "<span class='a' style='left:34px;top:240px;font-size:13px;font-weight:400'>%s · telefone %s</span></div>") % (x, y, bg, tx, sim, sim, tipo, tel)
L.append(LAM(800, "", Q(700, 800, "nev", "<span class='a t' style='left:80px;top:80px'>Cartão do empréstimo</span>" + CART2(115, 250, True, "Crédito do empréstimo", "0800 000 0001")
    + "<p class='a c' style='left:115px;top:600px;width:470px'>Verde-profundo. Desbloqueia no aplicativo, com o cartão e o CPF.</p>")
    + Q(700, 800, "prof", "<span class='a t' style='left:80px;top:80px'>Cartão do benefício</span>" + CART2(115, 250, False, "Benefício do INSS", "0800 000 0002")
    + "<p class='a c' style='left:115px;top:600px;width:470px'>Menta. Desbloqueia na loja, com hora marcada e documento com foto.</p>"), "cartoes"))

# 26 créditos e limites
L.append(LAM(560, "abi", TAGS("Créditos e limites", "Banco fictício · estudo de caso")
    + "<div class='a c' style='left:80px;top:170px;width:560px;color:#D2FCE3'><div class='rot'>O que este livro é</div>O Ágil é um banco fictício, criado para o estudo de caso de ativação de cartão. Nomes, telefones, endereços e números são inventados. Antes de qualquer uso real, o nome exigiria pesquisa de marca registrada.</div>"
    "<div class='a c' style='left:760px;top:170px;width:560px;color:#D2FCE3'><div class='rot'>De onde veio</div>Paleta, ordem das lâminas e tipos de peça seguem a referência <a href='https://www.behance.net/gallery/253620959/Kollab-Brand-Identity-Branding' style='color:#40FFBC'>Kollab, no Behance</a>. Símbolo, logotipo, textos e peças são próprios. Fotos do Unsplash, com licença livre; os créditos estão em <a href='creditos-imagens.md' style='color:#40FFBC'>creditos-imagens.md</a>. Fontes Archivo e Poppins, licença OFL.</div>"))
# FIM_LAMINAS
RODAPE = """</div>
<script>
function aj(){var l=document.getElementById('livro'),w=Math.min(document.documentElement.clientWidth,1680),s=w/1400;
l.style.transform='scale('+s+')';l.style.marginLeft=((document.documentElement.clientWidth-w)/2)+'px';document.body.style.height=(l.offsetHeight*s)+'px'}
addEventListener('resize',aj);addEventListener('load',aj);aj();
document.querySelectorAll('[data-pilha]').forEach(function(e){var n=+e.dataset.pilha,p=e.parentNode;for(var i=n;i>=1;i--){var c=document.createElement('div');c.style.cssText='position:absolute;left:'+e.style.left+';top:'+(parseFloat(e.style.top)+i*1.25)+'px;width:'+e.style.width+';height:'+e.style.height+';transform:'+e.style.transform+';background:'+(i%5?'#022420':'#0c423c')+(i==n?';box-shadow:-30px 40px 50px rgba(0,60,40,.45)':'');p.insertBefore(c,e)}});
</script></body></html>"""
(RAIZ / "docs" / "3-marca" / "index.html").write_text(CAB + "".join(L) + RODAPE, encoding="utf-8")
print("laminas:", len(L))
