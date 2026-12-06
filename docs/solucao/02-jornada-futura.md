# Solução 2: jornada futura

Versão 1, de 06/12/2026. Mostra como fica o caminho até o primeiro uso com a [regra única validada](01-regra-unica.md) e as soluções da [etapa 2](../etapas/02-solucao-priorizacao.md) aplicadas. É a ponte entre a priorização e os entregáveis: cada passo aponta para uma tela do protótipo ou para uma peça física.

As notas de experiência dos diagramas de jornada (1 a 5) são estimativas do estudo, apoiadas nas pesquisas. Não foram medidas.

## 1. O que muda, em uma imagem

**Hoje** o cliente recebe uma instrução que pode não servir para o cartão dele:

![Print da FAQ oficial do banco: com conta digital, desbloqueio pelo app com o QR Code da correspondência; demais clientes, telefone ou loja](../img/prints/faq-desbloqueio.png)

*Print da FAQ oficial do banco (PDF público, 2022, página 15). A mesma instrução vale para todos os cartões.*

**Na jornada futura** o banco fala com o cliente antes de ele precisar perguntar, sempre com a regra do cartão dele:

```mermaid
flowchart LR
    D0(["Dia 0<br/>Cartão emitido"]) --> D1["Envio<br/>SMS ou WhatsApp<br/>com a regra do cartão"]
    D1 --> D2["Entrega<br/>Carta com canal, plano B,<br/>o que levar e o telefone certo"]
    D2 --> D3{"Desbloqueou<br/>em 7 dias?"}
    D3 -- "Sim" --> D4(["Primeiro uso"])
    D3 -- "Não" --> D5["Lembrete com<br/>o plano B"]
    D5 --> D4
    D4 -. "se travar por política" .-> D6["Situação do cartão<br/>com o motivo e o próximo passo"]
    D4 --> D30(["Dia 30<br/>Medição da métrica principal"])
```

| Momento | Canal | O que diz | Solução |
|---|---|---|---|
| Emissão | Bastidores | A regra única define canal, plano B e telefone daquele cartão | S1 Regra única |
| Envio | SMS ou WhatsApp | "Seu cartão foi enviado", com rastreio, a regra do cartão e a opção "não pedi este cartão" | S4 Aviso de envio e entrega |
| Entrega | Carta no envelope | Canal principal, plano B, o que levar e o telefone daquele tipo de cartão | S2 Instrução no envelope |
| Entrega | SMS ou WhatsApp | "Seu cartão chegou", com o próximo passo | S4 Aviso de envio e entrega |
| Dia 7 sem desbloqueio | SMS, WhatsApp ou push | Lembrete com o plano B | S4 Aviso de envio e entrega |
| Desbloqueio | App, telefone ou loja, conforme a regra | O mesmo passo a passo em todos | S5, S6, S7 |
| Primeiro uso travado | App, SMS ou telefone | Motivo do bloqueio e próximo passo | S8 Situação com motivo |

**A opção "não pedi este cartão"** entra no primeiro aviso como proteção. Enviar cartão de crédito sem pedido é prática abusiva mesmo com o cartão bloqueado (Súmula 532 do STJ), e a métrica principal só conta cartões de quem quer o cartão.

## 2. Dona Cida: cartão do benefício, sem conta digital

**Regra do cartão dela:** primeiro desbloqueio na loja, com biometria. Plano B: atendimento agendado pelo telefone do benefício, numa loja que resolve aquele cartão.

### 2.1 Hoje e na jornada futura

```mermaid
journey
    title Dona Cida hoje
    section Recebe o cartão
      Sabe qual canal usar: 1: Dona Cida
    section Tenta desbloquear
      Liga e é mandada para a loja: 2: Dona Cida
      Vai à loja sem saber se resolve: 1: Dona Cida
      Volta outro dia: 1: Dona Cida
    section Usa o cartão
      Cria a senha e compra: 3: Dona Cida
```

```mermaid
journey
    title Dona Cida na jornada futura
    section Recebe o cartão
      SMS avisa o envio e a regra: 4: Dona Cida
      Carta diz loja, o que levar e o telefone: 4: Dona Cida
    section Desbloqueia
      Liga e agenda na loja que resolve: 4: Dona Cida
      Vai uma vez, com documento e horário: 4: Dona Cida
    section Usa o cartão
      Cria a senha e compra: 5: Dona Cida
```

### 2.2 Mapa do serviço

O que ela vê, por onde, e o que o banco faz por trás.

