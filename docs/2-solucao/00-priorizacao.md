# Etapa 2: solução e priorização

Situação em 06/12/2026. Primeira versão da priorização, aberta à revisão. Os números de alcance vêm da linha de base simulada da etapa 1; impacto, confiança e esforço são julgamentos declarados, cada um com o motivo.

## Como a priorização foi feita

**Método: RICE**, escolhido pelo dono do estudo. Pontuação = alcance × impacto × confiança ÷ esforço.

| Fator | O que mede neste estudo | De onde vem |
|---|---|---|
| Alcance | Cartões por mês que passam pelo problema que a solução ataca | Linha de base simulada (10.000 cartões enviados por mês, `data/sintetico/baseline.csv`), só cartões enviados a quem quer o cartão |
| Impacto | Quanto a solução muda o resultado para quem é alcançado: 3 (enorme), 2 (alto), 1 (médio), 0,5 (baixo), 0,25 (mínimo) | Julgamento, com o motivo em cada linha |
| Confiança | Força da evidência de que o problema existe e de que a solução o ataca: 100%, 80% ou 50% | Pesquisas 1 a 3 |
| Esforço | Pessoas-mês para entregar, estimativa sem dados do banco | Julgamento, declarado como hipótese |

**Como ler a nota de impacto.** O impacto responde a uma pergunta: *para um cartão alcançado pela solução, quanto ela aumenta a chance de chegar ao primeiro uso?* Não é uma porcentagem medida, é uma escala de cinco degraus, a mesma do RICE original:

| Nota | Leitura | Exemplo neste estudo |
|---|---|---|
| 3 | Resolve o problema para quase todos os alcançados | Nenhuma solução recebeu 3: nenhuma resolve sozinha |
| 2 | Resolve para boa parte dos alcançados | Regra única: quem errou o canal passa a receber a instrução certa em qualquer canal |
| 1 | Ajuda, mas o cliente ainda pode travar depois | Aviso de envio e entrega: o cartão chega e a instrução vem junto, mas o desbloqueio ainda pode falhar |
| 0,5 | Ajuda pouco, ou só uma parte dos alcançados | Cartão na tela inicial, para o benefício: metade não tem app e o primeiro desbloqueio é na loja |
| 0,25 | Efeito mínimo | |

**Exemplo de conta**, regra única (S1) no cartão do empréstimo: 2.808 cartões alcançados × impacto 2 × confiança 80% ÷ esforço de 2 pessoas-mês = **2.246**. Lê-se como "cartões por mês com ganho relevante, ajustados pela incerteza, por pessoa-mês de trabalho". O número só serve para comparar soluções entre si.

**Rankings separados por tipo de cartão**, também por decisão do dono do estudo. O cartão do benefício tem 20% do volume e mais contatos por cartão (1,50); o cartão do empréstimo tem 80% do volume e o pior acerto de canal (47,5%). Uma lista única deixaria o benefício sempre para trás, só pelo volume.

**O que o RICE não captura aqui:** a dependência entre soluções e a vulnerabilidade do público. As duas entram na leitura do resultado, não na conta.

## Soluções candidatas

| # | Solução | Frente | Problema que ataca |
|---|---|---|---|
| S1 | **Regra única de desbloqueio por tipo de cartão**: uma tabela só, usada pelo app, pela central, pela loja e pelo envelope | Regra única | Quatro instruções oficiais diferentes; o cliente erra o primeiro canal |
| S2 | **Instrução no envelope por tipo de cartão**: qual canal desbloqueia, o que levar, a alternativa para quem não pode ir à loja | Regra única | O cliente não sabe, antes de sair de casa, qual regra vale |
| S3 | **Consulta do atendente pelo CPF**: tipo de cartão, regra de desbloqueio, situação e motivo de bloqueio na mesma tela | Regra única | "Os atendentes cada hora fala uma coisa" |
| S4 | **Aviso de envio e entrega** por SMS ou WhatsApp, com rastreio e a instrução de desbloqueio | Caminho guiado | Recebimento é 27% das queixas do caminho |
| S5 | **Cartão visível na tela inicial do app**, com o aviso "cartão a desbloquear" e o desbloqueio em um toque | Caminho guiado | Cartão que não aparece no app (15% das queixas do caminho); tela inicial que só mostra crédito |
| S6 | **Desbloqueio por telefone que funciona quando o app falha**, com a validação de segurança que o banco já usa | Caminho guiado | Acesso ao app é a maior barreira (45% do caminho), e o telefone também falha |
| S7 | **Preparação da ida à loja**: o que levar, a loja mais próxima e a confirmação de que ela resolve aquele cartão | Caminho guiado | Idas à loja sem solução ("6 idades [idas]") |
| S8 | **Situação do cartão com motivo e próximo passo**, no lugar de só "bloqueado" | Motivo do bloqueio | Motivo descoberto só depois de reclamar (7 de 38 reclamações) |
| S9 | **Caminho formal para familiar ou procurador**, válido em todos os canais | Familiar e procurador | Terceiro recusado (4 de 38 reclamações) |

