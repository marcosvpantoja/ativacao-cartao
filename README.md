<p align="center"><img src="docs/img/anim/capa.svg" alt="O cartão chega. E depois? Estudo de caso de produto sobre desbloqueio e ativação de cartão" width="100%"></p>

<p align="center"><b>Leia:</b> <a href="#resumo">Resumo</a> · <a href="#a-resposta">A resposta</a> · <a href="#como-ler">Como ler</a> · <a href="#1-por-que-importa">Capítulos</a> · <a href="#o-que-o-estudo-não-sabe">Limites</a> · <a href="#páginas-publicadas">Páginas</a></p>


## Resumo

<img src="docs/img/anim/numeros.svg" alt="O estudo em números: 63,2% de primeiro uso em 30 dias, 33.492 cartões parados por ano, R$ 3,5 a 10,6 milhões de receita bruta (teto) e R$ 379 mil a 1,16 milhão no cenário médio" width="100%">

Uma parte dos cartões entregues nunca é usada, porque o cliente não sabe qual canal o desbloqueia. Este estudo de caso de produto parte de dados públicos de um banco com atendimento digital e presencial, mede o problema com uma linha de base simulada e declarada, e propõe **uma regra de desbloqueio por tipo de cartão, dita do mesmo jeito em todos os canais**, com avisos no caminho, carta e envelope que repetem a instrução e um app com um passo por tela.

