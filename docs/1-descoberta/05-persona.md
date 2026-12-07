# Personas

Quem passa pelo problema de chegar ao primeiro uso do cartão. Escrito em 05/12/2026 a partir das pesquisas 1, 2 e 3, sem entrevistas.

Os nomes são fictícios. Cada característica traz a fonte. O que não tem fonte está marcado como **hipótese**.

## Visão geral

| Persona | Papel no estudo | Cartão | Onde trava |
|---|---|---|---|
| Dona Cida, pensionista do INSS | **Principal** | Cartão do benefício do INSS | Primeiro desbloqueio presencial, sem app quando não tem conta, instrução contraditória |
| Márcia, filha que cuida da conta do pai | **Secundária** | Do titular, qualquer tipo | Só o titular é atendido; biometria e procuração |
| Seu Valdir, cliente de empréstimo | **Comparação e restrição da métrica** | Cartão múltiplo ou consignado, recebido com o empréstimo | Acesso ao app e telefone; às vezes não pediu o cartão |
| Júlia, cliente digital | **Anti-persona** | Cartão múltiplo | Não trava no desbloqueio; quer cartão virtual e aproximação |
| Atendente de loja e central | **Ator de operação** | Todos | Dá a instrução; não tem uma regra única por tipo de cartão |

```mermaid
flowchart TB
    subgraph Usuarios["Quem passa pelo problema"]
        P1["Dona Cida<br/>principal"]
        P3["Seu Valdir<br/>comparação"]
    end
    P2["Márcia<br/>secundária"] -- "age em nome de" --> P1
    AT["Atendente<br/>ator de operação"] -- "orienta" --> P1
    AT -- "orienta" --> P3
    P1 --- C1["Cartão do benefício do INSS"]
    P3 --- C2["Cartão múltiplo ou consignado<br/>do empréstimo"]
    J["Júlia<br/>anti-persona"] -. "fora do recorte" .- C2
```

**Dois cartões comparados.** O estudo compara o cartão do benefício do INSS (Dona Cida) com o cartão múltiplo ou consignado que chega com o empréstimo (Seu Valdir), porque a regra de desbloqueio muda conforme o tipo (ver a seção "Mesmo problema, dois cartões").

**Onde cada persona fica.** Posição estimada a partir das pesquisas, não medida.

```mermaid
quadrantChart
    title Familiaridade digital e barreira até o primeiro uso
    x-axis Pouca familiaridade digital --> Muita familiaridade digital
    y-axis Pouca barreira --> Muita barreira
    quadrant-1 Barreira de regra ou acesso
    quadrant-2 Foco principal do estudo
    quadrant-3 Fora do problema
    quadrant-4 Anti-persona
    Dona Cida: [0.15, 0.88]
    Seu Valdir: [0.45, 0.62]
    Marcia pelo pai: [0.78, 0.66]
    Julia: [0.90, 0.10]
```

## Dados que valem para todas

| Dado | Valor | Fonte |
|---|---|---|
| Clientes ativos | 8,3 milhões | Imprensa, 3T26 |
| Recebem o benefício do INSS no banco | Cerca de 1,7 milhão (perto de 20%) | Finsiders, 13/11/2026 |
| Notas do app que vêm do Android | 467.100 na Google Play, contra 27.357 na App Store (94% das notas) | Lojas, 05/12/2026 |
| Negativas sobre cartão que tratam do caminho até o primeiro uso | 29% (165 de 570) | Pesquisa 3, Google Play |
| Dentro desse caminho | Acesso ao app 45%, recebimento 27%, desbloqueio 21% | Pesquisa 3, Google Play |

---

## Dona Cida, pensionista do INSS (principal)

> "Não consigo entrar neste banco, onde recebo aposentadoria."
> Avaliação na App Store, 28/06/2026

### Quem é

