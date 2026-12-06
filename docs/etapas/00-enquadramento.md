# Etapa 0: enquadramento do problema

Situação em 05/12/2026. Tudo o que não tem fonte pública é hipótese.

## Contexto

O Agibank é um banco de porte médio, com 8,3 milhões de clientes ativos e 1.115 unidades físicas (Smart Hubs), que combina atendimento digital e presencial. Em 2026 adicionou mais de 600 mil clientes em um trimestre, e os custos subiram cerca de 21%, o que adiou a projeção de lucro para 2027. Com a base crescendo mais rápido que a receita, cada contato evitável com o atendimento pesa no resultado.

Quem tem cartão precisa resolver tarefas simples: desbloquear, ver a fatura, pedir segunda via, ajustar limite, contestar uma compra. Quando o app não resolve, o cliente liga ou procura uma unidade.

## Problema

**Enunciado:** o cliente que recebe o cartão nem sempre consegue desbloqueá-lo sozinho no app. Sem desbloqueio não há primeiro uso, e o cliente recorre ao atendimento ou deixa o cartão parado.

**Contexto do problema:** o desbloqueio é a primeira tarefa de autosserviço depois que o cartão chega. Ele faz parte de um problema maior, o das tarefas de cartão que o app não resolve e que acabam no atendimento humano.

**Revisão do recorte**

| | |
|---|---|
| Antes | Problema principal: autosserviço de cartão em geral. Desbloqueio como subproblema |
| Depois | Problema principal: desbloqueio e ativação do cartão. Autosserviço em geral como contexto |
| Motivo | A métrica principal do rascunho ("solicitações de cartão resolvidas no app") cobria todas as tarefas, mas só o desbloqueio seria medido com dados. O recorte alinha o problema ao que o estudo consegue medir e defender |
| Fonte | Revisão do rascunho de 05/12/2026, decisão do dono do estudo |

## Fontes

- Letsmoney: clientes ativos e resultados trimestrais.
- Business Moment: Smart Hubs e funcionários.
- Creditorial: crescimento de clientes e custos.

Os números vêm de imprensa e agregadores, não de relatórios oficiais.