Fora da lista: mudar a biometria presencial do benefício e consertar o login do app. As duas ficaram fora do escopo na etapa 0.

**Mapa das soluções:** cada frente e as soluções que a atendem. A regra única é a base das soluções de instrução.

```mermaid
flowchart LR
    F1["Regra única"] --> S1["S1 Regra única<br/>por tipo de cartão"]
    F1 --> S2["S2 Instrução<br/>no envelope"]
    F1 --> S3["S3 Consulta<br/>do atendente"]
    F2["Caminho guiado"] --> S4["S4 Aviso de envio<br/>e entrega"]
    F2 --> S5["S5 Cartão na<br/>tela inicial"]
    F2 --> S6["S6 Telefone quando<br/>o app falha"]
    F2 --> S7["S7 Preparação da<br/>ida à loja"]
    F3["Motivo do bloqueio"] --> S8["S8 Situação<br/>com motivo"]
    F4["Familiar e procurador"] --> S9["S9 Caminho formal<br/>de representante"]
    S1 -. "pré-requisito" .-> S2
    S1 -. "pré-requisito" .-> S3
    S1 -. "pré-requisito" .-> S4
    S1 -. "pré-requisito" .-> S7
```

## Alcance: quantos cartões passam por cada problema

Cartões por mês na linha de base simulada, entre os enviados a quem quer o cartão (2.010 do benefício e 5.580 do empréstimo).

| # | Quem é alcançado | Benefício | Empréstimo |
|---|---|---|---|
| S1 | Tentaram desbloquear e erraram o primeiro canal | 702 | 2.808 |
| S2 | Tentaram desbloquear | 1.914 | 5.351 |
| S3 | Tiveram ao menos um contato humano | 1.744 | 2.559 |
| S4 | Todos os enviados a quem quer o cartão | 2.010 | 5.580 |
| S5 | Têm o app | 1.016 | 5.580 |
| S6 | Travaram no acesso ao app | 360 | 1.975 |
| S7 | Foram à loja ao menos uma vez | 1.692 | 1.228 |
| S8 | Travaram em senha, bloqueio por política ou cartão que não aparece | 252 | 975 |
| S9 | Precisam de terceiro: 10,5% dos que tentaram, pela proporção nas reclamações (suposição) | 201 | 562 |

## Pontuação

| # | Impacto benefício | Impacto empréstimo | Confiança | Esforço | Motivo |
|---|---|---|---|---|---|
| S1 | 2 | 2 | 80% | 2 | Ataca o erro de canal na origem. As quatro instruções estão documentadas (pesquisa 3, seção 3.4) |
| S2 | 2 | 1 | 50% | 0,5 | Para o benefício, metade não tem app e o papel é o canal principal. O que vem hoje no envelope é desconhecido, por isso confiança baixa |
| S3 | 2 | 2 | 80% | 3 | Corrige a instrução onde ela mais se perde. Exige integração com sistemas de atendimento |
| S4 | 1 | 1 | 80% | 2 | Ataca o recebimento e antecipa a instrução, mas não resolve o desbloqueio sozinho |
| S5 | 0,5 | 1 | 80% | 1 | Para o empréstimo, 85% começam pelo app. Para o benefício, ajuda pouco: metade não tem app e o primeiro desbloqueio é presencial |
| S6 | 0,5 | 2 | 50% | 3 | Para o empréstimo, contorna a maior barreira. Para o benefício, o primeiro desbloqueio é presencial por regra. Só uma reclamação descreve o telefone falhando |
| S7 | 1 | 1 | 80% | 0,5 | Evita a ida sem solução. Conteúdo, não sistema |
| S8 | 1 | 1 | 80% | 2 | Troca a reclamação por uma explicação, mas alcança poucos cartões |
| S9 | 2 | 1 | 50% | 5 | Sem ele, a Márcia não consegue agir. Envolve regra jurídica e de segurança |

