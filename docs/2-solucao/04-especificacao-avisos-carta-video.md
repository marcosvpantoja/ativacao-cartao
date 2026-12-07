# Solução 4: especificação dos avisos, da carta e do vídeo

Versão 1, de 06/12/2026. Escopo escolhido pelo dono do estudo: só o bloco de comunicação. As partes de regra e telefones, app e bastidores (atendente, agenda, procurador) ficam para uma próxima versão. Cada item tem uma **história** (quem precisa, o quê, por quê) e **critérios de aceite** (como testar), no formato Dado, Quando, Então.

Os textos exatos estão em [`03-textos-ao-cliente.md`](03-textos-ao-cliente.md). A regra de qual canal vale para cada cartão está em [`01-regra-unica.md`](01-regra-unica.md). O banco é o Banco Ágil, fictício.

```mermaid
flowchart LR
    R[("Regra única")] --> A1["A1 Aviso de envio"]
    R --> A2["A2 Aviso de entrega"]
    R --> A3["A3 Lembrete do dia 7"]
    R --> A4["A4 Não pedi este cartão"]
    R --> A5["A5 Carta do envelope"]
    R --> A6["A6 Vídeo do WhatsApp"]
    A1 --> M(["Primeiro uso<br/>em 30 dias"])
    A2 --> M
    A3 --> M
    A5 --> M
    A6 --> M
    A4 -. "proteção" .-> G(["Reclamações de cartão<br/>não solicitado não sobem"])
```

| Item | O que entrega | Aparece no protótipo? | Solução do RICE | Indicador |
|---|---|---|---|---|
| A1 | Aviso de envio | Sim | S4 | Primeiro uso em 30 dias |
| A2 | Aviso de entrega | Sim | S4 | Dias até o desbloqueio |
| A3 | Lembrete do dia 7 | Sim | S4 | Desbloqueio em 7 a 30 dias |
| A4 | "Não pedi este cartão" | Sim | S4 | Reclamações de cartão não solicitado |
| A5 | Carta do envelope | Sim, como peça | S2 | Acerto do primeiro canal |
| A6 | Vídeo do WhatsApp | Sim, como peça | S4 | Desbloqueio após a entrega |

## A1. Aviso de envio

**História.** Como Dona Cida, quero saber que meu cartão foi enviado e o que vai acontecer quando ele chegar, para não ser pega de surpresa nem ir à loja sem saber o que levar.

**Critérios de aceite**
- **Dado** que o cartão foi emitido para um cliente que o pediu, **quando** ele sai para entrega, **então** o cliente recebe um aviso em até 1 hora, por WhatsApp e SMS, e também por push se tiver o app.
- **Dado** o aviso, **quando** ele é aberto, **então** traz o primeiro nome, o prazo de entrega, o canal de desbloqueio **daquele tipo de cartão** e o telefone **daquele tipo de cartão**.
- **Dado** que o cliente não tem WhatsApp, **quando** o aviso é enviado, **então** o SMS leva o mesmo conteúdo em até 160 caracteres, sem acentos.
- **Dado** que o cadastro não tem o primeiro nome, **quando** o aviso é enviado, **então** começa com "Olá", sem nome.

## A2. Aviso de entrega

**História.** Como Seu Valdir, quero ser avisado quando o cartão chegar e ser levado direto ao próximo passo, para não deixar o cartão parado na gaveta.

**Critérios de aceite**
- **Dado** que o cartão consta como entregue, **quando** a confirmação chega ao banco, **então** o cliente recebe o aviso de entrega em até 2 horas.
- **Dado** o cartão do empréstimo e um cliente com app, **quando** ele abre o aviso, **então** o botão principal abre o app já na tela inicial com o cartão.
- **Dado** o cartão do benefício, **quando** o cliente abre o aviso, **então** o botão principal é "Marcar hora" e o telefone do benefício aparece em destaque.
- **Dado** que o cliente já desbloqueou o cartão antes da entrega ser confirmada, **quando** o aviso seria enviado, **então** ele não é enviado.

## A3. Lembrete do dia 7

**História.** Como cliente que ainda não desbloqueou o cartão, quero um lembrete simples e com o plano B, para retomar sem me sentir cobrado.

**Critérios de aceite**
- **Dado** um cartão entregue e ainda bloqueado, **quando** passam 7 dias da entrega, **então** o cliente recebe um lembrete.
- **Dado** o lembrete, **quando** ele é enviado, **então** repete o canal principal e o plano B daquele cartão.
- **Dado** que o cliente desbloqueia entre a entrega e o dia 7, **quando** o dia 7 chega, **então** nenhum lembrete é enviado.
- **Dado** o cartão ainda bloqueado no dia 14 e no dia 21, **quando** esses dias chegam, **então** o cliente recebe no máximo mais um lembrete por semana, até o dia 30, e nada depois disso.

## A4. "Não pedi este cartão"

**História.** Como cliente que não pediu o cartão, quero cancelá-lo com um toque e ter certeza de que não vou pagar nada, para não ficar com uma cobrança que não escolhi.

