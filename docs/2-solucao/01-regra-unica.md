# Solução 1: regra única de desbloqueio por tipo de cartão

Versão 2, de 06/12/2026, com as decisões de desenho validadas pelo dono do estudo. É uma proposta do estudo, desenhada a partir de fontes públicas. A regra real do banco não é conhecida, e os pontos em que esta proposta decide no lugar do banco estão marcados como **decisão de desenho**.

**Para que serve.** Esta tabela é a base de todas as outras peças. A carta do envelope, o SMS e o WhatsApp, a tela do app, a central e a loja passam a dizer a mesma coisa, porque todos leem desta regra. No RICE revisado ela fica no meio da lista (4º no empréstimo, 5º no benefício), mas é pré-requisito do envelope, do aviso de envio e entrega e da preparação da ida à loja.

## 1. Como é hoje: o que cada fonte oficial diz

| Fonte | Data | Cartão | O que manda fazer | Telefone citado |
|---|---|---|---|---|
| FAQ do banco | 2022 | Qualquer | Com conta digital: app, aba Cartões, com o QR Code da correspondência. Demais clientes: telefone ou loja | 3004 2221 e 0800 602 0022 |
| Cartilha do cartão consignado e do consignado de benefício | 2024 | Consignado e consignado de benefício | Ligar | 0800 730 0003 |
| Condições gerais do cartão múltiplo | 2024 | Múltiplo | Central de atendimento, ou app e internet banking com senha ou biometria | "Central" |
| Condições gerais do cartão consignado e de benefício | 2023 | Consignado e consignado de benefício | Igual ao múltiplo | "Central" (rodapé com SAC 0800 730 0999) |
| Resposta no Reclame Aqui | 05/2026 | Segunda via | Só app, aba Cartões | |
| Resposta no Reclame Aqui | 09/2026 | Cartão benefício consignado | App ou loja | |
| Resposta no Reclame Aqui | 10/2026 | Cartão magnético do benefício | Só loja: "o primeiro desbloqueio não pode ser realizado de forma remota ou digital" | |
| Relato de cliente no Reclame Aqui | 09/2026 | Consignado de benefício, sem conta | Sem app: "este cartão nao tem app" | |

