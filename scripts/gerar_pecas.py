"""Gera docs/6-pecas/index.html: carta, envelope, mensagens e roteiro do vídeo do Ágil (banco fictício)."""
from pathlib import Path
RAIZ = Path(__file__).resolve().parent.parent
RAIO = "<svg viewBox='0 0 106 150'><use href='#raio'/></svg>"
T = {"emp": dict(nome="Valdir", tel="0800 000 0001", fim="4821", rot="Cartão do empréstimo", cls="emp",
                 passos=[("Abra o app Ágil", "O cartão aparece na primeira tela."), ("Toque em Desbloquear", "Confirme os 4 últimos números do cartão."), ("Crie sua senha", "São 4 números. Pronto, já pode usar.")],
                 planob="O app não abriu? Ligue para o telefone acima, com o cartão e o CPF em mãos, ou vá a uma loja com documento com foto.",
                 dentro=("Abra o app e toque em Desbloquear", "Ou ligue 0800 000 0001")),
     "ben": dict(nome="Cida", tel="0800 000 0002", fim="7305", rot="Cartão do benefício", cls="ben",
                 passos=[("Marque a hora na loja", "Ligue para o telefone abaixo ou use o app Ágil."), ("Vá à loja no dia marcado", "Leve este cartão e um documento com foto."), ("Crie sua senha na loja", "São 4 números. Pronto, já pode usar.")],
                 planob="Não pode ir à loja? Ligue para o telefone acima. Um familiar pode ajudar com uma procuração.",
                 dentro=("Marque a hora em uma loja", "Ligue 0800 000 0002"))}

