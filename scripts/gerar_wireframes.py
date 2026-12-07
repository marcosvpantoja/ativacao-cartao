"""Gera docs/5-prototipo/wireframes.html: wireframes em cinza de todas as telas do app, por fluxo."""
from pathlib import Path
from html import escape as e
RAIZ = Path(__file__).resolve().parent.parent

def el(t):
    k = t[0]
    if k == "top":   return "<div class='top'><i></i><b>Logo</b><span>Ouvir</span></div>"
    if k == "tag":   return "<span class='tag'>%s</span>" % e(t[1])
    if k == "h":     return "<h4>%s</h4>" % e(t[1])
    if k == "p":     return "<p>%s</p>" % e(t[1])
    if k == "card":  return "<div class='card'><i></i><span>•••• %s</span></div>" % e(t[1])
    if k == "btn":   return "<div class='btn'>%s%s</div>" % (e(t[1]), ("<em>%s</em>" % e(t[2])) if len(t) > 2 else "")
    if k == "btn2":  return "<div class='btn b2'>%s%s</div>" % (e(t[1]), ("<em>%s</em>" % e(t[2])) if len(t) > 2 else "")
    if k == "link":  return "<div class='link'>%s%s</div>" % (e(t[1]), ("<em>%s</em>" % e(t[2])) if len(t) > 2 else "")
    if k == "input": return "<label>%s</label><div class='inp'>%s</div>" % (e(t[1]), e(t[2]) if len(t) > 2 else "")
    if k == "opt":   return "<div class='opt%s'>%s</div>" % (" on" if len(t) > 2 else "", e(t[1]))
    if k == "tel":   return "<div class='tel'><small>Telefone do seu cartão</small>%s</div>" % e(t[1])
    if k == "notif": return "<div class='notif'><b>%s</b>%s<div class='acoes'>%s</div></div>" % (e(t[1]), e(t[2]), "".join("<span>%s</span>" % e(a) for a in t[3]))
    if k == "steps": return "<div class='steps'>%s</div>" % "".join("<i class='%s'></i>" % ("on" if i < t[1] else "") for i in range(t[2]))
    if k == "ok":    return "<div class='ok'>✓ %s</div>" % e(t[1])
    if k == "err":   return "<div class='err'>! %s</div>" % e(t[1])
    if k == "lista": return "<ul>%s</ul>" % "".join("<li>%s</li>" % e(x) for x in t[1])
    if k == "esp":   return "<div style='flex:1'></div>"
    return ""

def tela(id_, titulo, els, nota, bloqueio=False):
    corpo = "".join(el(x) for x in els)
    return ("<figure><div class='id'>%s</div><div class='fone%s'><div class='tl'>%s</div></div><figcaption><b>%s</b>%s</figcaption></figure>"
            % (id_, " lock" if bloqueio else "", corpo, e(titulo), e(nota)))