Fontes: [FAQ](https://static.agibank.com.br/web_public/site/faq.pdf), [cartilha](https://static.agibank.com.br/web_public/site/CARTILHA+CARTAO+CONSIGNADO+E+BENEFICIO+CONSIGNADO.pdf), [condições do múltiplo](https://static.agibank.com.br/web_public/site/CONDI%C3%87%C3%95ES+GERAIS+DO+CART%C3%83O+M%C3%9ALTIPLO+(D%C3%89BITO+EOU+CR%C3%89DITO).pdf), [condições do consignado](https://static.agibank.com.br/web_public/site/CONDI%C3%87%C3%95ES+GERAIS+DO+CART%C3%83O+CONSIGNADO+E+CART%C3%83O+CONSIGNADO+DE+BENEF%C3%8DCIO+INSS.pdf), respostas e relatos em [`pesquisa/03-dados-de-cartoes.md`](../1-descoberta/03-dados-de-cartoes.md), seção 3.4.

**Duas fontes oficiais lado a lado:**

![Print da FAQ oficial do banco: com conta digital, desbloqueio pelo app com o QR Code da correspondência; demais clientes, telefone ou loja](../img/prints/faq-desbloqueio.png)

*Print da FAQ oficial do banco (PDF público, arquivo de 2022, página 15).*

![Print da cartilha do cartão consignado: desbloqueio ligando para 0800.730.0003](../img/prints/cartilha-desbloqueio.png)

*Print da cartilha do cartão consignado e de benefício consignado (PDF público de 2024, página 4).*

**O que a tabela mostra:**
- O mesmo desbloqueio tem quatro canais indicados (telefone, app, app ou loja, só loja) e três conjuntos de telefones.
- A FAQ separa os clientes por "tem conta digital ou não", as respostas separam por tipo de cartão, e a cartilha não separa nada.
- A correspondência leva um QR Code para o app. Para quem não tem conta digital, que inclui parte do público do benefício, a instrução impressa não serve.
- A senha chega em carta lacrada separada ou é criada no app (condições gerais, cláusulas 1.28 e 1.31). Ou seja, o cliente pode receber duas cartas, e o desbloqueio depende das duas.

## 2. Princípios da regra

1. **O cartão decide o canal, não o atendente.** O canal de desbloqueio sai de dois dados: o tipo de cartão e se o cliente tem conta digital com app ativo.
2. **Uma regra, todos os canais.** Carta, mensagem, app, central e loja leem a mesma tabela. Mudou a regra, mudou em todo lugar no mesmo dia.
3. **Sempre um plano B.** Toda instrução diz o canal principal **e** o que fazer se ele falhar ou se o cliente não puder usá-lo.
4. **Dizer antes de sair de casa.** Se o canal for a loja, o cliente sabe antes o que levar e que aquela loja resolve.
5. **A segurança não muda.** A biometria presencial no primeiro desbloqueio do benefício continua. A regra trabalha dentro dela.
6. **Bloqueio por política não é desbloqueio.** Se o cartão está bloqueado por atraso, senha errada ou dívida cedida, a regra manda explicar o motivo e o próximo passo, não repetir a instrução de desbloqueio.

## 3. A regra proposta

### 3.1 Tabela de decisão

| Tipo de cartão | Conta digital com app? | Canal principal | Plano B | O que levar ou ter em mãos | Senha |
|---|---|---|---|---|---|
| Múltiplo (débito e crédito) | Sim | App, com aviso na tela inicial e QR Code da carta | Telefone de desbloqueio do empréstimo **ou** loja, à escolha | Cartão, CPF e senha do app | Criada no app no próprio desbloqueio |
| Consignado (do empréstimo) | Sim | App, com aviso na tela inicial e QR Code da carta | Telefone de desbloqueio do empréstimo **ou** loja, à escolha | Cartão, CPF e senha do app | Criada no app no próprio desbloqueio |
| Consignado (do empréstimo) | Não | Telefone de desbloqueio do empréstimo | Loja | Cartão, CPF e a carta da senha | Carta lacrada; troca no telefone ou na loja |
| Benefício consignado do INSS | Sim | App ou loja, à escolha do cliente | O outro dos dois | No app: cartão e senha do app. Na loja: cartão e documento com foto | No app ou na loja |
| Benefício consignado do INSS | Não | Loja | Atendimento agendado pelo telefone de desbloqueio do benefício, na loja mais próxima que resolve aquele cartão | Cartão e documento com foto | Criada na loja |
| Magnético do benefício do INSS | Qualquer | Loja, primeiro desbloqueio presencial com biometria | Atendimento agendado pelo telefone de desbloqueio do benefício | Cartão e documento com foto | Criada na loja |
| Segunda via de qualquer cartão | Igual ao cartão original | Igual ao cartão original | Igual ao cartão original | Igual ao cartão original | Mantém a senha anterior |

**Dois telefones de desbloqueio, um por tipo de cartão:**

| Telefone | Para quais cartões | O que resolve |
|---|---|---|
| Desbloqueio do empréstimo | Múltiplo e consignado | Desbloqueio com a validação que os contratos já preveem (dados do cartão e CPF) e troca de senha |
| Desbloqueio do benefício | Benefício consignado e magnético do benefício | Agendamento na loja mais próxima que resolve aquele cartão, com a lista do que levar. Não desbloqueia por telefone, porque o primeiro desbloqueio é presencial |

A carta de cada cartão imprime só o telefone daquele cartão. O cliente não precisa saber qual é o tipo do cartão dele: o número certo já vem no papel.

**Por que o telefone vira plano B:** o acesso ao app é a maior barreira do caminho, e mais da metade dos idosos já ficou sem atendimento porque a empresa só atendia por app.

![Gráfico do Procon-SP: 53,94% dos idosos já deixaram de conseguir contatar uma empresa porque ela trabalhava só por aplicativo](../img/prints/procon-grafico.png)

*Print do relatório do Procon-SP, Pesquisa Pessoa Idosa 2026 (set/2026, 812 pessoas com 60 anos ou mais), página 10.*

**Decisões de desenho nesta tabela** (validadas pelo dono do estudo em 06/12/2026):
- **Um telefone de desbloqueio por tipo de cartão**, no lugar dos três conjuntos atuais: um para os cartões do empréstimo, outro para os do benefício. Cada atendimento fica especializado na regra do seu cartão. A central geral continua para outros assuntos.
- **Quando o app falha, o cartão do empréstimo tem dois planos B**, telefone ou loja, à escolha do cliente. A carta mostra os dois.
- **A segunda via segue a regra do cartão original.** Hoje a resposta do banco manda todas as segundas vias para o app, o que exclui quem não tem conta digital.
- **No benefício sem conta, o plano B é o atendimento agendado.** O primeiro desbloqueio continua presencial por segurança. O agendamento garante que a loja escolhida resolve aquele cartão e evita a ida sem solução. Quem não pode ir de jeito nenhum segue pela frente de familiar e procurador, fora desta tabela.

### 3.2 Fluxo de decisão

```mermaid
flowchart TD
    A(["Cartão enviado"]) --> S{"Situação do cartão"}
    S -- "Bloqueado por política<br/>(atraso, senha, dívida cedida)" --> M["Explicar o motivo<br/>e o próximo passo"]
    S -- "Aguardando desbloqueio" --> T{"Tipo de cartão"}
    T -- "Magnético do benefício" --> L1["Loja, com biometria<br/>Plano B: atendimento agendado"]
    T -- "Benefício consignado" --> C1{"Tem conta digital<br/>com app?"}
    C1 -- "Sim" --> AL["App ou loja"]
    C1 -- "Não" --> L2["Loja<br/>Plano B: atendimento agendado"]
    T -- "Múltiplo ou consignado<br/>do empréstimo" --> C2{"Tem conta digital<br/>com app?"}
    C2 -- "Sim" --> AP["App<br/>Plano B: telefone ou loja"]
    C2 -- "Não" --> TE["Telefone do empréstimo<br/>Plano B: loja"]
    L1 -. "agenda pelo" .-> TB[["Telefone do benefício"]]
    L2 -. "agenda pelo" .-> TB
    AP -. "plano B" .-> TEM[["Telefone do empréstimo"]]
```

### 3.3 Situações que não são desbloqueio

| Situação | O que o cliente vê hoje | O que a regra manda dizer | Evidência |
|---|---|---|---|
| Função crédito bloqueada por atraso | "Bloqueado" ou o cartão recusado | Qual atraso, quanto falta para liberar e o que fazer | Respostas do banco no Reclame Aqui; 7 de 38 reclamações sem motivo explicado |
| Senha errada três vezes | Cartão travado | Que foi a senha, e o canal para criar outra | FAQ do banco |
| Cartão oculto por dívida cedida | O cartão não aparece no app | Que existe um cartão, por que não aparece e que o desbloqueio é na loja | Resposta do banco no Reclame Aqui |
| Débito sem função crédito | O cartão não aparece na aba Cartões | O cartão de débito aparece e pode ser desbloqueado no app | Avaliação na App Store, 01/11/2026 |
| Bloqueio preventivo por suspeita de fraude | Compra recusada com o cartão desbloqueado | Que é um bloqueio de segurança e como confirmar a compra | Reclamação "Bloqueio preventivo (Falcon)" |

## 4. O que cada canal diz

A mesma regra, em cada ponto de contato. Os textos finais ficam para a peça de textos ao cliente.

```mermaid
flowchart LR
    subgraph HOJE["Hoje: cada canal com a sua instrução"]
        direction TB
        H1["Cartilha: ligue 0800"]
        H2["FAQ: app com QR Code<br/>ou outro telefone"]
        H3["Central: só na loja"]
        H4["Resposta: só no app"]
    end
    subgraph PROPOSTA["Proposta: uma regra, todos os canais"]
        direction TB
        R[("Regra única<br/>por tipo de cartão")]
        R --> C1["Carta do envelope"]
        R --> C2["SMS e WhatsApp"]
        R --> C3["App"]
        R --> C4["Central"]
        R --> C5["Loja"]
    end
    HOJE ==> PROPOSTA
```

| Canal | Quando | O que precisa dizer |
|---|---|---|
| Carta do envelope | Na chegada do cartão | O canal principal **daquele** cartão, o plano B, o que levar e o telefone daquele tipo de cartão. O QR Code só aparece para quem tem conta digital |
| SMS ou WhatsApp | No envio, na entrega e 7 dias depois sem desbloqueio | O mesmo conteúdo da carta, em uma frase, com o rastreio |
| App | Na tela inicial, enquanto houver cartão a desbloquear | O cartão a desbloquear, o botão de desbloqueio e o plano B se o desbloqueio falhar |
| Central | Quando o cliente liga | A regra do cartão do cliente, consultada pelo CPF, e não de memória |
| Loja | Antes e durante a visita | Se aquela loja resolve, o que levar, quanto tempo leva e, no benefício, o horário agendado |

## 5. Como a regra é mantida

- **Um dono.** A área de produto de cartões é dona da tabela. Mudança na regra passa por ela.
- **Versão e data.** Cada mudança gera uma versão, com a data em que vale.
- **Uma fonte para todos os canais.** A carta, as mensagens, o app e a consulta do atendente leem a tabela. Nenhum canal tem o próprio texto de regra.
- **Conferência mensal.** Comparar o que os canais disseram (amostra de atendimentos e reclamações) com a tabela, para achar desvio.

## 6. Como saber se funcionou

| Indicador | Linha de base simulada | Onde está |
|---|---|---|
| Acerto do primeiro canal | 51,7% no geral; 63,3% no benefício e 47,5% no empréstimo | Etapa 1 |
| Idas à loja sem solução | 467 por mês, a cada 10.000 cartões | Etapa 1 |
| Contatos humanos por cartão ativado | 1,05 no geral; 1,50 no benefício e 0,88 no empréstimo | Etapa 1 |
| Primeiro uso em 30 dias (métrica principal) | 63,2% | Etapa 1 |

Nenhuma referência externa mediu o efeito de alinhar canais (etapa 2, revisão do RICE). Por isso a meta fica para o plano de experimento.

## 7. Limites

- **A regra real do banco é desconhecida.** A tabela foi montada a partir de documentos e respostas públicas, que se contradizem. Onde se contradizem, a proposta escolheu, e a escolha está marcada.
- **O tipo "magnético do benefício" tem pouca fonte**, só uma resposta do banco.
- **A validação pelo telefone usa o que os contratos já preveem.** A segurança do canal não foi avaliada.