## Resultado da primeira versão

Substituído pela revisão com referências externas, mais abaixo.

| Posição | Cartão do benefício | RICE | Cartão do empréstimo | RICE |
|---|---|---|---|---|
| 1 | S2 Instrução no envelope | 3.828 | S2 Instrução no envelope | 5.351 |
| 2 | S7 Preparação da ida à loja | 2.707 | S5 Cartão visível na tela inicial | 4.464 |
| 3 | S3 Consulta do atendente | 930 | S1 Regra única | 2.246 |
| 4 | S4 Aviso de envio e entrega | 804 | S4 Aviso de envio e entrega | 2.232 |
| 5 | S1 Regra única | 562 | S7 Preparação da ida à loja | 1.965 |
| 6 | S5 Cartão visível na tela inicial | 406 | S3 Consulta do atendente | 1.365 |
| 7 | S8 Situação com motivo | 101 | S6 Telefone quando o app falha | 658 |
| 8 | S9 Familiar ou procurador | 40 | S8 Situação com motivo | 390 |
| 9 | S6 Telefone quando o app falha | 30 | S9 Familiar ou procurador | 56 |

## Leitura

**Onde as listas coincidem.** A instrução no envelope (S2) lidera nos dois cartões, e o aviso de envio e entrega (S4) fica em quarto nos dois. São soluções de comunicação, baratas, que chegam a todo mundo.

**Onde divergem.** O cartão do benefício pede a preparação da ida à loja (S7, 2º lugar) e a consulta do atendente (S3, 3º): o caminho dele passa pela loja. O cartão do empréstimo pede o cartão visível no app (S5, 2º): o caminho dele passa pelo app. As personas já apontavam isso; o RICE confirma.

**Três ressalvas antes de aceitar a ordem:**
1. **A regra única (S1) é pré-requisito, não opção.** O envelope, a loja e o atendente só dão a instrução certa se a regra for uma só. No benefício ela aparece em 5º, mas tem de vir antes de S2, S3 e S7.
2. **O RICE favorece o barato e incerto.** O envelope lidera por esforço 0,5, com confiança de 50%. Com esforço 1, ele cai para 2º no benefício (1.914, atrás de S7). É a solução que mais precisa de teste antes de investir.
3. **O telefone (S6) só fica em último no benefício por regra de segurança.** Para o empréstimo ele é 7º. Se a confiança subir para 80% com mais evidência, a pontuação vai a 1.053 e continua em 7º, mas fica a pouco mais de 300 pontos da consulta do atendente.

## Proposta de pacote (a validar)

| Ordem | O quê | Por quê |
|---|---|---|
| Base | S1 Regra única por tipo de cartão | Pré-requisito das soluções de instrução |
| Primeira entrega, os dois cartões | S2 Envelope + S4 Aviso de envio e entrega | Lideram as duas listas e chegam a todos |
| Primeira entrega, benefício | S7 Preparação da ida à loja | 2º no benefício, conteúdo de baixo esforço |
| Primeira entrega, empréstimo | S5 Cartão visível na tela inicial | 2º no empréstimo |
| Segunda entrega | S3 Consulta do atendente | Alto impacto, esforço maior |
| Depois | S6, S8, S9 | Menor alcance ou esforço alto; reavaliar com dados do experimento |

O protótipo (etapa 4) cobre os dois tipos de cartão (decisão do dono do estudo, 06/12/2026). O conteúdo depende do pacote aprovado; na proposta atual, seria o envelope e o aviso por mensagem, a tela inicial do app com o cartão e a preparação da ida à loja, com a regra única por trás de todos.

## Decisões de 06/12/2026, às 18:29

| Decisão | Escolha do dono do estudo | O que muda neste documento |
|---|---|---|
| Primeira entrega | Jornada completa enxuta: uma versão mínima de cada frente | O pacote proposto acima fica substituído. O RICE define a profundidade de cada frente |
| Nota de impacto | Ancorar em referências externas públicas | As notas serão revistas com as referências encontradas, com antes e depois |
| Envelope | Buscar evidência do que vem hoje no envelope antes de decidir | Resolvido na revisão abaixo: confiança sobe para 80%, impacto cai |
| Argumento central | Receita do cartão | A proposta mostrará a receita de um cartão ativo contra a de um cartão parado, sem relaxar a proteção contra cartão não solicitado |