- Recebe pensão ou aposentadoria do INSS por uma conta no banco, como cerca de 1,7 milhão de clientes (Finsiders).
- Tem pouca familiaridade digital. A loja de apps vira canal de atendimento: 13 das 50 avaliações de desbloqueio têm 5 estrelas e são pedidos de ajuda (pesquisa 3).
- Usa celular Android: 94% das notas do app vêm da Google Play.
- Mora longe de uma loja ou tem dificuldade de se deslocar: "Não tem agencia na minha cidade" (Google Play, 29/07/2024); "estou sozinha e clinicamente impossibilitada de sair de casa" (Reclame Aqui, 10/2026).
- **Hipótese:** tem mais de 60 anos. O benefício por incapacidade também alcança pessoas mais novas, então a idade não é uma característica definidora.
- É o público que o próprio banco desenha: a tela inicial do app mostra uma mulher mais velha e o banner "Traga seu benefício" (pesquisa 1).

### Cartão e regra de desbloqueio

- Cartão magnético do benefício. O primeiro desbloqueio "não pode ser realizado de forma remota ou digital", com biometria e documento na loja (resposta do banco no Reclame Aqui, 10/2026).
- Quando tem também o cartão consignado de benefício e não tem conta corrente, o cartão "nao tem app, apenas para os clientes do Banco que possuem conta corrente" (Reclame Aqui, 09/2026).
- Para o mesmo tipo de cartão, outra resposta do banco diz que o desbloqueio pode ser feito pelo app ou na loja (Reclame Aqui, 09/2026). E a cartilha manda ligar.

### Objetivo

Receber o benefício e usar o cartão para as compras do mês, sem depender de outra pessoa e sem viagens desnecessárias.

### Jornada até o primeiro uso e onde trava

```mermaid
flowchart LR
    A["1. Fica sabendo<br/>do cartão"] --> B["2. Tenta o canal<br/>que conhece"]
    B --> C["3. Vai à loja"]
    C --> D["4. Cria a senha"]
    D --> E(["5. Primeiro uso"])
    A -. "não sabe qual canal" .-> X1["Trava"]
    B -. "telefone não resolve,<br/>app exige conta" .-> X2["Trava"]
    C -. "distância, saúde,<br/>recusa na loja" .-> X3["Trava"]
    D -. "senha bloqueada" .-> X4["Trava"]
    E -. "bloqueio sem motivo" .-> X5["Trava"]
```

| Passo | O que acontece | Onde trava | Evidência |
|---|---|---|---|
| 1. Fica sabendo do cartão | Carta de concessão do INSS, ou o cartão chega | Não sabe qual canal desbloqueia | Quatro instruções oficiais diferentes (pesquisa 3, seção 3.4) |
| 2. Tenta pelo canal que conhece | Liga, abre o app ou vai à loja | Telefone que não resolve; app que exige conta, selfie ou senha | "os numeros de telefone ficam pedindo o cpf repetidamente" (Google Play, 20/06/2026) |
| 3. Vai à loja | Desloca-se para validar a biometria | Distância, saúde; a loja pode recusar ou oferecer outros produtos | "A atendente se recusou a realizar o desbloqueio do meu cartão magnético" (Reclame Aqui, 10/2026) |
| 4. Cria a senha | Na loja ou no app | Senha bloqueada por tentativas | "quero desbloquear senha do cartão por excesso de tentativa" (Google Play, 07/11/2024) |
| 5. Primeiro uso | Compra com chip e senha | Bloqueio sem motivo explicado | 7 de 38 reclamações não sabem o motivo do bloqueio (pesquisa 3) |

### Dores

- Não saber, antes de sair de casa, qual canal resolve o desbloqueio dela.
- Fazer viagens à loja que não resolvem.
- Ser empurrada de um canal para outro: "Mandam pra loja, mas a loja não pode desbloquear o cartão" (Google Play, 09/08/2024).

### O que precisa

- Saber, num só lugar e antes de sair de casa, qual é a regra para o cartão dela e o que levar.
- Um caminho que funcione sem app quando ela não tem conta.

### O que a solução não pode fazer

- Remover a validação presencial, que tem motivo de segurança.
- Exigir app de quem não tem conta.

---

## Márcia, filha que cuida da conta do pai (secundária)

> "Eu preciso acessar só com a senha pois movimento a conta do meu tio idoso que é analfabeto digital."
> Avaliação na App Store, 02/09/2025

