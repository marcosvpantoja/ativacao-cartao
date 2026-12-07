# Pesquisa 3: dados públicos sobre o processo de cartões

Levantamento de 05/12/2026 em três fontes: avaliações da Google Play, avaliações da App Store e reclamações do Reclame Aqui. Os gráficos usam Mermaid e aparecem no GitHub e na pré-visualização do VS Code.

## Como ler: o funil até o recorte

Cada fonte é afunilada da base inteira até o recorte do estudo, o caminho até o primeiro uso do cartão. Toda seção diz em que etapa do funil está.

| Etapa | O que entra |
|---|---|
| 1. Base | Tudo o que foi coletado na fonte |
| 2. Negativas | Avaliações de 1 ou 2 estrelas. No Reclame Aqui, toda reclamação já é negativa |
| 3. Sobre cartão | Texto que cita "cartão", "cartões" ou "fatura", ou produto de cartão no Reclame Aqui |
| 4. Caminho até o primeiro uso | Dentro de cartão: desbloqueio ou ativação, recebimento ou entrega, senha do cartão, cartão que não aparece ou não é reconhecido no app, ou acesso ao app citado como impedimento para usar o cartão |
| 5. Desbloqueio | Dentro do caminho: cita desbloquear ou ativar o cartão |

## Resumo: as três fontes lado a lado

| Fonte | Base | Negativas | Sobre cartão | Caminho até o primeiro uso | Desbloqueio |
|---|---|---|---|---|---|
| Google Play | 40.000 | 19.121 | 570 | 165 | 35 |
| App Store | 524 | 457 | 14 | 2 | 0 |
| Reclame Aqui (amostra lida) | 185 de bloqueio ou desbloqueio | 185 | 38 lidas | 13 | 4 |

**Lido em proporções:**
- **Google Play:** de cada 100 avaliações negativas, **3 são sobre cartão**. De cada 100 negativas sobre cartão, **29 são sobre o caminho até o primeiro uso**. De cada 100 sobre o caminho, **21 citam o desbloqueio**.
- **App Store:** de cada 100 negativas, 3 são sobre cartão. Entre elas, o caminho até o uso aparece em 2 de 14, e o desbloqueio em nenhuma.
- **Reclame Aqui:** de cada 100 reclamações com produto informado, **8 são sobre cartão**. Entre as 38 reclamações lidas da categoria de bloqueio ou desbloqueio, **13 (34%) são sobre o caminho até usar o cartão**, e 4 sobre o desbloqueio em si.

**Leitura.** Nas três fontes, o cartão é uma fatia pequena das queixas, e o caminho até o primeiro uso é cerca de um terço dessa fatia. Dentro do caminho, o desbloqueio em si é minoria. O que mais aparece é **acesso ao app** e **recebimento do cartão**, os passos que vêm antes do desbloqueio.

## 1. Google Play

**Base:** as 40.000 avaliações mais recentes em português, de 11/01/2024 a 04/12/2026. Nota geral do app na loja: 4,56, com 467.100 notas.

### 1.1 Funil

![Funil da Google Play: 19.121 negativas, 570 sobre cartão, 165 sobre o caminho até o primeiro uso, 35 sobre desbloqueio](../img/funil-google-play.svg)

| Etapa | Negativas | % da etapa anterior | Todas as notas | % da etapa anterior |
|---|---|---|---|---|
| Base | 19.121 de 40.000 | 48% | 40.000 | |
| Sobre cartão | 570 | 3,0% | 911 | 2,3% |
| Caminho até o primeiro uso | 165 | 29% | 222 | 24% |
| Desbloqueio | 35 | 21% | 51 | 23% |

A coluna "todas as notas" existe porque parte do público dá 5 estrelas e reclama (seção 1.5). Nesse recorte, cerca de um quarto das avaliações do caminho tem nota alta.

### 1.2 O que compõe o caminho até o primeiro uso

**Caminho dos dados:** 19.121 negativas → 570 sobre cartão → **165 sobre o caminho até o primeiro uso**. Uma avaliação pode citar mais de um passo.

