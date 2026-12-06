# Etapa 0: enquadramento do problema

Situação em 05/12/2026. Tudo o que não tem fonte pública é hipótese.

## Contexto

O Agibank é um banco de porte médio, com 8,3 milhões de clientes ativos em setembro de 2026 e 1.115 unidades físicas (Smart Hubs), que combina atendimento digital e presencial. Adicionou mais de 600 mil clientes no 2º trimestre de 2026 e quase 700 mil no 3º.

No 2º trimestre, as despesas administrativas subiram 21% sobre o trimestre anterior, os gastos com pessoal 45%, e o índice de eficiência piorou de 43,2% para 48,9%. Analistas esperam a recuperação plena só em 2027. No 3º trimestre o banco lucrou R$ 276 milhões. A pressão, portanto, é de eficiência, não de prejuízo: com a base crescendo rápido, cada contato evitável com o atendimento pesa no custo.

Cerca de 1,7 milhão de aposentados e pensionistas recebem o benefício do INSS por uma conta no banco, perto de 20% da base ativa. O consignado do INSS é o produto central, e o banco descreve a jornada como "pensada também para clientes que não são nativos digitais".

Quem tem cartão precisa resolver tarefas simples: desbloquear, ver a fatura, pedir segunda via, ajustar limite, contestar uma compra. Quando o app não resolve, o cliente liga ou procura uma unidade.

## O que o estudo resolve e onde chega

Acordo de 05/12/2026, depois das pesquisas e das personas.

**Problema, em uma frase:**

> Clientes que recebem um cartão, principalmente pensionistas do INSS com o cartão do benefício, não chegam ao primeiro uso porque não sabem qual canal desbloqueia o cartão deles, e os caminhos até o desbloqueio (app, telefone, loja) falham ou se contradizem.

**Base do enunciado:**
- Acesso ao app é 45% das queixas negativas sobre o caminho até o primeiro uso; recebimento, 27% (pesquisa 3, Google Play).
- O canal de apoio que não resolve é a barreira mais citada no desbloqueio, em 19 de 50 avaliações (pesquisa 3).
- O banco dá quatro instruções diferentes para o desbloqueio (pesquisa 3, seção 3.4).
- Só 2 de 50 avaliações apontam erro na própria tela de desbloqueio.

![Passos citados no caminho até o primeiro uso](../img/caminho-composicao.svg)

**Frentes de solução no escopo:**

| Frente | O que entrega | Persona mais atendida |
|---|---|---|
| Regra única por tipo de cartão | Qual canal desbloqueia, o que levar e a alternativa para quem não pode ir à loja; a mesma regra para cliente e atendente | Dona Cida, atendente |
| Caminho guiado até o primeiro uso | Passo a passo que funciona no app, no telefone e na loja, e diz ao cliente o que fazer antes de sair de casa | Dona Cida, Seu Valdir |
| Motivo do bloqueio | Explica o bloqueio por política (atraso, senha errada, limite) em vez de mostrar só "bloqueado" | Seu Valdir |
| Familiar e procurador | Caminho formal para agir em nome do titular, válido em todos os canais | Márcia |

**Mapa do problema:** das barreiras observadas às frentes de solução e à métrica principal.

```mermaid
flowchart LR
    subgraph B["Barreiras observadas"]
        B1["Acesso ao app<br/>45% do caminho"]
        B2["Recebimento<br/>27% do caminho"]
        B3["Canal que não resolve<br/>19 de 50 no desbloqueio"]
        B4["Quatro instruções oficiais<br/>diferentes"]
        B5["Motivo do bloqueio<br/>não explicado"]
        B6["Terceiro recusado<br/>4 de 38 reclamações"]
    end
    subgraph F["Frentes de solução"]
        F1["Regra única por<br/>tipo de cartão"]
        F2["Caminho guiado até<br/>o primeiro uso"]
        F3["Motivo do bloqueio"]
        F4["Familiar e procurador"]
    end
    M(["Primeiro uso em<br/>até 30 dias"])
    B3 --> F1
    B4 --> F1
    B1 --> F2
    B2 --> F2
    B5 --> F3
    B6 --> F4
    F1 --> M
    F2 --> M
    F3 --> M
    F4 --> M
```

**Fora do escopo:**
- Medir as taxas reais. O estudo não tem dados internos e usa números sintéticos declarados.
- Mudar regras de segurança, como a biometria presencial do benefício. A solução trabalha dentro delas.
- Consertar a instabilidade ou o login do app. Isso é tratado como restrição: a solução oferece rotas que funcionam quando o app falha.