### Quem é

- Filha, sobrinha ou procuradora que resolve as coisas do banco por um idoso. Aparece em 4 das 38 reclamações lidas (filha, procuradora de pai acamado, mãe que recebe o benefício do filho).
- É mais digital que o titular e usa o celular dele ou o próprio.

### Cartão e regra

Qualquer cartão do titular. A regra que pesa nela é de atendimento: "somente o titular da relação contratual pode obter informações e movimentar produtos bancários". A procuração exige cadastro e "coleta da biometria do procurador" (resposta do banco no Reclame Aqui, 09/2026).

### Objetivo

Deixar o cartão do pai funcionando sem ter de levá-lo à loja várias vezes.

### Onde trava

| Situação | Evidência |
|---|---|
| O atendimento recusa quem não é o titular | Resposta padrão do banco em 4 reclamações: "a contratação mencionada não está vinculada ao CPF do cliente que realizou o contato" |
| A procuração não resolve na prática | "Foram pelo menos 6 idades [idas] ao banco [...] se limita a ficar mandando as pessoas para lá e para cá" (Reclame Aqui, 09/2026) |
| O reconhecimento facial exige o rosto do titular | "Escolho a opção de deixar para depois o reconhecimento facial e ele não avança" (App Store, 02/09/2025) |

### O que precisa

Um caminho formal e claro para agir em nome do titular, que diga o que levar e onde, e que valha em todos os canais.

### O que a solução não pode fazer

Abrir mão do sigilo bancário ou da proteção contra fraude, que pesa mais nesse público vulnerável.

---

## Seu Valdir, cliente de empréstimo (comparação e restrição da métrica)

> "fiz um empréstimo e recebi dois cartões, um de débito, outro de crédito."
> Reclame Aqui, 10/2026

### Quem é

- Contratou empréstimo, consignado ou pessoal, e recebeu o cartão junto: múltiplo (débito e crédito) ou consignado.
- Tem conta e app, mas nem sempre consegue entrar: acesso ao app é 45% das queixas do caminho até o primeiro uso (pesquisa 3).
- Tem duas intenções possíveis:
  - **Quer usar o cartão** e trava no acesso ao app ou no telefone.
  - **Não pediu o cartão** e não pretende usar: "me mandaram um cartão sem eu pedir" (Google Play, 12/09/2025); "veio dois cartão junto não irei usar e nem desbloquear" (Google Play, 25/07/2024).

### Cartão e regra de desbloqueio

Pelo app, na aba "Cartões" ("toda segunda via de cartão exige desbloqueio inicial através do aplicativo", resposta do banco no Reclame Aqui, 05/2026). A cartilha do consignado manda ligar.

### Jornada até o primeiro uso e onde trava

```mermaid
flowchart LR
    A["1. Recebe<br/>o cartão"] --> B["2. Entra<br/>no app"]
    B --> C["3. Procura<br/>o cartão"]
    C --> D["4. Desbloqueia"]
    D --> E(["Primeiro uso"])
    A -. "não chega ou<br/>chega tarde" .-> X1["Trava"]
    B -. "senha, selfie,<br/>cadastro" .-> X2["Trava"]
    C -. "cartão não<br/>aparece" .-> X3["Trava"]
    D -. "dados recusados" .-> X4["Trava"]
    X2 --> H["5. Pede ajuda:<br/>telefone não resolve"]
    X3 --> H
    X4 --> H
```

| Passo | Onde trava | Evidência |
|---|---|---|
| 1. Recebe o cartão | Às vezes não chega, ou o app avisa antes da chegada | "fica me mandando mensagem pra eu baixar o aplicativo e desbloquear o cartão, como se eu estivesse recebido" (Google Play, 16/05/2025) |
| 2. Entra no app | Senha bloqueada, selfie, atualização de cadastro | "não consegui entrar no app pra desbloquear o cartão" (Google Play, 11/09/2024) |
| 3. Procura o cartão | O cartão não aparece ou não é reconhecido | "fica aparecendo que eu já tenho cartão quando entro em meu cartão fala que não tenho cartão" (Google Play, 30/03/2024) |
| 4. Desbloqueia | Dados do cartão recusados | "coloquei os números certos do terceiro bloco [...] diz que está errado" (Google Play, 13/09/2025) |
| 5. Pede ajuda | Telefone e atendimento não resolvem (38% das avaliações de desbloqueio) | "Não consigo me comunicar por telefone. Preciso desbloquear meu cartão" (Google Play, 07/11/2024) |