![Passos citados nas 165 avaliações: acesso ao app 74, recebimento 44, desbloqueio 35, cartão não aparece 24, senha 11](../img/caminho-composicao.svg)

| Passo | Negativas | % das 165 | Todas as notas |
|---|---|---|---|
| Acesso ao app para usar o cartão | 74 | 45% | 84 |
| Recebimento ou entrega | 44 | 27% | 64 |
| Desbloqueio ou ativação | 35 | 21% | 51 |
| Cartão não aparece ou não é reconhecido no app | 24 | 15% | 33 |
| Senha do cartão | 11 | 7% | 15 |

**Leitura.** Quase metade das queixas do caminho (45%) fala de não conseguir entrar no app para usar o cartão. O recebimento vem em seguida (27%). O desbloqueio é o terceiro passo mais citado (21%).

### 1.3 Todos os temas de quem fala de cartão

**Caminho dos dados:** 40.000 avaliações → **911 sobre cartão**, todas as notas. Mostra o que mais pesa dentro de cartão, inclusive o que está fora do recorte (limite, fatura, pedido de cartão). Uma avaliação pode entrar em mais de um tema.

```mermaid
xychart-beta horizontal
    title "Temas nas avaliações sobre cartão (Google Play, n = 911)"
    x-axis ["Pedido, emissão ou 2ª via", "Atendimento ou canal", "Acesso ao app", "Limite", "Fatura", "Consignado ou benefício", "Bloqueado ou recusado", "Desbloqueio do cartão", "Não chegou ou entrega", "Virtual ou aproximação", "Não aparece no app"]
    y-axis "Avaliações" 0 --> 180
    bar [174, 163, 137, 117, 96, 94, 79, 49, 38, 26, 19]
```

| Tema | Avaliações | Com 1 ou 2 estrelas | % negativas | Dentro do recorte? |
|---|---|---|---|---|
| Pedido, emissão ou 2ª via | 174 | 109 | 63% | Não (pedir o cartão vem antes de recebê-lo) |
| Atendimento ou canal | 163 | 129 | 79% | Em parte (canal de apoio ao desbloqueio) |
| Acesso ao app (senha, selfie, cadastro) | 137 | 111 | 81% | Sim, quando impede usar o cartão |
| Limite | 117 | 76 | 65% | Não |
| Fatura | 96 | 75 | 78% | Não |
| Consignado ou benefício | 94 | 64 | 68% | Em parte |
| Bloqueado ou recusado | 79 | 56 | 71% | Não (bloqueio por política) |
| Desbloqueio do cartão | 49 | 34 | 69% | Sim |
| Não chegou ou entrega | 38 | 29 | 76% | Sim |
| Virtual, carteira digital ou aproximação | 26 | 20 | 77% | Não |
| Não aparece no app | 19 | 14 | 74% | Sim |

Os temas desta tabela usam palavras-chave mais amplas que as do funil. Por isso os números diferem dos da seção 1.2.

### 1.4 O que impede o desbloqueio

**Caminho dos dados:** 40.000 → 911 sobre cartão → 222 no caminho até o primeiro uso → **50 que citam "desbloquear" junto de "cartão"**, todas as notas, lidas uma a uma. O funil conta 51 porque inclui também "ativar o cartão". Uma avaliação pode citar mais de uma barreira.

```mermaid
xychart-beta horizontal
    title "Barreiras citadas nas avaliações de desbloqueio (Google Play, n = 50)"
    x-axis ["Telefone ou atendimento", "Acesso ao app", "Loja não resolve", "Cartão não reconhecido", "Cartão não pedido ou recebido", "Dados do cartão recusados", "Senha do cartão bloqueada", "Só diz que não consegue"]
    y-axis "Avaliações" 0 --> 22
    bar [19, 7, 5, 4, 3, 2, 2, 20]
```

