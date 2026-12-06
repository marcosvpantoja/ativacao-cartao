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

## Resultado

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

![RICE por solução, cartão do benefício](../img/rice-beneficio.svg)

![RICE por solução, cartão do empréstimo](../img/rice-emprestimo.svg)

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

O protótipo (etapa 4) cobriria a primeira entrega: envelope e aviso por mensagem, a tela inicial do app com o cartão e a preparação da ida à loja, com a regra única por trás de todos.

## Limites

- **Alcance simulado.** Vem da linha de base da etapa 1, ancorada nas pesquisas, mas não é volume real.
- **Impacto, confiança e esforço são julgamento.** O motivo de cada nota está na tabela, para ser contestado.
- **O alcance de S9 é suposição.** A simulação não modela terceiros; a proporção vem de 4 em 38 reclamações.
- **O RICE não soma soluções.** Duas soluções que atacam o mesmo cartão não somam o ganho. O efeito combinado fica para o plano de experimento.