```mermaid
flowchart TB
    subgraph CLIENTE["O que a Dona Cida faz"]
        direction LR
        C1["Recebe o SMS<br/>de envio"] --> C2["Recebe o cartão<br/>e a carta"] --> C3["Liga para o telefone<br/>do benefício"] --> C4["Vai à loja no<br/>dia e horário marcados"] --> C5["Cria a senha<br/>e faz a primeira compra"]
    end
    subgraph CONTATO["Ponto de contato"]
        direction LR
        P1["SMS: cartão enviado,<br/>desbloqueio na loja"] --> P2["Carta: loja, documento<br/>com foto, telefone do benefício"] --> P3["Telefone: escolhe a loja<br/>e o horário; SMS de confirmação"] --> P4["Loja: atendente já sabe<br/>o cartão e a regra"] --> P5["Terminal: biometria<br/>e senha"]
    end
    subgraph BASTIDORES["Bastidores do banco"]
        direction LR
        B1["Regra única: tipo de cartão<br/>e conta digital"] --> B2["Carta impressa com<br/>o telefone daquele cartão"] --> B3["Agenda só em loja<br/>que resolve o cartão"] --> B4["Consulta do atendente<br/>pelo CPF"] --> B5["Registro do desbloqueio<br/>e do primeiro uso"]
    end
    C1 -.- P1 -.- B1
    C3 -.- P3 -.- B3
    C4 -.- P4 -.- B4
```

| Passo | Antes | Depois | Solução | Indicador |
|---|---|---|---|---|
| Fica sabendo do cartão | Quatro instruções oficiais diferentes | SMS e carta com a regra do cartão dela | S1, S2, S4 | Acerto do primeiro canal |
| Escolhe o canal | Liga, e o telefone não resolve | Liga para o telefone do benefício, que agenda | S7 com o telefone do benefício | Contatos por cartão ativado |
| Vai à loja | Sem saber se aquela loja resolve | Loja confirmada, horário e lista do que levar | S7 | Idas à loja sem solução |
| Desbloqueia | O atendente pode recusar | O atendente consulta a regra pelo CPF | S3 | Idas à loja sem solução |
| Primeira compra | Bloqueio sem motivo explicado | SMS ou telefone explica o motivo | S8 | Reclamações sem motivo |

**Quando ela não pode ir de jeito nenhum:** o telefone do benefício oferece o caminho de familiar ou procurador (seção 4).

## 3. Seu Valdir: cartão do empréstimo, com app

**Regra do cartão dele:** desbloqueio pelo app. Plano B: telefone do empréstimo ou loja, à escolha dele.

### 3.1 Hoje e na jornada futura

```mermaid
journey
    title Seu Valdir hoje
    section Recebe o cartão
      Recebe dois cartões sem explicação: 2: Seu Valdir
    section Tenta desbloquear
      Não consegue entrar no app: 1: Seu Valdir
      Não acha o cartão no app: 1: Seu Valdir
      Telefone não resolve: 1: Seu Valdir
    section Usa o cartão
      Compra recusada sem motivo: 1: Seu Valdir
```

```mermaid
journey
    title Seu Valdir na jornada futura
    section Recebe o cartão
      Aviso explica o cartão e a opção de recusar: 4: Seu Valdir
    section Desbloqueia
      Cartão aparece na tela inicial do app: 4: Seu Valdir
      Se o app falha, liga ou vai à loja: 3: Seu Valdir
    section Usa o cartão
      Se travar, o app mostra o motivo: 4: Seu Valdir
      Primeira compra: 5: Seu Valdir
```

### 3.2 Mapa do serviço

```mermaid
flowchart TB
    subgraph CLIENTE["O que o Seu Valdir faz"]
        direction LR
        V1["Recebe o aviso<br/>de envio"] --> V2["Recebe o cartão<br/>e a carta com QR Code"] --> V3["Abre o app"] --> V4["Desbloqueia na<br/>tela inicial"] --> V5["Primeira compra"]
    end
    subgraph CONTATO["Ponto de contato"]
        direction LR
        Q1["Push, SMS ou WhatsApp:<br/>cartão enviado, não pedi"] --> Q2["Carta: app, telefone<br/>do empréstimo e loja"] --> Q3["App: aviso de cartão<br/>a desbloquear"] --> Q4["App: desbloqueio e senha<br/>em um fluxo"] --> Q5["App: situação do cartão<br/>com motivo"]
    end
    subgraph BASTIDORES["Bastidores do banco"]
        direction LR
        K1["Regra única"] --> K2["Carta com QR Code<br/>e o plano B"] --> K3["Cartão de débito aparece<br/>mesmo sem função crédito"] --> K4["Telefone do empréstimo<br/>valida cartão e CPF"] --> K5["Motivo de bloqueio<br/>exposto ao app"]
    end
    V3 -.- Q3 -.- K3
    V4 -.- Q4 -.- K4
    V5 -.- Q5 -.- K5
```