### Por que é restrição da métrica

Se a meta for só "aumentar a taxa de ativação", a solução pode pressionar quem não quer o cartão, num público que já reclama de venda casada. A métrica de ativação precisa contar só quem quer o cartão, ou vir com uma proteção como "reclamações de cartão não solicitado não podem subir".

---

## Júlia, cliente digital (anti-persona)

> "acho inadmissível em pleno 2026 não ter a opção de gerar cartão virtual para compras online e não ter a opção de adicionar o cartão no ApplePay."
> App Store, 05/11/2026

### Quem é

Cliente de iPhone, à vontade com o app, que quer recursos: cartão virtual, carteira digital, aproximação. Na App Store, 11 das 23 avaliações sobre cartão pedem um cartão ou um recurso, e nenhuma das 14 negativas sobre cartão fala em desbloqueio (pesquisa 3).

### Por que fica fora

Ela não trava no caminho até o primeiro uso. Desenhar para ela levaria a solução para recursos (cartão virtual, carteira digital) e não para o problema de ativação.

---

## Atendente de loja e central (ator de operação)

Não é usuário final, mas é quem diz ao cliente o que fazer. Descrito pelo que os clientes relatam e pelas respostas públicas do banco.

| O que se observa | Evidência |
|---|---|
| Instruções diferentes conforme o canal e a pessoa | "os atendentes cada hora fala uma coisa" (App Store, 02/12/2026); quatro instruções oficiais diferentes (pesquisa 3, seção 3.4) |
| A loja diz que não resolve, e a central manda para a loja | "Mandam pra loja, mas a loja não pode desbloquear o cartão" (Google Play, 09/08/2024); a central disse que o desbloqueio era "somente na loja" (Reclame Aqui) |
| A resposta só fica clara depois da reclamação pública | As respostas no Reclame Aqui explicam o motivo do bloqueio e a regra do cartão, o que não aconteceu no atendimento anterior (pesquisa 3) |

**Hipótese:** o atendente não tem uma regra única por tipo de cartão para consultar. A evidência é a variação das respostas, não uma observação direta da operação.

**O que precisa:** uma fonte única, por tipo de cartão, que diga o canal de desbloqueio, o que o cliente deve levar e o que fazer quando ele não pode ir à loja.

---

## Mesmo problema, dois cartões

| | Cartão do benefício do INSS (Dona Cida) | Cartão múltiplo ou consignado do empréstimo (Seu Valdir) |
|---|---|---|
| Canal de desbloqueio | Loja no primeiro desbloqueio; app ou loja em outra resposta; telefone pela cartilha | App, aba "Cartões"; telefone pela cartilha do consignado |
| Precisa de conta e app? | Não necessariamente; sem conta, não há app | Sim |
| Barreira principal | Deslocamento e instrução contraditória | Acesso ao app e telefone |
| Quem ajuda | Familiar ou procurador (Márcia) | Atendimento remoto |
| Risco para a métrica | Baixo: ela quer receber o benefício | Alto: parte não pediu o cartão |

**Tensão registrada.** Comparar os dois cartões dá mais alcance ao estudo, mas dobra as jornadas a desenhar e pode diluir a solução. A recomendação anterior era focar só no cartão do benefício. A comparação foi escolha do dono do estudo.

## Limites

- **Sem entrevistas.** As personas vêm de avaliações, reclamações e documentos públicos. Quem escreve nessas fontes é quem se motivou a reclamar.
- **Idade, renda e região não têm fonte direta.** Estão como hipótese ou ficaram de fora.
- **O atendente é descrito de fora**, pelo que clientes e respostas públicas mostram.