| | |
|---|---|
| **Problema** | Pensionistas do INSS e clientes de empréstimo recebem o cartão e não chegam ao primeiro uso: o banco indica quatro canais diferentes para o mesmo desbloqueio |
| **Ponto de partida** | 63,2% de primeiro uso em 30 dias, na linha de base simulada (faixa de 57% a 69%) |
| **Solução** | Regra única por tipo de cartão, avisos, carta e envelope, app simplificado para a terceira idade |
| **Entregáveis** | [Protótipo navegável](https://marcosvpantoja.github.io/ativacao-cartao/5-prototipo/index.html) · [peças físicas e mensagens](https://marcosvpantoja.github.io/ativacao-cartao/6-pecas/index.html) · [proposta de uma página](docs/7-proposta/proposta-de-uma-pagina.pdf) |
| **Valor** | Para cada 10.000 cartões enviados por mês, **33.492 cartões por ano** ficam sem primeiro uso, o que deixa de gerar **R$ 3,5 a 10,6 milhões** de receita bruta (teto). Cada ponto a mais vale 911 cartões, ou R$ 95 a 290 mil; o cenário médio (+4 pontos) vale **R$ 379 mil a 1,16 milhão por ano**. Estimativa com volume simulado e médias nacionais: [veja a conta](docs/1-descoberta/07-estimativa-financeira.md) |
| **Como provar** | Piloto de três meses com sorteio por cartão e três cenários de meta (+2, +4 e +6 pontos) |
| **Limite** | Nenhum teste com pessoas e nenhum dado interno do banco: o que é simulado ou hipótese está marcado |

> **Independente e declarado.** O banco de referência do problema é o Agibank, descrito só com informação pública, sem vínculo e sem dados internos. A solução é desenhada para um banco fictício, o **Ágil**, com identidade própria, para não imitar nenhuma marca real.

## O problema, em uma frase

Clientes que recebem um cartão, principalmente pensionistas do INSS com o cartão do benefício, não chegam ao primeiro uso porque **não sabem qual canal desbloqueia o cartão deles**, e os caminhos até o desbloqueio (app, telefone, loja) falham ou se contradizem.

## A resposta

Está na [proposta de uma página](docs/7-proposta/proposta-de-uma-pagina.pdf), um PDF para quem decide, e se desdobra nos capítulos abaixo: a regra e a jornada no [capítulo 7](#7-a-solução), o produto no [9](#9-o-produto) e o valor e a prova no [11](#11-quanto-vale-e-como-provar).

## Como ler

| Se você tem | Leia |
|---|---|
| 2 minutos | A [proposta de uma página](docs/7-proposta/proposta-de-uma-pagina.pdf) |
| 10 minutos | A proposta, o [protótipo](https://marcosvpantoja.github.io/ativacao-cartao/5-prototipo/index.html) e o [livro de marca](https://marcosvpantoja.github.io/ativacao-cartao/3-marca/index.html) |
| O tempo todo | Os onze capítulos abaixo, em ordem. Cada um responde a uma pergunta e leva ao próximo |

<img src="docs/img/anim/mapa-leitura.svg" alt="Mapa de leitura: do capítulo 1, por que importa, ao 11, quanto vale e como provar, passando por fontes, setor, pessoas, métrica, prioridade, solução, marca, produto e peças" width="100%">

---

<img src="docs/img/anim/cap-01.svg" alt="Capítulo 1 de 11, ato I, o problema" width="100%">

## 1. Por que importa

**Pergunta:** vale a pena olhar para o desbloqueio do cartão?

O Agibank tem 8,3 milhões de clientes ativos e 1.115 unidades físicas. Cerca de 1,7 milhão são aposentados e pensionistas do INSS que recebem o benefício por uma conta no banco, perto de 20% da base. O banco descreve a jornada como "pensada também para clientes que não são nativos digitais". No 2º trimestre de 2026, as despesas administrativas subiram 21% e o índice de eficiência piorou: a pressão é de eficiência, e atendimento que resolve o que o app não resolveu custa caro.

Quem tem cartão precisa desbloquear, ver a fatura, pedir segunda via, ajustar o limite, contestar uma compra. Quando o app não resolve, o cliente liga ou vai à loja. O estudo recorta o **primeiro passo**: sem o desbloqueio, nada mais acontece.

📄 [`docs/1-descoberta/00-enquadramento.md`](docs/1-descoberta/00-enquadramento.md): contexto, problema, escopo e o que fica de fora.

<img src="docs/img/anim/cap-02.svg" alt="Capítulo 2 de 11, ato I, o problema" width="100%">

## 2. O que as fontes mostram

**Pergunta:** o problema existe, e onde exatamente?

Três levantamentos, só com fontes públicas:

| Levantamento | O que achou | Documento |
|---|---|---|
| Evidências públicas | O banco indica **quatro canais diferentes** para o mesmo desbloqueio (telefone, app, app ou loja, só loja) e **três conjuntos de telefones**, conforme o documento ou a resposta: a cartilha manda ligar, a FAQ separa por "tem conta digital", e uma resposta no Reclame Aqui diz que o primeiro desbloqueio do benefício só acontece na loja | [`01-evidencias-publicas.md`](docs/1-descoberta/01-evidencias-publicas.md) |
| Relatos de usuários | 500 avaliações do app, reclamações lidas com a resposta do banco e vídeos sobre desbloqueio | [`02-relatos-de-usuarios.md`](docs/1-descoberta/02-relatos-de-usuarios.md) |
| Dados de cartões | De 40.000 avaliações da Google Play, 19.121 são negativas, 570 falam de cartão e **165 tratam do caminho até o primeiro uso** | [`03-dados-de-cartoes.md`](docs/1-descoberta/03-dados-de-cartoes.md) |

<img src="docs/img/anim/funil-google-play.svg" alt="Funil da Google Play: 19.121 avaliações negativas, 570 sobre cartão, 165 no caminho até o uso e 35 sobre o desbloqueio" width="100%">

<img src="docs/img/anim/instrucoes-desbloqueio.svg" alt="Quatro instruções oficiais para o mesmo desbloqueio: telefone, app, app ou loja e só loja" width="100%">

**O achado que muda o recorte:** nessas 165 queixas, o acesso ao app pesa 45%, o recebimento 27% e o desbloqueio em si só 21%. Nas 50 avaliações sobre desbloqueio, a barreira mais citada é o canal de apoio que não resolve (19 de 50). Só 2 de 50 apontam erro na tela de desbloqueio. O problema é menos de tela e mais de **instrução contraditória e de caminho**.

<img src="docs/img/anim/caminho-composicao.svg" alt="Passos citados no caminho até o primeiro uso: acesso ao app 74, recebimento 44, desbloqueio 35, cartão que não aparece 24 e senha 11" width="100%">

<img src="docs/img/anim/cap-03.svg" alt="Capítulo 3 de 11, ato II, contexto e métrica" width="100%">

## 3. Como o setor faz

**Pergunta:** os planos B da solução (atendimento agendado, familiar ou procurador, visita a acamados) são prática do setor? Há estatística de resultado?

| Prática | Brasil | Mundo |
|---|---|---|
| Atendimento agendado | Pouco comum | Comum (Espanha) |
| Familiar ou procurador | Comum, por regra do INSS | Comum e regulado |
| Visita em casa | Rara em banco | Rara (só a Índia obriga, para 70 anos ou mais) |

**Nenhuma fonte mede o efeito dessas práticas sobre a ativação de cartão.** Elas sustentam necessidade e prática do setor, não impacto. Essa honestidade atravessa o resto do estudo.

📄 [`docs/1-descoberta/04-praticas-do-setor.md`](docs/1-descoberta/04-praticas-do-setor.md)

<img src="docs/img/anim/cap-04.svg" alt="Capítulo 4 de 11, ato II, contexto e métrica" width="100%">

## 4. Para quem

**Pergunta:** quem passa pelo problema?

| Persona | Papel | Onde trava |
|---|---|---|
| **Dona Cida**, pensionista do INSS | Principal. Cartão do benefício | Primeiro desbloqueio presencial, sem app quando não tem conta, instrução contraditória |
| **Seu Valdir**, cliente de empréstimo | Comparação. Cartão múltiplo ou consignado | Acesso ao app e telefone; às vezes nem pediu o cartão |
| **Márcia**, filha que cuida da conta do pai | Secundária | Só o titular é atendido; biometria e procuração |
| Júlia, cliente digital | Anti-persona | Não trava; quer cartão virtual |

O estudo compara **dois cartões**, porque a regra de desbloqueio muda conforme o tipo. Os nomes são fictícios, e cada característica tem a sua fonte; o que não tem está marcado como hipótese.

📄 [`docs/1-descoberta/05-persona.md`](docs/1-descoberta/05-persona.md)

<img src="docs/img/anim/cap-05.svg" alt="Capítulo 5 de 11, ato II, contexto e métrica" width="100%">

## 5. Como medir

**Pergunta:** o que é "dar certo", e qual é o ponto de partida?

**Métrica principal: primeiro uso em até 30 dias**, só entre os cartões de quem pediu o cartão. Isso protege contra empurrar cartão para quem não quer, o que é prática abusiva (Súmula 532 do STJ).

Sem dados do banco, a linha de base é **simulada** (10.000 cartões enviados por mês), construída para reproduzir o que as fontes reais mostram. O documento confere a verossimilhança em quatro pontos: a mistura de barreiras difere até 3 pontos da Google Play, o peso do benefício fica entre as fontes reais, e a ordem de grandeza do "cartão emitido e não usado" bate com o Banco Central (41,3% dos cartões de crédito emitidos estão ativos).

| | Total | Benefício | Empréstimo |
|---|---|---|---|
| Primeiro uso em 30 dias | **63,2%** (faixa de 57% a 69%) | 67,0% | 61,9% |
| Acerto do canal na primeira tentativa | 51,7% | 63,3% | 47,5% |

<img src="docs/img/anim/linha-de-base.svg" alt="Linha de base simulada: 7.590 enviados a quem quer, 7.265 entregues, 5.841 desbloqueados e 4.799 com primeiro uso; 2.791 parados" width="100%">

📄 [`docs/1-descoberta/06-metricas.md`](docs/1-descoberta/06-metricas.md) · script: [`scripts/simular_baseline.py`](scripts/simular_baseline.py)

<img src="docs/img/anim/cap-06.svg" alt="Capítulo 6 de 11, ato III, a resposta" width="100%">

## 6. O que fazer primeiro

**Pergunta:** entre nove soluções candidatas, qual vem antes?

Prioridade pelo método **RICE** (alcance × impacto × confiança ÷ esforço), separada por tipo de cartão, com o alcance tirado da linha de base simulada. Depois de uma revisão com referências externas, a régua passou a separar efeito medido de lógica do estudo, porque **quase não há evidência independente do efeito** de uma solução sobre a ativação.

| | 1º | 2º | 3º |
|---|---|---|---|
| Cartão do benefício | Instrução no envelope (3.062) | Preparação da ida à loja (1.692) | Aviso de envio e entrega (1.608) |
| Cartão do empréstimo | Aviso de envio e entrega (4.464) | Instrução no envelope (4.281) | Cartão na tela inicial (2.790) |

A regra única fica no meio da lista, mas é a base de todas as peças: sem ela, cada canal continua dizendo uma coisa.

<img src="docs/img/anim/rice-emprestimo.svg" alt="Prioridade RICE no cartão do empréstimo: aviso de envio e entrega em primeiro, instrução no envelope em segundo" width="100%">

📄 [`docs/2-solucao/00-priorizacao.md`](docs/2-solucao/00-priorizacao.md)

<img src="docs/img/anim/cap-07.svg" alt="Capítulo 7 de 11, ato III, a resposta" width="100%">

## 7. A solução

**Pergunta:** o que, exatamente, o banco passa a dizer e fazer?

Quatro peças, da regra para o detalhe:

| Peça | O que define | Documento |
|---|---|---|
| **Regra única** | Qual canal desbloqueia cada tipo de cartão, o que levar e o plano B. Empréstimo: app ou telefone. Benefício: loja, com hora marcada. Todos os canais leem a mesma tabela | [`01-regra-unica.md`](docs/2-solucao/01-regra-unica.md) |
| **Jornada futura** | O caminho do dia 0 ao dia 30 para cada persona, com o mapa do que o cliente vê e do que o banco faz por trás | [`02-jornada-futura.md`](docs/2-solucao/02-jornada-futura.md) |
| **Textos ao cliente** | SMS (sem acento, até 160 caracteres), WhatsApp, push, carta e roteiro do vídeo, com as mesmas frases em todo lugar | [`03-textos-ao-cliente.md`](docs/2-solucao/03-textos-ao-cliente.md) |
| **Especificação** | Histórias e critérios de aceite (Dado, Quando, Então) dos avisos, da carta e do vídeo | [`04-especificacao-avisos-carta-video.md`](docs/2-solucao/04-especificacao-avisos-carta-video.md) |

<img src="docs/img/anim/regra-unica.svg" alt="Antes: quatro canais para um desbloqueio. Depois: uma tabela por tipo de cartão, lida por todos os canais" width="100%">

**Regras que valem em tudo:** o telefone é sempre o do tipo de cartão do cliente; toda instrução traz o plano B; "não pedi este cartão" aparece em todo aviso até o desbloqueio; nenhuma mensagem leva senha, saldo ou número completo do cartão.

<img src="docs/img/anim/cap-08.svg" alt="Capítulo 8 de 11, ato III, a resposta" width="100%">

## 8. A marca

**Pergunta:** como o banco fictício se parece, e por que isso importa para o estudo?

Um protótipo com a marca de um banco real, ou parecido com ela, poderia ser usado para enganar clientes. Por isso nasceu o **Ágil**: nome, símbolo, paleta e tom próprios. O símbolo é um raio, feito de duas formas encaixadas; a paleta é verde-profundo e menta; a voz é "rápida por dentro, calma por fora". O livro tem 26 lâminas, da capa às aplicações.

![Colagem do livro de marca](docs/3-marca/laminas/02.jpg)

A composição e a paleta seguem uma referência de livro de marca indicada pelo dono do estudo (projeto Kollab, no Behance). O símbolo, o logotipo, os textos e as peças são próprios, e as fotos vêm do Unsplash, com créditos.

📄 [`docs/3-marca/livro-de-marca.md`](docs/3-marca/livro-de-marca.md) · [créditos das imagens](docs/3-marca/creditos-imagens.md)

<img src="docs/img/anim/cap-09.svg" alt="Capítulo 9 de 11, ato III, a resposta" width="100%">

## 9. O produto

**Pergunta:** como o cliente usa a solução no app?

Em três passos, cada um com o seu documento:

1. **Design system.** Tokens e 15 componentes (botões, campos, casas de dígito, teclado, cartão, avisos), com as cores de erro e de atenção que a marca não tinha, e regras de acessibilidade. [`design-system.md`](docs/4-design-system/design-system.md)
2. **Wireframes.** 18 telas em 7 fluxos, em cinza, para validar a ordem e os textos antes do visual. [`01-wireframes.md`](docs/5-prototipo/01-wireframes.md)
3. **Alta definição.** As mesmas telas com a marca, navegáveis, para os dois cartões, com áudio em cada tela. [`02-alta-definicao.md`](docs/5-prototipo/02-alta-definicao.md)

![Fluxo de desbloqueio no protótipo](docs/img/prototipo/fluxo-2-desbloqueio.png)

**Simplificado para a terceira idade:** o final do cartão e a senha ganharam quatro casas de um dígito, com teclado grande na própria tela; a senha é digitada uma vez só; o CPF saiu do app. O desbloqueio caiu de **31 para 12 toques**.

**Usabilidade sem teste com pessoas.** O estudo não testa com pessoas reais. Em vez de fingir um resultado, fez duas coisas:
- Uma [análise automática](docs/5-prototipo/03-usabilidade.md) de 14 telas: alvos de toque, tamanho do texto, rolagem, contraste e um modelo de alcance do polegar.
- Uma [análise por hipóteses](docs/5-prototipo/04-usabilidade-por-hipoteses.md), que cruza cada tela com as avaliações reais e aponta o que o protótipo **não cobre**.

![Mapa de alcance do polegar](docs/img/usabilidade/mapa-emprestimo.png)

**O que a análise por hipóteses achou:** os dois pontos mais citados nos dados reais, o acesso ao app (45%) e o telefone que não resolve (38% das avaliações de desbloqueio), ficam fora do que foi desenhado. O estudo diz isso com todas as letras.

<img src="docs/img/anim/cap-10.svg" alt="Capítulo 10 de 11, ato III, a resposta" width="100%">

## 10. O que chega ao cliente

**Pergunta:** e o que ele recebe em casa e no celular?

Duas peças físicas vêm juntas, o **envelope** e a **carta**, e as mensagens chegam ao celular. Cada peça tem uma função própria, e todas dizem a mesma coisa que o app: o mesmo telefone, o mesmo plano B, as mesmas palavras. Abaixo, cada uma é mostrada nos dois cartões (os botões alternam sozinhos entre benefício e empréstimo) e explicada em um fluxograma.

### A carta

<img src="docs/img/anim/carta-vitrine.svg" alt="A carta, frente e verso, nos dois cartões: a frente traz três passos e o telefone; o verso traz a senha, o aviso de segurança e o que levar ou o código do app" width="100%">

Uma folha, frente e verso, que responde às dúvidas que o cliente tem ao abrir o envelope. A frente fica só com a ação (três passos e o telefone do cartão dele); o verso guarda a senha, o aviso de segurança e o que levar.

<img src="docs/img/anim/carta-fluxo.svg" alt="Para que serve a carta: saudação com o primeiro nome, três passos numerados, telefone do tipo de cartão, plano B, não pedi com cancelamento sem cobrança e o verso com senha e segurança, até o cartão pronto para o primeiro uso" width="100%">

### O envelope

<img src="docs/img/anim/envelope-vitrine.svg" alt="O envelope fechado, com a frente discreta que não cita o cartão, e aberto, com a aba e o forro no padrão do raio repetindo a instrução e o telefone" width="100%">

A frente é discreta e **não cita o cartão**, porque anunciar o conteúdo facilita furto de correspondência. A instrução vai por dentro, no padrão do raio da marca: se a carta se perder, o envelope ainda diz o que fazer.

<img src="docs/img/anim/envelope-fluxo.svg" alt="Para que serve o envelope: viaja com a frente discreta, o cliente o abre e a aba e o forro repetem a instrução e o telefone; se a carta se perdeu, a instrução continua no envelope, e, se não, envelope e carta dizem a mesma coisa" width="100%">

### O que mais chega

| Momento | Cartão do benefício | Cartão do empréstimo |
|---|---|---|
| Envio | WhatsApp e SMS | Push, WhatsApp e SMS |
| Entrega | WhatsApp com vídeo e SMS | Push, WhatsApp com vídeo e SMS |
| Dia 7 | WhatsApp e SMS | Push, WhatsApp e SMS |
| Apoio | "Hora marcada" | "O app não abre" |
| Não pedi | WhatsApp e SMS | WhatsApp e SMS |

Há ainda o **roteiro do vídeo de 1 minuto**, em cinco quadros por tipo de cartão, enviado na entrega. É roteiro, e não vídeo gravado. As regras de envio valem para tudo: nenhuma mensagem entre 20h e 8h, no máximo um lembrete por semana até o dia 30, e nenhuma peça leva senha, saldo ou número completo do cartão. Quem não pediu o cartão não recebe carta, lembrete nem vídeo.

📄 [`docs/6-pecas/pecas-e-mensagens.md`](docs/6-pecas/pecas-e-mensagens.md) · [página das peças, com tudo em tamanho real](https://marcosvpantoja.github.io/ativacao-cartao/6-pecas/index.html)

<img src="docs/img/anim/cap-11.svg" alt="Capítulo 11 de 11, ato IV, a prova" width="100%">

## 11. Quanto vale e como provar

**Pergunta:** vale investir, e como saber se funciona?

**O valor.** Um cartão parado rende zero, e a emissão e o envio já foram pagos. Um cartão de crédito ativo rende de R$ 104 a R$ 209 por ano de intercâmbio, e de R$ 212 a R$ 317 com anuidade. O de débito, de R$ 16 a R$ 31. Os cálculos usam o intercâmbio de 1,71% do crédito (Banco Central) e de 50% a 100% do gasto médio por cartão ativo (Abecs e Banco Central).

### O impacto financeiro em detalhe

Esta é a conta completa, passo a passo. Tudo é **receita bruta e teto** (supõe cartões com função crédito), para uma escala simulada de **10.000 cartões enviados por mês**; em outro volume, os valores mudam na mesma proporção.

<img src="docs/img/anim/conta-financeira.svg" alt="A conta: 7.590 cartões por mês, 4.799 com primeiro uso, 2.791 parados, 33.492 por ano, multiplicados por R$ 104 a 317 por cartão ativo, dão R$ 3,5 a 10,6 milhões por ano" width="100%">

**1. O tamanho do problema.** Em um ano, 33.492 cartões enviados a quem quer não chegam ao primeiro uso em 30 dias (36,8%). Metade deles (17.088) é de quem tentou desbloquear e não conseguiu, e é onde a solução age. Outros 12.504 desbloquearam e não usaram, e 3.900 nem receberam o cartão. Esses últimos não são problema de desbloqueio e a solução não os recupera.

<img src="docs/img/anim/parados-por-ano.svg" alt="Onde ficam os 33.492 cartões parados em um ano: 17.088 tentaram e não desbloquearam, 12.504 desbloquearam e não usaram, 3.900 não receberam" width="100%">

**2. O valor de cada cartão.** A receita por cartão ativo vem de médias nacionais: gasto anual de R$ 12.214 no crédito, intercâmbio de 1,71%, 50% a 100% do gasto médio e anuidade de R$ 8,99 por mês.

| Cartão | Receita bruta por cartão ativo, por ano |
|---|---|
| Crédito, só intercâmbio | R$ 104 a R$ 209 |
| Crédito, com anuidade | R$ 212 a R$ 317 |
| Débito | R$ 16 a R$ 31 |

**3. O que a solução recupera.** Cada ponto percentual de primeiro uso são 911 cartões por ano, ou R$ 95 a 290 mil.

| Cenário | Ganho | Cartões a mais por ano | Receita bruta por ano | Parte do problema |
|---|---|---|---|---|
| Cauteloso | +2 pontos | 1.822 | R$ 189 a 578 mil | 5% |
| **Médio** | **+4 pontos** | **3.644** | **R$ 379 mil a 1,16 milhão** | **11%** |
| Otimista | +6 pontos | 5.466 | R$ 568 mil a 1,73 milhão | 16% |

<img src="docs/img/anim/receita-cenarios.svg" alt="O problema inteiro vale R$ 3,5 a 10,6 milhões por ano; os cenários recuperam de R$ 0,19 a 1,73 milhão" width="100%">

Mesmo no cenário otimista, a solução recupera menos de um sexto do problema: ela ataca o desbloqueio e o caminho até ele, não a entrega nem o uso depois do desbloqueio. Se só metade dos cartões fosse de crédito, o cenário médio cairia para R$ 219 a 634 mil por ano.

**4. O atendimento.** Os mesmos cartões geram 60.576 contatos humanos por ano (1,05 por cartão ativado, e 1,50 no cartão do benefício). Cada R$ 1 de custo por contato vale R$ 60,6 mil por ano. **O custo por contato é desconhecido**, então esse ganho não entra em reais.

**O que não está na conta:** custo de emissão e envio, custo por contato, custo da própria solução, margem e a parcela real de cartões de crédito. Sem eles, não há retorno nem prazo de retorno; a lista dos dados a pedir ao banco está no material completo.

📄 [`docs/1-descoberta/07-estimativa-financeira.md`](docs/1-descoberta/07-estimativa-financeira.md): a conta completa, a sensibilidade ao tipo de cartão e ao mix, os limites e os dados que faltam · script: [`scripts/estimar_impacto.py`](scripts/estimar_impacto.py)

**A prova.** O [plano de experimento](docs/7-proposta/plano-de-experimento.md) divide cartões novos ao acaso em dois grupos e mede o primeiro uso em 30 dias. As metas são três hipóteses, cada uma com a sua referência pública:

| Cenário | Ganho | Primeiro uso | Cartões a mais por ano | Referência |
|---|---|---|---|---|
| Cauteloso | +2 pontos | 65,2% | 1.822 | Mensagem de ativação na etiqueta do cartão (fornecedor) |
| Médio | +4 pontos | 67,2% | 3.644 | Avisos por e-mail, push e SMS no ICICI Bank (Mastercard) |
| Otimista | +6 pontos | 69,2% | 5.466 | Soma dos dois, sem referência de que somam |

<img src="docs/img/anim/experimento.svg" alt="Desenho do experimento: cartões novos sorteados entre controle e pacote novo, 30 dias de janela, primeiro uso e decisão de seguir ou parar" width="100%">

Três meses de piloto detectam ganhos de 4 pontos ou mais; o cenário cauteloso pediria cerca de 2,5 meses só de envio. O plano traz proteções (as reclamações de cartão não solicitado não podem subir), a regra de decisão combinada antes e uma segunda fase para separar o efeito de cada parte.

📄 [`docs/7-proposta/proposta-de-uma-pagina.pdf`](docs/7-proposta/proposta-de-uma-pagina.pdf) · [`docs/7-proposta/plano-de-experimento.md`](docs/7-proposta/plano-de-experimento.md)

---

## O que o estudo não sabe

- **Sem dados internos.** O volume de contatos, a taxa real de ativação e o custo por atendimento são desconhecidos.
- **Linha de base simulada.** O nível de 63,2% depende das suposições e se move entre 57% e 69%.
- **Nenhum teste com pessoas**, e nenhum será feito neste estudo. Não se afirma que o app é fácil para a terceira idade, só que foi desenhado para isso e que os riscos conhecidos estão listados.
- **Metas são hipóteses.** Nenhuma referência mediu este pacote.
- **Não foi especificado:** regra e telefones, bastidores (atendente, agenda das lojas) e procurador. Os dados reais indicam que o telefone é a maior barreira de hoje, então este é o ponto mais frágil do desenho.
- **Fontes de imprensa.** Os números públicos vêm de imprensa e agregadores, não de relatórios oficiais.
- **A receita é um teto.** Supõe cartão de crédito e médias nacionais.

## Como o estudo foi feito

**O histórico do Git é o estudo, etapa por etapa.** Cada commit é uma etapa do projeto e tem uma tag, de `etapa-01-enquadramento` a `etapa-35-verificador-das-figuras`, na ordem em que o estudo foi feito. Seis marcos agrupam as etapas em versões (`v0.1-descoberta`, `v0.2-solucao`, `v0.3-marca`, `v0.4-prototipo`, `v0.5-pecas`, `v0.6-proposta-e-experimento`) e a `v1.0` é o estudo completo. Veja a lista em [Tags](https://github.com/marcosvpantoja/ativacao-cartao/tags) e as versões em [Releases](https://github.com/marcosvpantoja/ativacao-cartao/releases).

O raciocínio, passo a passo, está na [`linha-do-tempo.md`](docs/linha-do-tempo.md), e cada decisão, com o antes, o depois, o motivo e a fonte, em [`evolucao.md`](docs/evolucao.md). Elas mostram também os desvios: as versões da marca que foram recusadas, os erros achados na conferência e o que foi decidido não fazer.

## Páginas publicadas

Cada página tem o seu próprio endereço, sem página de entrada.

| Página | Endereço |
|---|---|
| Protótipo do app | https://marcosvpantoja.github.io/ativacao-cartao/5-prototipo/index.html |
| Wireframes | https://marcosvpantoja.github.io/ativacao-cartao/5-prototipo/wireframes.html |
| Livro de marca | https://marcosvpantoja.github.io/ativacao-cartao/3-marca/index.html |
| Abertura animada | https://marcosvpantoja.github.io/ativacao-cartao/3-marca/abertura.html |
| Design system | https://marcosvpantoja.github.io/ativacao-cartao/4-design-system/index.html |
| Peças físicas e mensagens | https://marcosvpantoja.github.io/ativacao-cartao/6-pecas/index.html |
| Proposta de uma página (PDF) | https://marcosvpantoja.github.io/ativacao-cartao/7-proposta/proposta-de-uma-pagina.pdf |

## Estrutura do repositório

```
docs/
  1-descoberta/         enquadramento, evidências, relatos, dados, práticas do setor, personas, métricas e estimativa financeira
  2-solucao/            priorização, regra única, jornada futura, textos e especificação
  3-marca/              livro de marca do Ágil (26 lâminas), abertura, fontes e fotos
  4-design-system/      tokens e componentes (agil.css) e a página do design system
  5-prototipo/          protótipo navegável, wireframes e as duas análises de usabilidade
  6-pecas/              carta, envelope, mensagens e roteiro do vídeo
  7-proposta/           proposta de uma página (PDF) e plano de experimento
  img/                  gráficos, prints e imagens dos documentos
  img/anim/             figuras animadas do README (SVG), geradas por scripts/gerar_animacoes.py
  linha-do-tempo.md     o raciocínio, passo a passo
  evolucao.md           as decisões, com antes e depois
scripts/                geradores das páginas, dos gráficos e das figuras animadas, a simulação e o conferidor de links
data/sintetico/         linha de base simulada
```

**Figuras animadas:** `pip install fonttools pillow` e `python3 scripts/gerar_animacoes.py` recriam os SVG de `docs/img/anim/`, e `python3 scripts/conferir_figuras.py` mede cada texto no Chrome e acusa o que cruza, encosta ou sai das caixas. As vitrines da carta e do envelope usam os recortes de `docs/img/pecas/recortes/`, feitos por `python3 scripts/recortar_pecas.py` (precisa do Google Chrome).

**Para rodar localmente:** `python3 scripts/servir.py` e abrir, por exemplo, `http://localhost:8765/5-prototipo/index.html`. **Para conferir os links:** `python3 scripts/conferir_links.py`.

## Créditos

- Referência de composição do livro de marca: [Kollab, no Behance](https://www.behance.net/gallery/253620959/Kollab-Brand-Identity-Branding). Nenhuma imagem, logotipo ou texto dele foi copiado.
- Fotos: Unsplash, com licença livre; autores em [`creditos-imagens.md`](docs/3-marca/creditos-imagens.md).
- Fontes tipográficas: Archivo e Poppins, licença SIL Open Font License.