def mini(k, w=118):
    d = T[k]
    return ("<div class='ag-cartao %s' style='width:%dpx;padding:10px;border-radius:10px;flex:none'><svg class='marca' viewBox='0 0 106 150'><use href='#raio'/></svg>"
            "<span class='ag-logo' style='font-size:%dpx'>%sÁgil</span><span class='num' style='left:10px;bottom:9px;font-size:%dpx'>•••• %s</span></div>") % ("beneficio" if k == "ben" else "", w, w // 9, RAIO, w // 11, d["fim"])

def carta_frente(k):
    d = T[k]
    ps = "".join("<li><b>%d</b><div><strong>%s</strong><span>%s</span></div></li>" % (i + 1, a, b) for i, (a, b) in enumerate(d["passos"]))
    return ("<div class='papel %s'><div class='faixa'><span class='ag-logo'>%sÁgil</span><span>%s</span></div><div class='miolo'>"
            "<div class='topo-carta'><h3 class='saud'>%s, seu cartão chegou.</h3>" + mini(k) + "</div><p class='lead'>Para usar, são 3 passos:</p><ol class='passos'>%s</ol>"
            "<div class='ag-telefone'><small>Telefone do seu cartão</small><b>%s</b></div><p class='pb'>%s</p>"
            "<p class='np'><strong>Não pediu este cartão?</strong> Ligue e diga “não pedi”. Nenhuma cobrança será feita.</p></div>"
            "<div class='pe'>Carta do cartão final %s · frente</div></div>") % (d["cls"], RAIO, d["rot"], d["nome"], ps, d["tel"], d["planob"], d["fim"])

def qr():
    import random
    r = random.Random(7); c = ""
    for y in range(21):
        for x in range(21):
            canto = (x < 7 and y < 7) or (x > 13 and y < 7) or (x < 7 and y > 13)
            if canto:
                xx, yy = x % 14 if x < 7 else x - 14, y if y < 7 else y - 14
                on = xx in (0, 6) or yy in (0, 6) or (2 <= xx <= 4 and 2 <= yy <= 4)
            else: on = r.random() < .48
            if on: c += "<rect x='%d' y='%d' width='1' height='1'/>" % (x, y)
    return "<svg viewBox='-1 -1 23 23' class='qr'>%s</svg>" % c

def carta_verso(k):
    d = T[k]
    q = ("<div class='bloco qrb'>%s<div><strong>Abrir o app</strong><span>Aponte a câmera do celular para este código.</span><em>Código ilustrativo</em></div></div>" % qr()) if k == "emp" else \
        "<div class='bloco'><strong>O que levar à loja</strong><ul><li>Este cartão</li><li>Documento com foto</li></ul></div>"
    return ("<div class='papel %s verso'><div class='faixa fina'><span class='ag-logo'>" + RAIO + "Ágil</span><span>Guarde esta carta</span></div><div class='miolo'><h3 class='saud' style='font-size:26px'>Sua senha</h3>"
            "<ul class='regras'><li>São 4 números, escolhidos por você.</li><li>Não use sua data de nascimento.</li><li>Não anote a senha no cartão nem guarde os dois juntos.</li></ul>"
            "<div class='seg'><strong>O Ágil nunca pede sua senha.</strong> Nem por telefone, nem por mensagem, nem na porta de casa. Se alguém pedir, desligue e ligue para o telefone do seu cartão.</div>"
            "%s<div class='ag-telefone'><small>Telefone do seu cartão</small><b>%s</b></div>"
            "<p class='np'>Atendimento todos os dias, das 8h às 20h. A ligação é gratuita.</p></div><div class='pe'>Carta do cartão final %s · verso</div></div>") % (d["cls"], q, d["tel"], d["fim"])

def envelope(k):
    d = T[k]
    fora = ("<div class='env %s'><div class='tira'></div><span class='ag-logo'>%sÁgil</span>"
            "<div class='selo-post'>Porte<br>pago</div><div class='dest'><b>%s</b><br>Rua das Flores, 120 · Centro<br>00000-000 · Cidade Exemplo</div><span class='rem'>Remetente: Caixa Postal 000 · Cidade Exemplo</span></div>") % (d["cls"], RAIO, "Cida Souza" if k == "ben" else "Valdir Lima")
    um = "<span>%s</span><i>%s</i><span>%s</span><i>%s</i>" % (d["dentro"][0], RAIO, d["dentro"][1], RAIO)
    # um padrão só, contínuo, para a aba e o forro: linhas a cada 40 px, a dobra (y=170) cai no meio de duas linhas
    linhas = "".join("<div class='ln' style='top:%dpx;transform:translateX(calc(-50%% + %dpx))'>%s</div>" % (20 + i * 40, (i % 2) * 150 - 75, um * 4) for i in range(8))
    dentro = ("<div class='env dentro %s'><div class='losango'>%s<i class='sombra-forro'></i></div>"
              "<div class='bolso'></div><span class='rot-int'>Envelope aberto: a aba e o forro repetem a instrução</span></div>") % (d["cls"], linhas)
    return fora + dentro

def bolha(canal, txt, botoes=(), nota=""):
    b = "".join("<span>%s</span>" % x for x in botoes)
    return "<div class='msg %s'><div class='canal'>%s</div><div class='bolha'>%s%s</div>%s</div>" % (canal.lower().split()[0], canal, txt, ("<div class='bts'>%s</div>" % b) if b else "", nota)
def sms(txt):
    return bolha("SMS", txt, nota="<div class='cont'>%d de 160 caracteres</div>" % len(txt))
def push(tit, txt):
    return "<div class='msg push'><div class='canal'>Push do app</div><div class='ag-notificacao'><div class='linha'><i>%s</i>Ágil · agora</div><b>%s</b>%s</div></div>" % (RAIO, tit, txt)
VID = "<div class='video'><i></i><span>Como desbloquear · 1 min</span></div>"
MSG = {"ben": [
    ("Envio", [bolha("WhatsApp", "Cida, seu cartão do benefício foi enviado e chega em até 10 dias. Para desbloquear, é preciso ir a uma loja do Ágil com documento com foto. Quando ele chegar, a gente ajuda você a marcar a hora.", ("Acompanhar entrega", "Não pedi")),
               sms("Agil: Cida, seu cartao do beneficio foi enviado. Para desbloquear, va a uma loja com documento com foto. Duvidas: 0800 000 0002")]),
    ("Entrega", [bolha("WhatsApp", VID + "Cida, seu cartão chegou. Veja no vídeo como desbloquear. Depois é só marcar a hora na loja.", ("Marcar hora", "Ligar 0800 000 0002", "Não pedi")),
                 sms("Agil: Cida, seu cartao chegou. Ligue 0800 000 0002 para marcar a hora na loja. Leve documento com foto.")]),
    ("Dia 7", [bolha("WhatsApp", "Cida, seu cartão ainda está bloqueado. Quer marcar a hora na loja agora? Leva 2 minutos.", ("Marcar hora", "Não consigo ir", "Não pedi")),
               sms("Agil: Cida, seu cartao ainda esta bloqueado. Marque a hora na loja pelo 0800 000 0002. Leva 2 minutos.")]),
    ("Hora marcada", [bolha("WhatsApp", "Pronto, Cida. Sua hora está marcada: <b>Loja Centro</b>, terça, às 10h. Leve o cartão e um documento com foto.", ("Ver no mapa", "Mudar o horário")),
                      sms("Agil: Cida, hora marcada. Loja Centro, terca, as 10h. Leve o cartao e documento com foto. Mudar: 0800 000 0002")]),
    ("Não pedi", [bolha("WhatsApp", "Cancelamos o cartão final 7305, como você pediu. Nenhuma cobrança será feita."),
                  sms("Agil: Cida, cancelamos o cartao final 7305 como voce pediu. Nenhuma cobranca sera feita.")])],
  "emp": [
    ("Envio", [push("Seu cartão foi enviado", "Chega em até 10 dias. Não pediu? Toque aqui."),
               bolha("WhatsApp", "Valdir, seu cartão de crédito foi enviado e chega em até 10 dias. Quando chegar, você desbloqueia no app, na primeira tela.", ("Acompanhar entrega", "Não pedi")),
               sms("Agil: Valdir, seu cartao foi enviado. Ao chegar, desbloqueie no app. Nao pediu este cartao? Ligue 0800 000 0001")]),
    ("Entrega", [push("Seu cartão chegou", "Olá, Valdir. Falta só um passo para usar."),
                 bolha("WhatsApp", VID + "Valdir, seu cartão chegou. Abra o app e toque em <b>Desbloquear</b>, na primeira tela.", ("Abrir o app", "O app não abre", "Não pedi")),
                 sms("Agil: Valdir, seu cartao chegou. Desbloqueie no app, na primeira tela. Se o app falhar: 0800 000 0001 ou uma loja.")]),
    ("Dia 7", [push("Seu cartão está esperando", "Valdir, quer desbloquear agora? Leva 2 minutos."),
               bolha("WhatsApp", "Valdir, seu cartão ainda está bloqueado. Leva 2 minutos no app. Se o app não abrir, ligue 0800 000 0001.", ("Abrir o app", "Ligar", "Não pedi")),
               sms("Agil: Valdir, seu cartao ainda esta bloqueado. Abra o app ou ligue 0800 000 0001. Leva 2 minutos.")]),
    ("O app não abre", [bolha("WhatsApp", "Sem problema. Você pode desbloquear pelo telefone 0800 000 0001, com o cartão e o CPF em mãos, ou em qualquer loja, com documento com foto.", ("Ligar agora",))]),
    ("Não pedi", [bolha("WhatsApp", "Cancelamos o cartão final 4821, como você pediu. Nenhuma cobrança será feita."),
                  sms("Agil: Valdir, cancelamos o cartao final 4821 como voce pediu. Nenhuma cobranca sera feita.")])]}

QUADROS = {"ben": [("0 a 10 s", "Seu cartão chegou. Vamos desbloquear juntos?", "cartao"), ("10 a 25 s", "Passo 1: ligue para o número da carta e escolha a loja e a hora.", "fone"),
                   ("25 a 40 s", "Passo 2: no dia marcado, leve o cartão e um documento com foto.", "loja"), ("40 a 52 s", "Passo 3: na loja, você cria sua senha de 4 números.", "senha"),
                   ("52 a 60 s", "Pronto. O Ágil nunca pede sua senha.", "certo")],
           "emp": [("0 a 10 s", "Seu cartão chegou. Vamos desbloquear juntos?", "cartao"), ("10 a 25 s", "Passo 1: abra o app. O cartão aparece na primeira tela.", "app"),
                   ("25 a 40 s", "Passo 2: toque em Desbloquear e confirme os 4 últimos números.", "senha"), ("40 a 52 s", "Se o app não abrir, ligue para o número da carta ou vá a uma loja.", "fone"),
                   ("52 a 60 s", "Pronto. O Ágil nunca pede sua senha.", "certo")]}
ICO = {"cartao": "<rect x='10' y='22' width='44' height='28' rx='5'/><path d='M10 32h44'/>", "fone": "<path d='M20 14h8l4 11-6 4c3 8 8 13 16 16l4-6 11 4v8c0 3-3 5-5 5C30 56 8 34 15 19c1-3 3-5 5-5z'/>",
       "loja": "<path d='M12 28l4-13h32l4 13M14 28v24h36V28M12 28h40M27 52V40h10v12'/>", "senha": "<rect x='8' y='24' width='10' height='16' rx='3'/><rect x='21' y='24' width='10' height='16' rx='3'/><rect x='34' y='24' width='10' height='16' rx='3'/><rect x='47' y='24' width='10' height='16' rx='3'/>",
       "app": "<rect x='20' y='8' width='24' height='48' rx='6'/><path d='M28 48h8'/>", "certo": "<circle cx='32' cy='32' r='22'/><path d='M22 33l7 7 14-15'/>"}
def quadro(k, i, q):
    tm, leg, ic = q
    passo = leg.split(":")[0] if leg.startswith("Passo") else ""
    texto = leg.split(": ", 1)[1].capitalize() if passo else leg
    arte = mini(k, 150) if ic == "cartao" else "<svg viewBox='0 0 64 64' class='ic'>%s</svg>" % ICO[ic]
    pts = "".join("<i class='%s'></i>" % ("on" if j == i else "") for j in range(5))
    return ("<div class='qd %s'><div class='qt'><span class='tc'>%s</span><span class='ag-logo'>%sÁgil</span></div><div class='arte'>%s</div>"
            "<div class='leg'>%s<p>%s</p></div><div class='pts'>%s</div></div>") % (T[k]["cls"] if i in (0, 4) else "claro", tm, RAIO, arte, ("<b>%s</b>" % passo) if passo else "", texto, pts)

CSS = """*{box-sizing:border-box}body{margin:0;background:#EEF6F2}
.cab{background:var(--profundo);color:#fff;padding:44px 24px 36px}.cab>div,main{max-width:1160px;margin:0 auto}
.cab h1{font:500 50px/1 var(--f-titulo);font-stretch:122%;margin:22px 0 10px}.cab h1 em{font-style:normal;color:var(--menta)}.cab p{margin:0;max-width:640px}
.seq{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:24px}.seq span{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.22);border-radius:14px;padding:10px 14px;font-size:14px;line-height:1.3}.seq b{display:block;color:var(--menta);font-weight:600}.seq i{width:22px;height:2px;background:var(--menta);opacity:.6}.cab nav{display:flex;gap:8px;flex-wrap:wrap;margin-top:22px}.cab nav a{font:500 14px/1 var(--f-texto);color:var(--profundo);background:var(--menta);border-radius:999px;padding:9px 15px;text-decoration:none}
main{padding:8px 24px 60px}section{margin-top:44px}
h2{font:500 30px/1.1 var(--f-titulo);font-stretch:120%;color:var(--profundo);margin:0 0 6px}h2 small{font:500 14px/1 var(--f-texto);color:var(--progresso);display:block;margin-bottom:8px;letter-spacing:.06em}
.sub{margin:0 0 20px;color:var(--texto-suave);font-size:17px;max-width:760px}
h4{font:600 15px/1 var(--f-texto);letter-spacing:.05em;text-transform:uppercase;color:var(--sucesso);margin:26px 0 12px}
.par{display:grid;grid-template-columns:repeat(auto-fit,minmax(360px,1fr));gap:26px;justify-items:center}
.papel{width:440px;max-width:100%;min-height:622px;background:#FDFCF9;border-radius:6px;box-shadow:0 20px 40px rgba(0,55,52,.16);display:flex;flex-direction:column;overflow:hidden;font-size:16px}
.faixa{display:flex;justify-content:space-between;align-items:center;padding:16px 26px;font-size:14px;font-weight:500}.faixa .ag-logo{font-size:26px}
.emp .faixa{background:var(--profundo);color:#fff}.ben .faixa{background:var(--menta);color:var(--profundo)}.ben .faixa .ag-logo svg{fill:var(--profundo)}
.miolo{padding:22px 26px 12px;display:grid;gap:14px;flex:1;align-content:start}
.saud{font:500 30px/1.08 var(--f-titulo);font-stretch:118%;margin:0;color:var(--profundo)}.topo-carta{display:flex;gap:14px;align-items:flex-start;justify-content:space-between}.faixa.fina{padding:10px 26px}.faixa.fina .ag-logo{font-size:20px}.lead{margin:0;font-size:18px;font-weight:500}
.passos{list-style:none;padding:0;margin:0;display:grid;gap:12px}.passos li{display:flex;gap:14px;align-items:flex-start}
.passos b{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;font:600 22px/1 var(--f-texto);background:var(--profundo);color:var(--menta)}.ben .passos b{background:var(--menta);color:var(--profundo)}
.passos strong{display:block;font:600 19px/1.2 var(--f-texto)}.passos span{font-size:16px;color:var(--texto-suave);line-height:1.35}
.papel .ag-telefone b{font-size:34px}.pb{margin:0;font-size:16px;line-height:1.4}.np{margin:0;font-size:15px;line-height:1.4;border-top:1px solid #DDE6E3;padding-top:12px}
.pe{font-size:12px;color:var(--texto-suave);padding:10px 26px;border-top:1px solid #EEF2F1}
.verso .regras{margin:0;padding-left:20px;font-size:17px;line-height:1.5}.seg{background:var(--atencao-fundo);color:var(--atencao);border-radius:14px;padding:14px;font-size:16px;line-height:1.4}
.bloco{border:2px solid var(--profundo);border-radius:14px;padding:14px;font-size:16px}.bloco ul{margin:6px 0 0;padding-left:20px}.qrb{display:flex;gap:14px;align-items:center}.qrb span,.qrb em{display:block;font-size:15px}.qrb em{font-style:normal;color:var(--texto-suave);font-size:12px;margin-top:4px}
.qr{width:104px;height:104px;flex:none;fill:var(--profundo)}
.env{position:relative;width:520px;max-width:100%;height:330px;background:#FDFCF9;border-radius:8px;box-shadow:0 20px 40px rgba(0,55,52,.16);overflow:hidden;padding:26px}
.env .tira{position:absolute;left:0;top:0;bottom:0;width:18px}.emp .tira{background:var(--profundo)}.ben .tira{background:var(--menta)}
.env .ag-logo{font-size:26px;color:var(--profundo);margin-left:14px}.env .ag-logo svg{fill:var(--progresso)}
.env .ch{font:500 22px/1.2 var(--f-titulo);font-stretch:116%;color:var(--profundo);margin:14px 0 0 14px}
.dest{position:absolute;left:210px;top:176px;right:26px;border:1.5px solid #C9D6D3;border-radius:10px;padding:14px;font-size:15px;line-height:1.4;background:#fff}
.rem{position:absolute;left:40px;bottom:22px;font-size:13px;color:var(--texto-suave)}
.env.dentro{padding:0;background:transparent;box-shadow:none;height:430px;overflow:visible}.losango{position:absolute;left:0;right:0;top:0;height:320px;overflow:hidden;clip-path:polygon(50% 0,100% 170px,50% 100%,0 170px)}.emp .losango{background:var(--profundo);color:#9FE9CF}.ben .losango{background:var(--menta);color:var(--profundo)}.sombra-forro{position:absolute;left:0;right:0;top:170px;bottom:0;background:linear-gradient(rgba(0,20,16,.26),rgba(0,20,16,.12));border-top:1px solid rgba(0,20,16,.28)}

.ln{position:absolute;left:50%;height:20px;white-space:nowrap;font:500 15px/20px var(--f-texto);display:flex;align-items:center;gap:16px}.ln i{display:inline-flex}.ln svg{height:18px;fill:currentColor;opacity:.7}
.selo-post{position:absolute;right:26px;top:26px;width:62px;height:72px;border:1.5px dashed #9DB5AF;border-radius:6px;display:grid;place-items:center;text-align:center;font-size:11px;line-height:1.2;color:var(--texto-suave)}.carta-saindo .ag-logo{color:inherit;margin-left:0}.env.dentro.emp .carta-saindo .ag-logo svg{fill:var(--menta)}.env.dentro.ben .carta-saindo .ag-logo svg{fill:var(--profundo)}.carta-saindo{position:absolute;left:104px;right:104px;top:104px;height:230px;background:#FDFCF9;border-radius:6px 6px 0 0;box-shadow:0 -4px 18px rgba(0,55,52,.2);overflow:hidden}.carta-saindo p{margin:0;padding:0 18px;font-size:15px;font-weight:500}.carta-saindo .faixa{padding:10px 18px;font-size:12px}.carta-saindo .faixa .ag-logo{font-size:19px}.carta-saindo b{display:block;font:500 22px/1.1 var(--f-titulo);font-stretch:118%;color:var(--profundo);padding:14px 18px}.bolso{position:absolute;left:0;right:0;top:170px;height:230px;background:linear-gradient(#F6F3EC,#EFEBE2);clip-path:polygon(0 0,50% 150px,100% 0,100% 100%,0 100%);border-radius:0 0 8px 8px;filter:drop-shadow(0 12px 22px rgba(0,55,52,.2))}.rot-int{position:absolute;left:0;right:0;top:408px;text-align:center;font-size:13px;color:var(--texto-suave)}
.momento{background:#fff;border:1px solid #D7E2DF;border-radius:20px;padding:18px;margin-bottom:14px}.momento h5{font:600 18px/1 var(--f-texto);margin:0 0 14px;color:var(--profundo)}
.canais{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px;align-items:start}
.canal{font:600 12px/1 var(--f-texto);letter-spacing:.06em;text-transform:uppercase;color:var(--texto-suave);margin-bottom:8px}
.bolha{background:var(--nevoa);border-radius:4px 18px 18px 18px;padding:12px 14px;font-size:16px;line-height:1.4;color:var(--texto);box-shadow:0 2px 0 rgba(0,55,52,.06)}.bts span{box-shadow:0 1px 0 rgba(0,55,52,.08)}.sms .bolha{background:#E9EEED;border-radius:18px 18px 18px 4px;font-family:ui-monospace,Menlo,monospace;font-size:14px}
.bts{display:grid;gap:6px;margin-top:10px}.bts span{background:#fff;border-radius:10px;padding:10px;text-align:center;font:600 15px/1 var(--f-texto);color:var(--profundo)}
.cont{font-size:12px;color:var(--texto-suave);margin-top:6px}.video{background:linear-gradient(155deg,#0b5a52,var(--profundo));color:#fff;border-radius:12px;height:132px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;margin-bottom:10px;font:500 14px/1 var(--f-texto)}.video i{width:48px;height:48px;border-radius:50%;background:var(--menta);position:relative}.video i:after{content:'';position:absolute;left:19px;top:14px;border-left:15px solid var(--profundo);border-top:10px solid transparent;border-bottom:10px solid transparent}
.push .ag-notificacao{box-shadow:0 6px 18px rgba(0,55,52,.14);font-size:16px}
.story{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}@media(max-width:900px){.story{grid-template-columns:repeat(2,1fr)}}
.qd{aspect-ratio:9/16;border-radius:22px;padding:14px;display:flex;flex-direction:column;gap:10px;overflow:hidden;box-shadow:0 14px 30px rgba(0,55,52,.14)}.qt{display:flex;justify-content:space-between;align-items:center}.arte{flex:1;display:grid;place-items:center}.leg{background:rgba(255,255,255,.14);border-radius:14px;padding:12px}.qd.claro .leg,.qd.ben .leg{background:var(--nevoa)}.qd.ben .leg{background:rgba(255,255,255,.55)}.leg b{display:inline-block;font:600 12px/1 var(--f-texto);letter-spacing:.05em;text-transform:uppercase;background:var(--profundo);color:var(--menta);border-radius:99px;padding:5px 10px;margin-bottom:8px}.pts{display:flex;gap:5px;justify-content:center}.pts i{width:7px;height:7px;border-radius:50%;background:currentColor;opacity:.25}.pts i.on{opacity:1;width:20px;border-radius:4px}
.qd.emp{background:var(--profundo);color:#fff}.qd.ben{background:var(--menta);color:var(--profundo)}.qd.claro{background:#fff;color:var(--profundo);border:1px solid #D7E2DF}
.qd .tc{font:600 12px/1 var(--f-texto);opacity:.8}.qd .ic{width:64%;fill:none;stroke:currentColor;stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round;background:var(--nevoa);border-radius:50%;padding:13%;color:var(--profundo)}.qd.emp .ic{background:rgba(64,255,188,.16);color:var(--menta)}.qd.ben .ic{background:rgba(255,255,255,.55)}
.qd .ag-logo{font-size:15px}.qd.ben .ag-logo svg,.qd.claro .ag-logo svg{fill:var(--progresso)}
.qd p{margin:0;font:600 16.5px/1.25 var(--f-texto)}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:16px;overflow:hidden;font-size:15.5px}td,th{text-align:left;padding:10px 14px;border-bottom:1px solid #E3EAE8;vertical-align:top}th{background:var(--profundo);color:#fff;font-weight:500}
.rod{font-size:14px;color:var(--texto-suave);margin-top:40px}"""

def secao_msgs(k, tit):
    h = "<h4>%s</h4>" % tit
    for m, cs in MSG[k]:
        h += "<div class='momento'><h5>%s</h5><div class='canais'>%s</div></div>" % (m, "".join(cs))
    return h

html = ("<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Ágil · peças físicas e mensagens (estudo de caso)</title>"
        "<link rel='icon' href='../favicon.ico?v=3' sizes='any'><link rel='icon' type='image/png' sizes='32x32' href='../favicon-32.png?v=3'><link rel='apple-touch-icon' href='../apple-touch-icon.png?v=3'><link rel='stylesheet' href='../4-design-system/agil.css'><style>%s</style></head><body class='ag'>"
        "<svg width='0' height='0' style='position:absolute'><defs><symbol id='raio' viewBox='0 0 106 150'><path d='M50,0 L96,0 L78.12,43.22 Q72,58 88,58 L104,58 L30,150 L41.88,105.46 Q46,90 30,90 L2,90 Z'/></symbol></defs></svg>"
        "<header class='cab'><div><span class='ag-logo' style='font-size:34px'>%sÁgil</span><h1>Peças físicas e <em>mensagens</em></h1>"
        "<p>O que chega às mãos e ao celular do cliente: a carta, o envelope, os avisos e o vídeo. Tudo diz a mesma coisa que o app.</p>"
        "<div class='seq'><span><b>Dia 0</b>Aviso de envio</span><i></i><span><b>Até 10 dias</b>Envelope e carta</span><i></i><span><b>Na entrega</b>Aviso com o vídeo</span><i></i><span><b>Dia 7</b>Lembrete</span><i></i><span><b>Dia 30</b>Fim dos lembretes</span></div><nav><a href='#carta'>Carta</a><a href='#envelope'>Envelope</a><a href='#mensagens'>Mensagens</a><a href='#video'>Vídeo</a><a href='#regras'>Regras</a><a href='../5-prototipo/index.html'>Protótipo</a></nav></div></header><main>" % (CSS, RAIO))
html += ("<section id='carta'><h2><small>01</small>Carta do envelope</h2><p class='sub'>Uma folha, frente e verso. A cor da faixa é a cor do cartão. A frente responde “o que eu faço agora?”; o verso cuida da senha e da segurança.</p>"
         "<h4>Cartão do benefício</h4><div class='par' id='carta-ben'>%s%s</div><h4>Cartão do empréstimo</h4><div class='par' id='carta-emp'>%s%s</div></section>") % (carta_frente("ben"), carta_verso("ben"), carta_frente("emp"), carta_verso("emp"))
html += ("<section id='envelope'><h2><small>02</small>Envelope</h2><p class='sub'>Por fora, discreto: não diz que há um cartão dentro, só traz o logotipo e uma tira na cor do tipo. Por dentro, o padrão do raio repete a instrução: mesmo que a carta se perca, o envelope lembra o que fazer.</p>"
         "<h4>Cartão do benefício</h4><div class='par' id='env-ben'>%s</div><h4>Cartão do empréstimo</h4><div class='par' id='env-emp'>%s</div></section>") % (envelope("ben"), envelope("emp"))
html += ("<section id='mensagens'><h2><small>03</small>Mensagens</h2><p class='sub'>Cada momento sai nos canais que o cliente tem. O SMS vai sem acento e cabe em 160 caracteres. “Não pedi” aparece em todo aviso até o desbloqueio.</p>"
         "<div id='msg-ben'>%s</div><div id='msg-emp'>%s</div></section>") % (secao_msgs("ben", "Cartão do benefício · Dona Cida"), secao_msgs("emp", "Cartão do empréstimo · Seu Valdir"))
html += ("<section id='video'><h2><small>04</small>Vídeo de 1 minuto</h2><p class='sub'>Vai no WhatsApp junto com o aviso de entrega. Vertical, com a frase grande na tela e narração calma. Nunca mostra senha, saldo nem número completo.</p>"
         "<h4>Cartão do benefício</h4><div class='story' id='vid-ben'>%s</div><h4>Cartão do empréstimo</h4><div class='story' id='vid-emp'>%s</div></section>") % (
             "".join(quadro("ben", i, q) for i, q in enumerate(QUADROS["ben"])), "".join(quadro("emp", i, q) for i, q in enumerate(QUADROS["emp"])))
html += ("<section id='regras'><h2><small>05</small>Regras de envio</h2><table><tr><th>Regra</th><th>Como vale</th></tr>"
         "<tr><td>Telefone</td><td>Sempre o do tipo de cartão do cliente. Nunca os dois na mesma peça</td></tr><tr><td>Horário</td><td>Nenhuma mensagem entre 20h e 8h</td></tr>"
         "<tr><td>Frequência</td><td>Um lembrete por semana, no máximo, até o dia 30. Depois, nada</td></tr><tr><td>Dado sensível</td><td>Nenhuma peça leva senha, saldo ou número completo do cartão</td></tr>"
         "<tr><td>Quem não pediu</td><td>Cartão cancelado por “não pedi” não recebe carta, lembrete nem vídeo</td></tr><tr><td>Sem WhatsApp</td><td>O SMS leva o mesmo conteúdo, com o telefone no lugar do vídeo</td></tr>"
         "<tr><td>Mesma frase em todo lugar</td><td>Carta, mensagem, vídeo e app usam as mesmas palavras para o mesmo passo</td></tr></table></section>"
         "<p class='rod'>Ágil é um banco fictício de estudo de caso. Nomes, endereços e telefones são inventados; o código da carta é ilustrativo e não abre nada. Mensagens com botões no WhatsApp dependem de modelos aprovados pela plataforma.</p></main></body></html>")
(RAIZ / "docs" / "6-pecas" / "index.html").write_text(html, encoding="utf-8")
import re
for k in MSG:
    for m, cs in MSG[k]:
        for c in cs:
            x = re.search(r"(\d+) de 160", c)
            if x and int(x.group(1)) > 160: print("SMS LONGO:", k, m, x.group(1))
print("ok")