**Se o app falhar** (senha, selfie, cadastro):

```mermaid
flowchart LR
    A["Não consegue<br/>entrar no app"] --> B{"O que ele prefere?"}
    B -- "Resolver de casa" --> T["Telefone do empréstimo<br/>valida cartão e CPF<br/>e desbloqueia"]
    B -- "Falar com alguém" --> L["Loja: desbloqueio<br/>com documento"]
    T --> U(["Primeiro uso"])
    L --> U
```

| Passo | Antes | Depois | Solução | Indicador |
|---|---|---|---|---|
| Recebe o cartão | Dois cartões sem explicação, às vezes sem ter pedido | Aviso explica cada cartão e oferece "não pedi" | S4 | Reclamações de cartão não solicitado |
| Entra no app | Senha, selfie ou cadastro travam | Plano B claro: telefone ou loja | S6 | Acerto do primeiro canal |
| Acha o cartão | Cartão de débito não aparece sem crédito ativo | Cartão aparece na tela inicial com o aviso | S5 | Primeiro uso em 30 dias |
| Desbloqueia | Dados recusados, sem saída | Mesmo fluxo no app e no telefone | S5, S6 | Contatos por cartão ativado |
| Primeira compra | Função crédito bloqueada sem motivo | Situação do cartão com o motivo e o próximo passo | S8 | Reclamações sem motivo |

## 4. Márcia: o caminho mínimo de familiar ou procurador

Na jornada enxuta, esta frente entra só com regra e informação, sem sistema novo.

```mermaid
flowchart LR
    M1["Márcia liga para o<br/>telefone do benefício"] --> M2{"O pai pode<br/>ir à loja?"}
    M2 -- "Sim" --> M3["Agenda para os dois<br/>na loja que resolve"]
    M2 -- "Não" --> M4["Recebe por SMS a lista<br/>para cadastrar procurador"]
    M4 --> M5["Cadastro na loja:<br/>procuração e biometria dela"]
    M5 --> M6["Desbloqueio feito<br/>pela procuradora"]
    M3 --> M7(["Primeiro uso"])
    M6 --> M7
```

O que muda: hoje a resposta padrão é "só o titular", e a regra da procuração só aparece depois da reclamação (pesquisa 3, seção 3.3). Na jornada futura, a regra é dita no primeiro contato.

**Procurador não é representante legal** ([pesquisa 4](../pesquisa/04-praticas-do-setor.md)). Para o INSS, a biometria do procurador não comprova a identidade do titular; a do representante legal (curador ou tutor) sim (Portaria 1.347/2026). Na jornada, o telefone do benefício pergunta qual é o caso:

| Caso | Quem é | O que pode fazer no desbloqueio |
|---|---|---|
| Procurador | Pessoa com procuração cadastrada no INSS, como a Márcia | Agir em nome do titular e retirar o cartão; o desbloqueio segue a regra do banco para procurador, a confirmar |
| Representante legal | Curador ou tutor, por decisão judicial | Pode substituir a biometria do titular |

**Próxima fase, fora da jornada enxuta:** desbloqueio do cartão do benefício sem ir à loja, por reconhecimento facial com ajuda de familiar (a Índia faz prova de vida assim em escala), e um cartão próprio do cuidador com limite (Reino Unido).

## 5. O que sai daqui para os entregáveis

| Entregável | Peças que saem desta jornada |
|---|---|
| 1. Protótipo do app | Tela inicial com o cartão a desbloquear; fluxo de desbloqueio e senha; plano B quando o app falha; situação do cartão com motivo; aviso "não pedi este cartão" |
| 2. Peças físicas e mensagens | Carta do cartão do benefício (loja, o que levar, telefone do benefício); carta do cartão do empréstimo (QR Code, telefone do empréstimo, loja); SMS e WhatsApp de envio, entrega e lembrete do dia 7; SMS de confirmação do agendamento |
| 3. Proposta de uma página | Os dois mapas de serviço, resumidos em uma faixa |

Ficam na especificação, sem tela: a consulta do atendente pelo CPF, o agendamento no telefone do benefício e o cadastro de procurador.

## 6. Limites

- **As notas de experiência são estimativas** a partir das pesquisas, não medição.
- **O SMS supõe celular cadastrado.** 96,3% dos idosos pesquisados pelo Procon-SP têm celular com apps, mas o cadastro no banco pode estar desatualizado.
- **O agendamento depende da operação das lojas** (agenda, capacidade). Ficou fora do estudo.
- **A regra do banco para o desbloqueio feito por procurador** não é pública; a seção 4 segue a regra do INSS.