SETA = "<div class='seta'>→</div>"
OU = "<div class='seta ou'>ou</div>"
T = ("top",)
FLUXOS = [
 ("1", "Chegada do cartão", "Os dois cartões", "O aviso leva direto à tela inicial, que já mostra o cartão e um único próximo passo. O botão principal muda conforme o tipo de cartão.", [
   tela("1.1", "Aviso de entrega", [("esp",), ("notif", "Seu cartão chegou", "Olá, Valdir. Falta só um passo para usar.", ["Abrir", "Não pedi"])], "Chega por push, WhatsApp e SMS em até 2 horas após a entrega. Não é enviado se o cartão já foi desbloqueado.", True), SETA,
   tela("1.2", "Tela inicial · empréstimo", [T, ("tag", "Chegou"), ("h", "Olá, Valdir. Seu cartão chegou."), ("card", "4821"), ("p", "Falta só um passo para usar."), ("btn", "Desbloquear o cartão", "→ 2.1"), ("btn2", "Preciso de ajuda", "→ 4.1"), ("link", "Não pedi este cartão", "→ 6.1")], "Um botão principal. A ajuda e o “não pedi” ficam sempre visíveis, sem menu."), OU,
   tela("1.3", "Tela inicial · benefício", [T, ("tag", "Chegou"), ("h", "Olá, Cida. Seu cartão chegou."), ("card", "7305"), ("p", "Para desbloquear, é preciso ir a uma loja com documento com foto."), ("btn", "Marcar hora na loja", "→ 3.1"), ("btn2", "Preciso de ajuda", "→ 4.1"), ("link", "Não pedi este cartão", "→ 6.1")], "Mesma estrutura, outro botão: o cartão do benefício não desbloqueia no app. A tela diz isso antes de a pessoa tentar."),
 ]),
 ("2", "Desbloqueio no app", "Seu Valdir · cartão do empréstimo", "Três passos, um por tela, com a barra de progresso. Só os quatro últimos números do cartão; a senha nunca aparece.", [
   tela("2.1", "Confirmar dados", [T, ("steps", 1, 3), ("h", "Passo 1 de 3: confirme seus dados"), ("input", "Últimos 4 números do cartão", "_ _ _ _"), ("input", "Seu CPF", "000.000.000-00"), ("btn", "Continuar", "→ 2.2"), ("btn2", "Não consigo", "→ 4.1")], "Teclado numérico. “Não consigo” leva ao plano B, sem beco sem saída."), SETA,
   tela("2.1e", "Dados não conferem", [T, ("steps", 1, 3), ("h", "Passo 1 de 3: confirme seus dados"), ("input", "Últimos 4 números do cartão", "4 8 2 0"), ("err", "Os números não conferem. Olhe a frente do cartão e tente de novo."), ("input", "Seu CPF", "123.456.789-00"), ("btn", "Tentar de novo"), ("btn2", "Ligar para o telefone do cartão", "→ 4.1")], "O erro diz o que conferir. Na segunda falha, o botão de ligar vira o principal."), SETA,
   tela("2.2", "Criar senha", [T, ("steps", 2, 3), ("h", "Passo 2 de 3: crie sua senha"), ("p", "4 números. Não use sua data de nascimento."), ("input", "Senha", "• • • •"), ("input", "Repita a senha", "• • • •"), ("btn", "Desbloquear", "→ 2.3")], "A senha fica oculta. O áudio lê a instrução, nunca a senha."), SETA,
   tela("2.3", "Cartão desbloqueado", [T, ("steps", 3, 3), ("ok", "Pronto, Valdir. Cartão desbloqueado."), ("card", "4821"), ("p", "Já pode usar. Guarde o cartão e a senha em lugares diferentes."), ("btn", "Voltar ao início", "→ 5.2")], "Fim do caminho principal. A métrica conta quem chega aqui e usa o cartão em 30 dias."),
 ]),
 ("3", "Marcar hora na loja", "Dona Cida · cartão do benefício", "O app não desbloqueia este cartão: ele marca o atendimento, diz o que levar e evita a viagem perdida.", [
   tela("3.1", "Escolher a loja", [T, ("steps", 1, 3), ("h", "Passo 1 de 3: escolha a loja"), ("opt", "Loja Centro · 1,2 km", 1), ("opt", "Loja Norte · 3,5 km"), ("opt", "Loja Shopping · 4,1 km"), ("btn", "Continuar", "→ 3.2"), ("btn2", "Prefiro ligar", "→ 4.1")], "As lojas mais próximas primeiro. Quem prefere telefone vai para o plano B."), SETA,
   tela("3.2", "Escolher dia e hora", [T, ("steps", 2, 3), ("h", "Passo 2 de 3: escolha o dia e a hora"), ("opt", "Terça, 10h", 1), ("opt", "Quarta, 14h"), ("opt", "Quinta, 9h"), ("link", "Ver mais horários"), ("btn", "Marcar", "→ 3.3")], "Três opções grandes, em vez de um calendário. Mais horários ficam a um toque."), SETA,
   tela("3.3", "Hora marcada", [T, ("steps", 3, 3), ("ok", "Hora marcada"), ("h", "Terça, 10h · Loja Centro"), ("lista", ["Leve documento com foto", "Leve o cartão", "O atendimento leva cerca de 15 minutos"]), ("tel", "0800 000 0002"), ("btn2", "Mudar o horário", "→ 3.2"), ("btn", "Voltar ao início", "→ 5.1")], "Diz o que levar e repete o telefone do cartão. Um lembrete sai na véspera."),
 ]),
 ("4", "Plano B", "Os dois cartões", "Aparece a partir de qualquer tela. Sempre o telefone do tipo de cartão do cliente e a loja, com o que cada um resolve.", [
   tela("4.1", "Ajuda · empréstimo", [T, ("h", "Sem problema, a gente ajuda"), ("p", "Ligue para o telefone do seu cartão. Ele desbloqueia na hora, com o cartão e o CPF."), ("tel", "0800 000 0001"), ("btn", "Ligar agora"), ("btn2", "Ir a uma loja", "→ 3.1"), ("link", "Voltar")], "No empréstimo, o telefone desbloqueia. A loja é a terceira opção."), OU,
   tela("4.2", "Ajuda · benefício", [T, ("h", "Sem problema, a gente ajuda"), ("p", "Ligue para o telefone do seu cartão. A gente marca sua hora na loja."), ("tel", "0800 000 0002"), ("btn", "Ligar agora"), ("btn2", "Marcar hora pelo app", "→ 3.1"), ("link", "Voltar")], "No benefício, o telefone não desbloqueia: ele marca a hora. O texto avisa isso."),
 ]),
 ("5", "Status com motivo", "Os dois cartões", "Quando o cartão não está livre, a tela diz por quê e o que fazer. Nada de “contate o atendimento”.", [
   tela("5.1", "Meu cartão · bloqueado", [T, ("h", "Meu cartão"), ("card", "7305"), ("tag", "Bloqueado"), ("p", "Por quê? Ele só é liberado em uma loja, com documento com foto. É para proteger o seu benefício."), ("btn", "Marcar hora na loja", "→ 3.1"), ("link", "Não pedi este cartão", "→ 6.1")], "O motivo vem em uma frase, com o próximo passo como botão. No empréstimo, o botão é “Desbloquear agora”."), SETA,
   tela("5.2", "Meu cartão · ativo", [T, ("h", "Meu cartão"), ("card", "4821"), ("tag", "Ativo"), ("p", "Desbloqueado em 07/12. Já pode usar."), ("tel", "0800 000 0001"), ("btn2", "Bloquear o cartão"), ("link", "Preciso de ajuda", "→ 4.1")], "Depois do desbloqueio, a mesma tela mostra o estado novo e o telefone."),
 ]),
 ("6", "Não pedi este cartão", "Os dois cartões", "Cancelar com um toque e uma confirmação, com a garantia de que não haverá cobrança. Esse cartão sai da métrica.", [
   tela("6.1", "Confirmar", [T, ("h", "Não pediu este cartão?"), ("card", "4821"), ("p", "Podemos cancelar agora. Nenhuma cobrança será feita."), ("btn", "Sim, cancelar o cartão", "→ 6.2"), ("btn2", "Não, voltar")], "Uma confirmação, sem pergunta de retenção nem oferta."), SETA,
   tela("6.2", "Cartão cancelado", [T, ("ok", "Cartão cancelado"), ("p", "Cartão final 4821 cancelado. Nenhuma cobrança será feita."), ("p", "Registrado em 07/12, pelo app."), ("lista", ["Pode cortar e descartar o cartão", "Você recebe a confirmação por SMS"]), ("btn", "Voltar ao início")], "Mostra os quatro últimos números, a frase da garantia e o registro, como no critério de aceite."),
 ]),
 ("7", "Lembrete do dia 7", "Os dois cartões", "Para quem recebeu e ainda não desbloqueou. Retoma de onde a pessoa parou, sem tom de cobrança.", [
   tela("7.1", "Lembrete", [("esp",), ("notif", "Seu cartão está esperando", "Cida, quer marcar a hora na loja? Leva 2 minutos.", ["Marcar hora", "Ligar", "Não pedi"])], "No máximo um por semana, até o dia 30. Repete o canal principal e o plano B.", True), SETA,
   tela("7.2", "Retomada", [T, ("tag", "Falta um passo"), ("h", "Olá, Cida. Vamos terminar?"), ("card", "7305"), ("p", "Você parou em: escolher a loja."), ("btn", "Continuar de onde parei", "→ 3.1"), ("btn2", "Preciso de ajuda", "→ 4.2"), ("link", "Não pedi este cartão", "→ 6.1")], "A tela inicial lembra onde a pessoa parou e oferece continuar."),
 ]),
]