## Revisão do RICE com referências externas (06/12/2026, 18:35)

Três pesquisas públicas sustentaram a revisão: efeito medido de soluções parecidas em outros bancos, conteúdo atual da correspondência do cartão e receita por cartão ativo no Brasil.

**Achado geral:** quase não há evidência independente do efeito de uma solução sobre a ativação de cartão. A maior parte dos números vem de fornecedores. Por isso a régua passou a separar o que é efeito medido do que é lógica do estudo.

### Régua nova

| Fator | Nota | Quando se aplica |
|---|---|---|
| Impacto | 2 | Referência que mede o mesmo mecanismo mostra +4 pontos ou mais na ativação, ou 15% ou mais numa métrica de resolução; ou, sem referência, a solução remove a causa direta da barreira dos alcançados |
| Impacto | 1 | Referência mostra +1 a +3 pontos; ou a solução ajuda sem remover a causa |
| Impacto | 0,5 | Ajuda só parte dos alcançados |
| Confiança | 100% | Problema documentado e efeito medido por fonte independente. Nenhuma solução chegou aqui |
| Confiança | 80% | Problema documentado e efeito medido por fornecedor, rede ou consultoria, no mesmo mecanismo |
| Confiança | 50% | Problema documentado, mas sem referência de efeito, ou só com análogo de outro mecanismo |

Referência de outro mecanismo não conta. Exemplo: agendamento que reduz faltas na agência não mede ida sem solução.

### Antes e depois, por solução

| # | Solução | Impacto (benefício / empréstimo) | Confiança | Referência que sustenta | Força |
|---|---|---|---|---|---|
| S1 | Regra única | 2 / 2 → **2 / 2** | 80% → **50%** | Nenhuma de efeito. Só percepção: 80% dos respondentes do setor citam canais desconexos (Talkdesk 2024). O problema ficou ainda mais documentado: as fontes oficiais citam três conjuntos de telefones de desbloqueio | Problema forte, efeito sem referência |
| S2 | Instrução no envelope | 2 / 1 → **1 / 0,5** | 50% → **80%** | Piloto com mensagem de ativação na etiqueta do cartão: +1 a 3% de ativação (Entrust, fornecedor). A FAQ oficial (2022) diz que a correspondência traz um QR Code para o app: serve a quem tem conta digital, não a quem não tem | Fornecedor, mesmo mecanismo |
| S3 | Consulta do atendente | 2 / 2 → **2 / 2** | 80% → **80%** | Apoio em tempo real ao atendente: +15 a 25% de resolução no primeiro contato (McKinsey) | Consultoria |
| S4 | Aviso de envio e entrega | 1 / 1 → **2 / 2** | 80% → **80%** | ICICI Bank: e-mail, push e SMS para quem não ativou levaram a ativação no mês de 3,6% para 7,6% (Mastercard, 2025) | Rede, mesmo mecanismo, canais não isolados |
| S5 | Cartão na tela inicial | 0,5 / 1 → **0,5 / 1** | 80% → **50%** | Nenhum número isolado. Contraponto forte: 53,9% dos idosos já ficaram sem atendimento porque era só por app (Procon-SP, set/2026, 812 pessoas) | Barreira forte, efeito sem referência |
| S6 | Telefone quando o app falha | 0,5 / 2 → **0,5 / 2** | 50% → **50%** | Nenhuma de efeito. O mesmo dado do Procon-SP sustenta a barreira | Sem referência |
| S7 | Preparação da ida à loja | 1 / 1 → **1 / 1** | 80% → **50%** | Só análogo de outro mecanismo: agendamento reduz faltas em 70% (Verint, fornecedor) | Análogo |
| S8 | Situação com motivo | 1 / 1 → **1 / 1** | 80% → **50%** | Só análogo: alertas de transação reduziram ligações em 30% (FIS) | Análogo |
| S9 | Familiar ou procurador | 2 / 1 → **2 / 1** | 50% → **50%** | Necessidade, não efeito: 29,8% dos idosos com dificuldade em apps precisam de ajuda de outra pessoa (Procon-SP, 2026) | Necessidade documentada |

### Ranking revisado