**Ponto de chegada:** especificação, protótipo navegável e plano de experimento com dados sintéticos.

| Entrega | Conteúdo |
|---|---|
| Especificação | Métricas, solução priorizada, histórias com critérios de aceite, para os dois tipos de cartão |
| Protótipo navegável | Telas do caminho guiado e da regra por tipo de cartão, para o cliente e para o apoio ao atendente |
| Plano de experimento | Como o banco testaria a solução: grupos, métrica principal, proteções e tamanho da amostra, com dados ilustrativos |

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

**Revisão do contexto**

| | |
|---|---|
| Antes | 600 mil clientes no 2º trimestre e custos 21% maiores "adiaram a projeção de lucro para 2027" |
| Depois | O banco lucra (R$ 276 milhões no 3º trimestre). O que foi para 2027 é a recuperação plena da eficiência. Dados do 2º e do 3º trimestre separados |
| Motivo | A fonte do 2º trimestre fala em recuperação, não em lucro. A pressão é de eficiência |
| Fonte | Finsiders (14/08 e 13/11/2026), Letsmoney (12/11/2026); ver `docs/pesquisa/01-evidencias-publicas.md` |

## Achados da pesquisa pública

Detalhes e fontes em [`docs/pesquisa/01-evidencias-publicas.md`](../pesquisa/01-evidencias-publicas.md).

- As instruções de desbloqueio se contradizem entre canais: a cartilha oficial manda ligar, as respostas do banco dizem que é pelo app, e clientes relatam que a central manda ir à loja.
- Há casos em que o cartão não aparece no app por regra interna, e casos em que a função crédito está bloqueada por atraso. Nesses casos o cliente "não consegue usar o cartão", mas o motivo não é o desbloqueio.
- Para o público do INSS, "desbloqueio" também é o nome do desbloqueio do benefício para empréstimos no Meu INSS.
- A tela inicial do app prioriza crédito e não mostra o cartão.

## Fatores que entram na abordagem e na solução

O problema continua sendo o desbloqueio e a ativação do cartão. A pesquisa com relatos de usuários ([`docs/pesquisa/02-relatos-de-usuarios.md`](../pesquisa/02-relatos-de-usuarios.md)) mostrou barreiras no caminho até o desbloqueio, que a proposta de solução precisa tratar:

| Fator | Por que entra | Evidência |
|---|---|---|
| Acesso ao app | O desbloqueio pelo app pressupõe entrar no app. Senha bloqueada, reconhecimento facial e cadastro impedem o cliente de chegar até ele | 143 de 500 avaliações da App Store (29%) |
| Canal alternativo que falha | Quando o app não funciona, o telefone de desbloqueio também pode falhar | Reclamação "aplicativo e telefone de desbloqueio não funcionam" |
| Instrução contraditória entre canais | O próprio banco dá quatro instruções diferentes: telefone, app, app ou loja, só loja, conforme o cartão e a fonte | Cartilha oficial e respostas do banco no Reclame Aqui (`docs/pesquisa/03-dados-de-cartoes.md`, seção 3.4) |
| Regra diferente por tipo de cartão | O cartão do benefício do INSS exige loja no primeiro desbloqueio; o cartão consignado de benefício sem conta não tem app | Respostas do banco no Reclame Aqui (09 e 10/2026) |
| Motivo do bloqueio não explicado | O cliente só descobre o motivo (senha errada, atraso, limite) depois de reclamar | 7 de 38 reclamações lidas |
| Cartão ausente no app | Cartão de débito sem função crédito e cartão com dívida cedida não aparecem na aba Cartões | Avaliação de 01/11/2026 e resposta do banco no Reclame Aqui |
| Uso por outra pessoa | Parentes operam o app de clientes idosos; a exigência de reconhecimento facial atinge esse arranjo | Avaliação de 02/09/2025 |
| Bloqueios por política | Bloqueio da função crédito por atraso e bloqueio preventivo não são desbloqueio; a solução precisa explicar o motivo, não só oferecer o botão | Respostas do banco no Reclame Aqui |

**Decisão (05/12/2026):** foi considerado trocar o problema por "acesso ao app". O dono do estudo manteve o recorte de ativação, e esses fatores passam a orientar a abordagem e a solução.

## Fontes

- Letsmoney: clientes ativos e resultados do 3º trimestre.
- Finsiders: custos do 2º trimestre e perfil da base no 3º trimestre.
- Business Moment: Smart Hubs e funcionários.
- Creditorial: crescimento de clientes e custos.

Os números vêm de imprensa e agregadores, não de relatórios oficiais.