CSS = """*{box-sizing:border-box;margin:0}body{font-family:Verdana,Arial,sans-serif;background:#f3f3f3;color:#222;padding:28px}
h1{font-size:24px}h1+p{font-size:14px;max-width:820px;margin:6px 0 4px;line-height:1.45}
nav{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 6px}nav a{font-size:12px;color:#222;border:1px solid #999;border-radius:99px;padding:5px 12px;text-decoration:none;background:#fff}
section{background:#fff;border:1px solid #ccc;border-radius:12px;padding:22px;margin-top:22px}
section h2{font-size:18px}section h2 span{font-weight:400;font-size:13px;color:#666;margin-left:8px}section>p{font-size:13px;color:#444;max-width:820px;margin:6px 0 18px;line-height:1.45}
.linha{display:flex;align-items:flex-start;gap:10px;overflow-x:auto;padding-bottom:6px}
figure{width:232px;flex:none}.id{font-size:11px;font-weight:700;color:#fff;background:#555;display:inline-block;padding:2px 8px;border-radius:4px;margin-bottom:6px}
.fone{width:232px;height:452px;border:2px solid #444;border-radius:24px;background:#fff;padding:8px}.fone.lock{background:#e4e4e4}
.tl{height:100%;border-radius:16px;display:flex;flex-direction:column;gap:7px;padding:8px;overflow:hidden}
.top{display:flex;align-items:center;gap:6px;border-bottom:1px solid #bbb;padding-bottom:6px;font-size:10px}.top i{width:14px;height:14px;border:1.5px solid #555;border-radius:3px}.top span{margin-left:auto;border:1px solid #555;border-radius:99px;padding:2px 8px}
.tag{align-self:flex-start;font-size:10px;border:1px solid #555;border-radius:99px;padding:2px 9px}
h4{font-size:13px;line-height:1.25}.tl p{font-size:10.5px;line-height:1.35;color:#333}
.card{height:74px;border:1.5px solid #555;border-radius:8px;background:repeating-linear-gradient(135deg,#eee 0 6px,#f8f8f8 6px 12px);position:relative;flex:none}.card i{position:absolute;left:10px;top:10px;width:18px;height:14px;border:1.5px solid #555;border-radius:3px;background:#fff}.card span{position:absolute;left:10px;bottom:8px;font-size:10px;letter-spacing:1px}
.btn{position:relative;text-align:center;font-size:11px;font-weight:700;background:#444;color:#fff;border-radius:8px;padding:9px 6px;flex:none}.btn.b2{background:#fff;color:#222;border:1.5px solid #444}
.link{position:relative;text-align:center;font-size:10px;text-decoration:underline;padding:2px}
em{font-style:normal;position:absolute;right:-4px;top:-7px;background:#fff;color:#222;border:1px solid #222;border-radius:4px;font-size:8.5px;font-weight:700;padding:1px 4px;text-decoration:none}
label{font-size:9.5px;font-weight:700;margin-bottom:-4px}.inp{border:1.5px solid #555;border-radius:6px;padding:7px;font-size:11px;color:#777}
.opt{border:1.5px solid #888;border-radius:6px;padding:8px;font-size:11px}.opt.on{border-color:#222;background:#e6e6e6;font-weight:700}
.tel{border:1.5px dashed #444;border-radius:8px;padding:6px;text-align:center;font-size:14px;font-weight:700}.tel small{display:block;font-size:8.5px;font-weight:400}
.notif{background:#fff;border:1.5px solid #555;border-radius:10px;padding:9px;font-size:10.5px;line-height:1.35;margin-bottom:60px}.notif b{display:block;font-size:11px}.acoes{display:flex;gap:5px;margin-top:7px}.acoes span{border:1px solid #555;border-radius:99px;padding:2px 8px;font-size:9.5px}
.steps{display:flex;gap:4px;justify-content:center}.steps i{width:28px;height:4px;background:#ccc;border-radius:2px}.steps i.on{background:#444}
.ok{font-size:13px;font-weight:700;border-left:4px solid #444;padding-left:8px}.err{font-size:10px;border:1.5px solid #444;border-radius:6px;padding:5px;background:#eee}
ul{font-size:10.5px;padding-left:16px;line-height:1.5}
figcaption{font-size:11px;line-height:1.4;color:#444;margin-top:8px}figcaption b{display:block;color:#111;font-size:12px}
.seta{align-self:center;font-size:22px;color:#555;margin-top:-60px;flex:none;width:26px;text-align:center}.seta.ou{font-size:11px;border:1px solid #777;border-radius:99px;padding:3px 0;background:#fff}
.leg{font-size:12px;margin-top:10px;color:#444}"""