| Posição | Cartão do benefício | RICE | Antes | Cartão do empréstimo | RICE | Antes |
|---|---|---|---|---|---|---|
| 1 | S2 Instrução no envelope | 3.062 | 1º | **S4 Aviso de envio e entrega** | 4.464 | 4º |
| 2 | S7 Preparação da ida à loja | 1.692 | 2º | S2 Instrução no envelope | 4.281 | 1º |
| 3 | **S4 Aviso de envio e entrega** | 1.608 | 4º | S5 Cartão na tela inicial | 2.790 | 2º |
| 4 | S3 Consulta do atendente | 930 | 3º | S1 Regra única | 1.404 | 3º |
| 5 | S1 Regra única | 351 | 5º | S3 Consulta do atendente | 1.365 | 6º |
| 6 | S5 Cartão na tela inicial | 254 | 6º | S7 Preparação da ida à loja | 1.228 | 5º |
| 7 | S8 Situação com motivo | 63 | 7º | S6 Telefone quando o app falha | 658 | 7º |
| 8 | S9 Familiar ou procurador | 40 | 8º | S8 Situação com motivo | 244 | 8º |
| 9 | S6 Telefone quando o app falha | 30 | 9º | S9 Familiar ou procurador | 56 | 9º |

![RICE revisado, cartão do benefício](../img/rice-beneficio.svg)

![RICE revisado, cartão do empréstimo](../img/rice-emprestimo.svg)

**Valor contra esforço, cartão do empréstimo.** Valor = alcance × impacto × confiança, relativo à maior solução. Esforço em pessoas-mês, de 0,5 a 5.

```mermaid
quadrantChart
    title Valor e esforço das soluções, cartão do empréstimo
    x-axis Pouco esforço --> Muito esforço
    y-axis Pouco valor --> Muito valor
    quadrant-1 Projetos grandes
    quadrant-2 Fazer primeiro
    quadrant-3 Rápidos e pequenos
    quadrant-4 Evitar por ora
    S4 Aviso de envio: [0.40, 0.95]
    S3 Consulta do atendente: [0.60, 0.46]
    S1 Regra única: [0.40, 0.31]
    S5 Tela inicial: [0.20, 0.31]
    S2 Envelope: [0.10, 0.24]
    S6 Telefone: [0.60, 0.22]
    S7 Ida à loja: [0.10, 0.07]
    S8 Motivo: [0.40, 0.05]
    S9 Familiar: [0.95, 0.03]
```

### Leitura da revisão

- **O aviso de envio e entrega é a solução mais bem sustentada.** É a única com efeito medido sobre a ativação no mesmo mecanismo (ICICI, de 3,6% para 7,6%). Sobe para 1º no empréstimo e 3º no benefício.
- **O envelope continua no topo do benefício, mas por outro motivo.** A confiança subiu, porque a FAQ oficial mostra que a correspondência fala com quem tem app. O impacto caiu, porque a única referência mostra ganho pequeno (+1 a 3%). Ele lidera porque é barato e chega a quem não tem app.
- **A regra única perdeu confiança, não importância.** Ninguém mediu o efeito de alinhar canais, mas continua sendo pré-requisito do envelope, do aviso e da loja.
- **Nenhuma nota chegou a 100% de confiança.** Todo o ranking é hipótese a validar em teste, com a ativação medida em 10, 20 e 30 dias.

**A barreira que sustenta o telefone e o papel:**

![Gráfico do Procon-SP: 53,94% dos idosos já deixaram de conseguir contatar uma empresa porque ela trabalhava só por aplicativo](../img/prints/procon-grafico.png)

*Print do relatório do Procon-SP, Pesquisa Pessoa Idosa 2026 (set/2026, 812 pessoas com 60 anos ou mais), página 10.*

### Pesquisa de referência: taxas de mercado

| Dado | Valor | Fonte |
|---|---|---|
| Ativam em até 90 dias, entre os que ativam | 86%; dos que não ativam em 90 dias, só 5% ativam depois | TSYS 2019, citado pela Media Logic (fornecedor) |
| Gasto de quem ativa em até 30 dias | 30% maior | Mesma fonte |
| Cartões de débito ativados | 67% (2018) | PULSE Debit Issuer Study, citado pela G+D |
| Brasileiros com cartão de banco tradicional nunca ativado | 1% (declarado) | Fiserv Insights, jun/2024, 1.216 portadores |

O dado da TSYS reforça a janela de 30 dias da métrica principal: quem não ativa cedo dificilmente ativa depois.

## Argumento de receita: os números públicos