| Barreira | Avaliações | % das 50 | Exemplo (texto original) |
|---|---|---|---|
| Telefone ou atendimento não resolve | 19 | 38% | "os numeros de telefone ficam pedindo o cpf repetidamente ate finalizar a ligacao sem resolver o problema" (20/06/2026) |
| Acesso ao app | 7 | 14% | "Faz mais de 1 mês que e não consegui entrar no app pra desbloquear o cartão" (11/09/2024) |
| Loja não resolve ou manda para o app | 5 | 10% | "Os procedimentos informados são imprecisos para o cartão benefício. Mandam pra loja, mas a loja não pode desbloquear o cartão" (09/08/2024) |
| Cartão não reconhecido ou bloqueio anterior | 4 | 8% | "fica aparecendo que eu já tenho cartão quando entro em meu cartão fala que não tenho cartão" (30/03/2024) |
| Cartão não pedido ou não recebido | 3 | 6% | "fica me mandando mensagem pra eu baixar o aplicativo e desbloquear o cartão, como se eu estivesse recebido o cartão" (16/05/2025) |
| Dados do cartão recusados no fluxo | 2 | 4% | "coloquei os números certos do terceiro bloco para desbloquear o cartão e diz que está errado" (13/09/2025) |
| Senha do cartão bloqueada | 2 | 4% | "quero desbloquear senha do cartão por excesso de tentativa não consigo" (07/11/2024) |
| Só diz que não consegue, sem a causa | 20 | 40% | "não consigo desbloquear meu cartão" (11/06/2025) |

Outros relatos que somam à leitura:
- "não consigo instalar o app no meu celular aqui na onde moro não tem caixa eletrônico preciso desbloquear o cartão" (20/12/2025).
- "Não consigo fazer a biometria facial preciso desbloquear o cartão fazer a senha [...] Não tem agencia na minha cidade" (29/07/2024).
- "devia ter um contato pra desbloquear o cartão sem precisar de aplicativo" (01/08/2024).

**Leitura.** Das 30 avaliações que dizem a causa, só 2 apontam erro na própria tela de desbloqueio. As demais apontam o canal de apoio (19) e o acesso ao app (7).

### 1.5 Satisfação: o que existe no lugar do NPS

**Caminho dos dados:** 40.000 → **911 sobre cartão**, distribuição de notas. Não há NPS público do processo de cartões. O banco divulga só um NPS geral de 78.

```mermaid
xychart-beta
    title "Notas das avaliações sobre cartão (Google Play, % de 911)"
    x-axis ["1 estrela", "2 estrelas", "3 estrelas", "4 estrelas", "5 estrelas"]
    y-axis "% das avaliações" 0 --> 60
    bar [53, 9, 7, 5, 26]
```

| Nota | Sobre cartão (n = 911) | Todas da amostra (n = 40.000) |
|---|---|---|
| 1 estrela | 484 (53%) | 17.290 (43%) |
| 2 estrelas | 86 (9%) | 1.831 (5%) |
| 3 estrelas | 60 (7%) | 1.409 (4%) |
| 4 estrelas | 46 (5%) | 1.569 (4%) |
| 5 estrelas | 235 (26%) | 17.901 (45%) |
| Média | **2,41** | 3,02 |

**Leitura.** Quem fala de cartão dá notas piores que a média: 63% de 1 ou 2 estrelas, contra 48% na amostra toda.

**Cuidado com as estrelas.** 20 das 235 avaliações de 5 estrelas sobre cartão são reclamações. Entre as 50 de desbloqueio, 13 têm 5 estrelas, quase todas pedindo ajuda ("Quero desbloquear meu cartão"). Parte do público usa a loja como canal de atendimento, não como nota. Isso reforça a hipótese de pouca familiaridade digital e faz das estrelas um substituto fraco do NPS.

### 1.6 Evolução no tempo

**Caminho dos dados:** avaliações de cada ano → sobre cartão → citam desbloqueio, todas as notas.

```mermaid
xychart-beta
    title "Avaliações sobre cartão, % do total do ano (Google Play)"
    x-axis ["2024", "2025", "2026 (até 04/12)"]
    y-axis "% das avaliações do ano" 0 --> 6
    bar [4.0, 1.3, 4.8]
```

| Ano | Avaliações | Sobre cartão | % | Citam desbloqueio | Por mil avaliações |
|---|---|---|---|---|---|
| 2024 | 9.955 | 399 | 4,0% | 30 | 3,0 |
| 2025 | 26.739 | 352 | 1,3% | 17 | 0,6 |
| 2026 (até 04/12) | 3.306 | 160 | 4,8% | 2 | 0,6 |