h = ["<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><link rel='icon' href='../favicon.ico?v=3' sizes='any'><link rel='icon' type='image/png' sizes='32x32' href='../favicon-32.png?v=3'><link rel='apple-touch-icon' href='../apple-touch-icon.png?v=3'><title>Ágil · wireframes do app</title><style>%s</style></head><body>" % CSS,
     "<h1>Wireframes do app</h1><p>Todas as telas do protótipo em baixa fidelidade, sem marca, organizadas por fluxo. Servem para validar a ordem das telas, o texto e os botões antes do visual. Os quadradinhos com seta (→ 2.1) dizem para onde cada botão leva.</p>",
     "<p class='leg'>Em todas as telas: botão <b>Ouvir</b> no topo, um passo por tela, e um caminho de ajuda. Banco fictício de estudo de caso.</p><nav>"]
for n, tit, quem, _, _ in FLUXOS: h.append("<a href='#f%s'>%s. %s</a>" % (n, n, e(tit)))
h.append("<a href='index.html'>Protótipo</a></nav>")
tot = 0
for n, tit, quem, desc, telas in FLUXOS:
    tot += sum(1 for t in telas if t.startswith("<figure"))
    h.append("<section id='f%s'><h2>Fluxo %s · %s<span>%s</span></h2><p>%s</p><div class='linha'>%s</div></section>" % (n, n, e(tit), e(quem), e(desc), "".join(telas)))
h.append("</body></html>")
(RAIZ / "docs" / "5-prototipo" / "wireframes.html").write_text("".join(h), encoding="utf-8")
print("fluxos:", len(FLUXOS), "telas:", tot)