| Item | Valor | Fonte |
|---|---|---|
| Intercâmbio médio do crédito | 1,71% (2º semestre de 2025) | Banco Central, Estatística de Pagamentos de Varejo, 07/04/2026 |
| Teto do intercâmbio no débito | 0,5% | Resolução BCB 246/2022 |
| Gasto anual por cartão de crédito ativo | cerca de R$ 12.214 | Cálculo: R$ 3,1 tri (Abecs, 2025) ÷ 253,8 milhões de cartões ativos (Banco Central) |
| Gasto anual por cartão de débito ativo | cerca de R$ 6.262 | Cálculo: R$ 1,0 tri ÷ 159,7 milhões |
| Anuidade do cartão múltiplo do banco | R$ 8,99 por mês | Tabela de tarifas do banco, dez/2025 |
| Tarifa de emissão do cartão consignado ou de benefício | R$ 19,09 | Mesma tabela |
| Carteira do cartão consignado do banco | R$ 2,36 bilhões, contra R$ 55 milhões do cartão de crédito comum | Prospecto F-1 da Agi Inc. na SEC, dados de 30/09/2025 |

**Receita bruta estimada por cartão ativo, por ano** (cálculo do estudo; a faixa usa de 50% a 100% do gasto médio nacional, porque o público tende a gastar menos):

```mermaid
flowchart LR
    E["Cartão emitido<br/>e enviado"] --> P{"Chega ao<br/>primeiro uso?"}
    P -- "Não" --> Z["R$ 0 de receita<br/>emissão e envio já pagos"]
    P -- "Sim, crédito" --> C["R$ 104 a R$ 209 por ano<br/>de intercâmbio<br/>R$ 212 a R$ 317 com anuidade"]
    P -- "Sim, débito" --> D["R$ 16 a R$ 31 por ano<br/>de intercâmbio"]
```

| Cartão | Intercâmbio | Com anuidade | Cartão emitido e nunca usado |
|---|---|---|---|
| Crédito | R$ 104 a R$ 209 | R$ 212 a R$ 317 | R$ 0 de intercâmbio, e o custo de emissão e envio já foi pago |
| Débito | R$ 16 a R$ 31 | | R$ 0 |

Na linha de base simulada, cada ponto a mais no primeiro uso em 30 dias equivale a cerca de 76 cartões por mês, entre os 7.590 enviados a quem quer o cartão. São cerca de 911 cartões em um ano. Se forem cartões de crédito, dão entre R$ 95 mil (só intercâmbio, gasto pela metade da média) e R$ 290 mil (com anuidade, gasto médio) de receita bruta por ano. A conta é ilustrativa: são cartões simulados, supõe que todos têm função crédito, e a faixa vem de médias nacionais.

**Proteções do argumento:**
- A receita conta só para o cartão **pedido pelo cliente**. Enviar cartão de crédito sem pedido é prática abusiva e gera dano moral mesmo com o cartão bloqueado (Súmula 532 do STJ).
- A meta é o primeiro uso, não emitir mais cartões nem estimular saque do cartão consignado, que é o ponto regulatório mais sensível do produto (teto de juros de 2,46% ao mês para o cartão de crédito consignado e o cartão benefício consignado).
- O banco declara aderir à autorregulação de proteção ao consumidor vulnerável.

## Entregáveis finais (decisão de 06/12/2026)

| Entregável | Formato |
|---|---|
| 1. Protótipo navegável do app, para os dois tipos de cartão | HTML no repositório, publicado pelo GitHub Pages |
| 2. Peças físicas e mensagens: carta e envelope por tipo de cartão, SMS e WhatsApp de envio e entrega | HTML e imagens no repositório |
| 3. Proposta de uma página: problema, solução, receita e plano de teste | Documento no repositório |

Ficam como anexos no repositório: a jornada futura, a especificação, o plano de experimento e a regra única por tipo de cartão. A tela do atendente não vira protótipo; a consulta do atendente fica na especificação.

Tudo usa um banco fictício, sem a marca do Agibank, para não imitar uma empresa real num material público.

## Limites

- **Alcance simulado.** Vem da linha de base da etapa 1, ancorada nas pesquisas, mas não é volume real.
- **Impacto, confiança e esforço são julgamento.** O motivo de cada nota está na tabela, para ser contestado.
- **O alcance de S9 é suposição.** A simulação não modela terceiros; a proporção vem de 4 em 38 reclamações.
- **O RICE não soma soluções.** Duas soluções que atacam o mesmo cartão não somam o ganho. O efeito combinado fica para o plano de experimento.