**Leitura.**
- Cartão ganhou peso em 2026: 4,8% das avaliações, a maior parcela da série.
- Os relatos de desbloqueio caíram de 3,0 para 0,6 por mil avaliações depois de 2024. O fluxo pode ter melhorado, mas em 2026 são só 2 casos, pouco para afirmar.
- 2025 tem um pico de volume em março (8.933) e abril (6.087), provavelmente um pedido de avaliação dentro do app, que dilui as porcentagens do ano.

## 2. App Store

**Base:** 524 avaliações (as mais recentes e as mais úteis do feed público da Apple). Nota geral do app na loja: 4,28, com 27.357 notas. A amostra é pequena demais para gráficos.

### 2.1 Funil

| Etapa | Negativas | % da etapa anterior | Todas as notas | % da etapa anterior |
|---|---|---|---|---|
| Base | 457 de 524 | 87% | 524 | |
| Sobre cartão | 14 | 3,1% | 23 | 4,4% |
| Caminho até o primeiro uso | 2 | 14% | 4 | 17% |
| Desbloqueio | 0 | | 0 | |

O caminho até o primeiro uso foi contado por leitura manual das 23 avaliações sobre cartão:
- "perdi o cartão há 4 meses e até não me entregaram um novo" (1 estrela, entrega).
- "fui lá pegar meu cartão [...] estou bloqueada no app" (1 estrela, retirada e acesso).
- "estou sem acesso ao meu app, não consegui as faturas e nem os cartão chegou" (5 estrelas, entrega e acesso).
- "só aparece na aba de cartões se tiver com função crédito ativa" (3 estrelas, cartão ausente no app).

### 2.2 Temas de quem fala de cartão

**Caminho dos dados:** 524 → **23 sobre cartão**, todas as notas, nota média 2,43.

| Tema | Avaliações |
|---|---|
| Querem ter um cartão ou outro tipo (crédito, débito, virtual) | 7 |
| Aproximação ou carteira digital | 4 |
| Caminho até o primeiro uso | 4 |
| Cartão não funciona, limite ou cobrança | 4 |
| Fatura ou pagamento | 2 |
| Citam "cartão" ou "fatura" em outro sentido (falso positivo) | 2 |

**Leitura.** O público de iPhone pede mais recursos (cartão virtual, aproximação) e reclama menos do caminho até o uso. É coerente com um público mais digital que o do INSS.

## 3. Reclame Aqui

Coleta em 05/12/2026 num navegador visível, com a verificação anti-robô resolvida manualmente pelo dono do estudo. No Reclame Aqui, toda reclamação já é negativa, então o funil começa em "sobre cartão".

### 3.1 Reputação nos últimos seis meses (01/06 a 30/11/2026)

**Caminho dos dados:** base inteira da empresa, sem recorte.

| Indicador | Valor |
|---|---|
| Reclamações recebidas | 21.893 |
| Respondidas | 96,6% |
| Resolvidas | 88,3% |
| Voltariam a fazer negócio | 72% |
| Nota média do consumidor | 7,44 |
| Tempo médio de resposta | 5 dias e 15 horas |
| Aguardando resposta | 741 |
| Reputação e ranking | "Ótima"; 20º lugar em bancos tradicionais e digitais |

### 3.2 Funil, parte A: o peso do cartão (até três anos)

**Caminho dos dados:** seção "principais problemas" da empresa, que soma até três anos. Cada reclamação recebe um produto e um problema, escolhidos pelo consumidor.

| Etapa | Reclamações | % da etapa anterior |
|---|---|---|
| Base: reclamações com produto informado | 70.849 | |
| Sobre cartão (produtos: crédito 4.352, débito 755, múltiplo 454) | 5.561 | 7,8% |
| Caminho até o primeiro uso (problemas: bloqueio ou desbloqueio de cartão 137, demora na entrega do cartão 29) | 166 | 3,0% (aproximado) |

O último passo é aproximado: o site não cruza produto com problema, e os dois problemas podem vir marcados com outro produto.

O problema mais citado do caminho nem é de cartão: é o acesso à conta.