**Critérios de aceite**
- **Dado** o aviso de envio, **quando** o cliente toca em "Não pedi" (ou liga para o telefone do cartão e diz isso), **então** o cartão é cancelado e o cliente recebe a confirmação com os quatro últimos números do cartão e a frase "Nenhuma cobrança será feita".
- **Dado** um cartão cancelado por "Não pedi", **quando** ele é contado na métrica principal, **então** sai do denominador, porque a métrica só conta cartões de quem quer o cartão.
- **Dado** o cancelamento, **quando** o cliente reclama depois, **então** o registro mostra a data e o canal em que ele disse que não pediu.
- **Dado** um cartão cancelado, **quando** o cartão físico ainda chega, **então** a carta e os avisos não são enviados.

## A5. Carta do envelope

**História.** Como Dona Cida, quero que a carta dentro do envelope me diga em poucas palavras o que fazer com este cartão, para não depender de lembrar o que o banco falou ao telefone.

**Critérios de aceite**
- **Dado** o envelope do cartão do benefício, **quando** o cliente abre a carta, **então** a frente mostra a saudação com o primeiro nome, 3 passos numerados, o telefone do benefício em destaque, o plano B em uma frase e "Não pediu este cartão?".
- **Dado** o envelope do cartão do empréstimo, **quando** o cliente abre a carta, **então** a frente mostra os mesmos blocos, com o app como primeiro passo e o telefone do empréstimo em destaque. O verso traz o QR Code do app.
- **Dado** qualquer carta, **quando** ela é impressa, **então** os passos e o telefone usam letra de pelo menos 14 pontos, sem serifa, e a cursiva só aparece na saudação.
- **Dado** um cliente sem conta digital, **quando** a carta é gerada, **então** não traz QR Code do app.
- **Dado** uma mudança na regra única, **quando** a carta é gerada depois dela, **então** usa a versão nova da regra, sem texto escrito à mão na carta.

## A6. Vídeo do WhatsApp

**História.** Como cliente que lê com dificuldade, quero ver e ouvir em um minuto como desbloquear o meu cartão, para fazer sem pedir ajuda.

**Critérios de aceite**
- **Dado** o aviso de entrega no WhatsApp, **quando** ele é enviado, **então** inclui o vídeo do tipo de cartão do cliente, com cerca de 1 minuto.
- **Dado** o vídeo, **quando** ele é reproduzido, **então** tem legenda em letra grande, narração calma e termina com o telefone do cartão na tela.
- **Dado** o vídeo, **quando** ele é reproduzido, **então** nunca mostra nem lê senha, saldo ou número completo de cartão.
- **Dado** um cliente sem WhatsApp, **quando** o aviso é enviado por SMS, **então** o SMS leva o telefone do cartão no lugar do vídeo.

## Regras que valem para todos os itens

| Regra | Como testar |
|---|---|
| Sempre o telefone do tipo de cartão do cliente | Amostra de 20 mensagens por tipo de cartão: nenhuma traz o telefone do outro tipo |
| Sempre o plano B | Toda mensagem de instrução traz o canal principal e o plano B |
| Só cartões de quem pediu | Nenhum aviso de "chegou" para cartão cancelado por "Não pedi" |
| Horário | Nenhuma mensagem entre 20h e 8h |
| Sem dado sensível | Nenhuma mensagem leva senha, saldo ou número completo do cartão |
| Registro | Cada mensagem enviada fica registrada com data, canal e se foi aberta |

## Como medir

| Indicador | O que mostra | Linha de base simulada |
|---|---|---|
| Aberturas e toques no botão principal | Se o aviso gerou ação | Sem linha de base: precisa de dados reais |
| Dias até o desbloqueio | Se a comunicação acelera | Ainda não estimado |
| Acerto do primeiro canal | Se o cliente foi ao canal certo | 51,7% no geral; 63,3% no benefício e 47,5% no empréstimo |
| Reclamações de cartão não solicitado | A proteção | 5,2% dos cartões enviados a quem não quer |
| Primeiro uso em 30 dias | A métrica principal | 63,2% |

Nenhuma referência externa mediu o efeito de cada peça isolada. A referência mais próxima é o banco indiano ICICI, em que e-mail, push e lembretes por SMS levaram a ativação no mês da emissão de 3,6% para 7,6%, com os canais juntos.

## Fora desta versão, por decisão do dono do estudo

O estudo não vai especificar o restante. O protótipo cobre o app; regra e telefones, bastidores e procurador ficam como fase seguinte e como riscos declarados em [`04-usabilidade-por-hipoteses.md`](../5-prototipo/04-usabilidade-por-hipoteses.md).


- Regra única e telefones: o que cada telefone faz, validação de CPF e cartão, e a tabela lida por todos os canais.
- App: tela inicial, desbloqueio, motivo do bloqueio e botão Ouvir.
- Bastidores: consulta do atendente, agenda das lojas e cadastro de procurador.

## Limites

- **Critérios não testados.** São propostas; prazos como "1 hora" e "2 horas" são ilustrativos.
- **Mensagens de WhatsApp com botões** exigem modelos aprovados pela Meta, com regras e custo por conversa.
- **O cadastro de telefone pode estar desatualizado**, e o aviso só chega a quem tem número correto.
- **Frequência dos lembretes** precisa de teste: pode irritar quem decidiu não desbloquear.