```mermaid
xychart-beta horizontal
    title "Problemas ligados a cartão e acesso (Reclame Aqui, até 3 anos)"
    x-axis ["Não consigo acessar minha conta", "Cancelamento ou bloqueio", "Atraso na entrega", "Não recebi", "Limite", "Problema com senha", "Acesso ao internet banking", "Problema com o cartão", "Bloqueio ou desbloqueio de cartão", "Atraso na fatura", "Demora na entrega do cartão"]
    y-axis "Reclamações" 0 --> 900
    bar [890, 797, 446, 388, 303, 279, 188, 167, 137, 61, 29]
```

| Problema | Reclamações | Dentro do recorte? |
|---|---|---|
| Não consigo acessar minha conta | 890 | Sim, quando impede usar o cartão |
| Cancelamento ou bloqueio | 797 | Não (inclui cancelamento de outros produtos) |
| Atraso na entrega | 446 | Em parte (não separa cartão de outros produtos) |
| Não recebi | 388 | Em parte |
| Limite | 303 | Não |
| Problema com senha (236 + 43) | 279 | Sim, quando impede usar o cartão |
| Problema de acesso ao internet banking | 188 | Sim, quando impede usar o cartão |
| Problema com o cartão | 167 | Em parte |
| Bloqueio ou desbloqueio de cartão | 137 | Sim |
| Atraso na fatura | 61 | Não |
| Demora na entrega do cartão | 29 | Sim |

**Leitura.** O acesso à conta (890) gera mais de seis vezes as reclamações de bloqueio ou desbloqueio de cartão (137). Somados, acesso, senha e internet banking passam de 1.350. É o mesmo padrão das lojas de apps: a barreira mais citada vem antes do cartão.

### 3.3 Funil, parte B: leitura de 38 reclamações

**Caminho dos dados:** filtro "Bloqueio-desbloqueio de cartão", com 185 reclamações ativas → **38 mais recentes lidas** (abril a dezembro de 2026), com o texto do consumidor e a resposta do banco.

| Etapa | Reclamações | % da etapa anterior |
|---|---|---|
| Categoria "Bloqueio-desbloqueio de cartão" (ativas) | 185 | |
| Lidas | 38 | 21% |
| Caminho até usar o cartão | 13 | 34% |
| Desbloqueio do cartão | 4 | 31% |

```mermaid
xychart-beta horizontal
    title "Do que tratam as reclamações de bloqueio ou desbloqueio (n = 38)"
    x-axis ["Bloqueio de conta ou saldo", "Função crédito ou limite bloqueados", "Cartão novo ou 2ª via", "Cartão do benefício do INSS", "App fora do ar ou sem acesso", "Terceiro ou procurador recusado", "Canal empurra para outro"]
    y-axis "Reclamações" 0 --> 14
    bar [13, 7, 5, 4, 4, 3, 2]
```

| Tema principal | Reclamações | Dentro do recorte? | O que mostra |
|---|---|---|---|
| Bloqueio de conta ou saldo por segurança | 13 | Não | O consumidor escolhe a categoria de cartão para bloqueios que são da conta |
| Função crédito ou limite bloqueados por política | 7 | Não | Atraso em empréstimo, revisão de limite ou margem consignável |
| Cartão novo ou 2ª via (desbloqueio, entrega) | 5 | Sim | Crédito parado até a nova via chegar; "não consigo desbloquear pois não tenho o físico" |
| Cartão do benefício do INSS | 4 | 2 sim | Desbloqueio só presencial; cartão sem app para quem não tem conta. As outras 2 tratam do benefício, não do cartão |
| App fora do ar ou sem acesso | 4 | Sim | "já desinstalei e reinstalei o app, mas não consigo acesso a conta" |
| Terceiro ou procurador recusado | 3 | Não | Filhos e procuradores de idosos não conseguem resolver pelo titular |
| Canal que empurra para outro | 2 | Sim | "falaram que eu tenho que procurar uma [loja] ou ligar" |

Os 13 do caminho: cartão novo ou 2ª via (5), app sem acesso (4), cartão do benefício (2) e canal (2). Os 4 de desbloqueio: segunda via que exige desbloqueio pelo app, cartão do benefício sem o físico, cartão do benefício com desbloqueio recusado na loja e novo cartão enviado para desbloqueio que não chegou.

Três padrões cortam os temas:
- **O motivo do bloqueio não é explicado** em 7 de 38 ("sem aviso e sem justificativa", "os atendentes nao explicam o motivo do bloqueio"). A resposta pública do banco costuma dar o motivo (senha errada, atraso, revisão de limite), mas só depois da reclamação.
- **Terceiros tentando resolver pelo titular** aparecem em 4 de 38 (filha, procuradora de pai acamado, mãe com o benefício do filho). A resposta do banco é padrão: só o titular é atendido, e a procuração exige cadastro e biometria do procurador.
- **Público do INSS e do consignado** aparece em 10 de 38.

**Satisfação de quem avaliou o atendimento.** 13 das 38 têm avaliação final. 10 não voltariam a fazer negócio, e a nota do atendimento foi 0 em 9 delas. Média: 1,1 de 10. Só 1 das 38 está como "Resolvido".

### 3.4 O banco dá instruções diferentes para o mesmo desbloqueio

**Caminho dos dados:** documentos do banco e respostas públicas nas 38 reclamações lidas, no recorte do desbloqueio.

![Quatro instruções oficiais: telefone, app, app ou loja, só loja](../img/instrucoes-desbloqueio.svg)

| Fonte | Data | Cartão | Canal de desbloqueio indicado |
|---|---|---|---|
| Cartilha do cartão consignado e de benefício consignado | sem data | Consignado | **Telefone** 0800.730.0003 |
| Resposta no Reclame Aqui | 05/2026 | 2ª via | **App**: "toda segunda via de cartão exige desbloqueio inicial através do aplicativo Agibank, acessando a seção 'Cartões'" |
| Resposta no Reclame Aqui | 09/2026 | Cartão benefício consignado do INSS | **App ou loja**: "pode ser realizado de duas formas" |
| Resposta no Reclame Aqui | 10/2026 | Cartão magnético do benefício do INSS | **Só loja**: "o primeiro desbloqueio não pode ser realizado de forma remota ou digital" |
| Relato de cliente no Reclame Aqui | 09/2026 | Cartão de crédito consignado de benefício, sem conta | **Sem app**: "este cartão nao tem app, apenas para os clientes do Banco que possuem conta corrente" |

**Leitura.** São quatro instruções diferentes (telefone, app, app ou loja, só loja), conforme o tipo de cartão e a fonte. Para quem tem o cartão do benefício sem conta no banco, o app nem é opção. Parte da regra tem motivo de segurança (biometria presencial no primeiro acesso do benefício), mas o cliente não tem como saber, antes de sair de casa, qual regra vale para o cartão dele.

## Método e limites

- **Coleta.** Google Play: biblioteca `google-play-scraper`. App Store: feed público da Apple. Reclame Aqui: navegador visível, com pausas entre páginas.
- **Filtros por palavra-chave.** "Sobre cartão" = "cartão", "cartões" ou "fatura". O caminho até o primeiro uso e o desbloqueio usam padrões de texto descritos na tabela do início. Há leitura manual das 50 avaliações de desbloqueio da Google Play, das 23 de cartão da App Store e das 38 reclamações do Reclame Aqui.
- **Os números do funil e dos temas diferem um pouco** porque os temas usam palavras-chave mais amplas. Os dois estão rotulados.
- **Avaliação e reclamação não são amostra da base de clientes.** Quem escreve é quem se motivou. Os números mostram proporções entre quem se manifestou, não a frequência entre os clientes.
- **Viés de iPhone na App Store**, onde o público do INSS é menor.
- **Reclame Aqui:** a categoria é escolhida pelo consumidor e mistura problemas, por isso a amostra foi reclassificada. São 38 de 185, as mais recentes, não uma amostra aleatória. Os totais de "principais problemas" somam até três anos e não batem com as 21.893 dos seis meses.
- **Nenhum dado pessoal foi guardado.** Os trechos citados são públicos e aparecem sem nome de consumidor ou atendente.
