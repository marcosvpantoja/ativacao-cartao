# Solução 3: textos ao cliente

Versão 1, de 06/12/2026. São os textos de todas as mensagens da [jornada futura](02-jornada-futura.md), escritos a partir da [regra única](01-regra-unica.md). Servem de base para as peças físicas e para o protótipo, onde ganham o desenho final.

**Banco fictício: Banco Sereno.** O estudo não usa a marca do Agibank nem uma imitação dela. Um protótipo de banco publicado na internet com a marca real, ou com uma parecida, pode ser usado para enganar clientes reais, e marca é propriedade de quem a registrou. O Agibank continua citado no texto do estudo como banco de referência. Os telefones abaixo são fictícios.

## 1. Regras de escrita

| Regra | Como aplicar | Por quê |
|---|---|---|
| Chamar pelo primeiro nome | "Cida, seu cartão chegou". Sem nome no cadastro, a mensagem começa com "Olá" | Decisão do dono do estudo: aproximar e mostrar que a mensagem é para aquela pessoa |
| Uma ação por frase | "Ligue e marque a hora." "Leve documento com foto." | Público com pouca familiaridade digital |
| Sem siglas nem termos do banco | "parcela em atraso", não "inadimplência"; "loja", não "Smart Hub" | Linguagem simples |
| Sempre o telefone do cartão | Benefício: 0800 000 0002. Empréstimo: 0800 000 0001 | Regra única: um telefone por tipo de cartão |
| Sempre o plano B | "Se o app não abrir, ligue ou vá a uma loja" | Regra única: toda instrução tem plano B |
| Sempre "não pedi este cartão" no primeiro contato | No envio e na carta | Súmula 532 do STJ; proteção da métrica |
| SMS sem acento | "cartao", "esta" | Com acento, o SMS cai de 160 para 70 caracteres e vira várias mensagens cobradas |
| Ouvir a tela | Todo texto do app tem um botão "Ouvir" | Decisão do dono do estudo: áudio para quem lê com dificuldade |

## 2. Quando cada mensagem é enviada

```mermaid
sequenceDiagram
    autonumber
    participant B as Banco Sereno
    participant C as Dona Cida (benefício, sem app)
    B->>C: WhatsApp e SMS: cartão enviado
    B->>C: Carta no envelope: 3 passos e telefone
    B->>C: WhatsApp: cartão chegou + vídeo de 1 minuto
    C->>B: Liga para 0800 000 0002
    B->>C: WhatsApp e SMS: horário marcado na loja
    B->>C: WhatsApp e SMS: lembrete na véspera
    Note over C: Vai à loja, faz a biometria e cria a senha
    B->>C: WhatsApp e SMS: cartão desbloqueado
```

```mermaid
sequenceDiagram
    autonumber
    participant B as Banco Sereno
    participant V as Seu Valdir (empréstimo, com app)
    B->>V: Push, WhatsApp e SMS: cartão enviado, com "não pedi"
    B->>V: Carta no envelope: 3 passos, QR Code e telefone
    B->>V: Push e WhatsApp: cartão chegou + vídeo de 1 minuto
    alt Desbloqueia no app
        V->>B: Toca em Desbloquear na tela inicial
    else App não abre
        V->>B: Liga para 0800 000 0001 ou vai à loja
    end
    B->>V: Push e WhatsApp: cartão desbloqueado
    opt Função crédito pausada
        B->>V: Push e SMS: motivo e o que fazer
    end
```

Se o cliente não desbloquear em 7 dias, entra o lembrete do dia 7.

## 3. Mensagens

### 3.1 Cartão do benefício (Dona Cida)

| Momento | WhatsApp | SMS (sem acento, até 160 caracteres) |
|---|---|---|
| Envio | Cida, seu cartão do benefício foi enviado e chega em até 10 dias. 📬 Para desbloquear, é preciso ir a uma loja do Banco Sereno com documento com foto. Quando ele chegar, a gente te ajuda a marcar a hora. Não pediu este cartão? Toque em **Não pedi**. [Botões: Acompanhar entrega · Não pedi] | Banco Sereno: Cida, seu cartao do beneficio foi enviado. Para desbloquear, va a uma loja com documento com foto. Duvidas: 0800 000 0002 |
| Entrega | Cida, seu cartão chegou! 🎉 Veja neste vídeo de 1 minuto como desbloquear. Depois é só marcar a hora na loja. [Vídeo] [Botões: Marcar hora · Ligar 0800 000 0002] | Banco Sereno: Cida, seu cartao chegou. Ligue 0800 000 0002 para marcar hora na loja que desbloqueia. Leve documento com foto. |
| Dia 7 sem desbloqueio | Cida, seu cartão ainda está bloqueado. Quer marcar a hora na loja agora? É rápido. [Botões: Marcar hora · Não consigo ir] | Banco Sereno: Cida, seu cartao ainda esta bloqueado. Marque hora na loja pelo 0800 000 0002. O atendimento e rapido. |
| Horário marcado | Pronto, Cida! Sua hora está marcada: **Loja Centro**, Rua das Flores, 120. **Sexta, 12/12, às 10h.** Leve o cartão e um documento com foto. [Botões: Ver no mapa · Remarcar] | Banco Sereno: Cida, marcado! Loja Centro, R. das Flores 120, dia 12/12 as 10h. Leve o cartao e documento com foto. |
| Véspera | Cida, amanhã às 10h você vai à Loja Centro. Leve o cartão e um documento com foto. [Botões: Confirmar · Remarcar] | Banco Sereno: Cida, amanha as 10h na Loja Centro. Leve o cartao e documento com foto. Remarcar: 0800 000 0002 |
| Desbloqueado | Seu cartão está desbloqueado, Cida! Na primeira compra, use o chip e a senha que você criou. | Banco Sereno: Cida, cartao desbloqueado! Na primeira compra, use o chip e a senha que voce criou. |
| "Não consigo ir" | Tudo bem, Cida. Um familiar pode ajudar com uma procuração. Ligue no 0800 000 0002 que explicamos o que é preciso. | |

### 3.2 Cartão do empréstimo (Seu Valdir)

| Momento | Push do app | WhatsApp | SMS |
|---|---|---|---|
| Envio | Seu cartão foi enviado. Não pediu? Toque aqui. | Valdir, seu cartão de crédito foi enviado e chega em até 10 dias. Quando chegar, você desbloqueia no app, na tela inicial. Não pediu este cartão? Toque em **Não pedi**. [Botões: Acompanhar · Não pedi] | Banco Sereno: Valdir, seu cartao foi enviado. Ao chegar, desbloqueie no app. Nao pediu este cartao? Ligue 0800 000 0001 |
| Entrega | Seu cartão chegou! Desbloqueie agora. | Valdir, seu cartão chegou! Abra o app e toque em **Desbloquear**, logo na tela inicial. Veja como no vídeo. [Vídeo] [Botões: Abrir o app · O app não abre] | Banco Sereno: Valdir, seu cartao chegou. Desbloqueie no app, na tela inicial. Se o app falhar: 0800 000 0001 ou uma loja. |
| Dia 7 sem desbloqueio | Seu cartão ainda está bloqueado. Leva 2 minutos. | Valdir, seu cartão ainda está bloqueado. Leva 2 minutos no app. Se o app não abrir, ligue 0800 000 0001. | Banco Sereno: Valdir, seu cartao ainda esta bloqueado. Abra o app ou ligue 0800 000 0001. Leva 2 minutos. |
| "O app não abre" | | Sem problema. Você pode desbloquear pelo telefone 0800 000 0001, com o cartão e o CPF em mãos, ou em qualquer loja, com documento com foto. | |
| Desbloqueado | Cartão desbloqueado. Boas compras! | Pronto, Valdir! Cartão desbloqueado. Na primeira compra, use o chip e a senha. | |
| Função crédito pausada | O crédito do cartão está pausado. Veja o motivo. | Valdir, o crédito do seu cartão está pausado porque há uma parcela em atraso. Quando ela for paga, o crédito volta em até 2 dias. O débito continua funcionando. [Botões: Ver parcela · Falar com a gente] | Banco Sereno: Valdir, a funcao credito esta pausada por parcela em atraso. Pague e ela volta em ate 2 dias. Ajuda: 0800 000 0001 |
| Cancelado por "não pedi" | | Cancelamos o cartão final 4821, como você pediu. Nenhuma cobrança será feita. | Banco Sereno: Valdir, cancelamos o cartao final 4821 como voce pediu. Nenhuma cobranca sera feita. |

O prazo de 2 dias para o crédito voltar é ilustrativo. A regra real do banco não é pública.

## 4. Carta do envelope

**Direção visual, escolhida pelo dono do estudo:** uma carta que parece correspondência pessoal, não documento bancário. A referência foi uma foto de envelopes com estampa botânica no interior (lavanda, azul-claro, preto e kraft) e uma carta em papel creme, com caligrafia e pequenos ornamentos. A foto não entra no repositório, por ser de terceiros.

**Como a direção vira regra de legibilidade:** a caligrafia fica só na saudação ("Cida, seu cartão chegou!"). Os passos, o telefone e o plano B ficam em letra grande e sem serifa, porque letra cursiva é mais difícil de ler para quem tem baixa visão.

**Estrutura da frente:**

```mermaid
flowchart TB
    A["Saudação em caligrafia<br/>com o primeiro nome"] --> B["3 passos numerados,<br/>um desenho por passo"]
    B --> C["Telefone do cartão<br/>em destaque"]
    C --> D["Plano B em uma frase"]
    D --> E["Não pediu este cartão?"]
```

**Verso:** como criar e guardar a senha, aviso de segurança ("o banco nunca pede a senha por telefone") e, só no cartão do empréstimo, o QR Code para abrir o app.

**Rascunhos** (primeira ideia, o desenho final fica para o protótipo):

| Cartão do benefício | Cartão do empréstimo |
|---|---|
| ![Rascunho da carta do cartão do benefício](../img/pecas/carta-beneficio.svg) | ![Rascunho da carta do cartão do empréstimo](../img/pecas/carta-emprestimo.svg) |

**Ideia para o envelope, a evoluir no protótipo:** o interior do envelope com estampa botânica que repete, no meio das folhas, a instrução do cartão ("ligue 0800 000 0002 · marque a hora · vá à loja"). Mesmo que a carta se perca, o envelope lembra o que fazer. A cor do envelope muda por tipo de cartão: lavanda para o benefício, azul-claro para o empréstimo. A instrução fica legível e explícita, não escondida: é um reforço, não uma mensagem oculta.

| Interior, cartão do benefício | Interior, cartão do empréstimo |
|---|---|
| ![Rascunho do interior do envelope do cartão do benefício](../img/pecas/envelope-beneficio.svg) | ![Rascunho do interior do envelope do cartão do empréstimo](../img/pecas/envelope-emprestimo.svg) |

## 5. Vídeo pelo WhatsApp

Um vídeo de cerca de 1 minuto por tipo de cartão, enviado na entrega. Vertical, com legenda grande e narração calma.

| Tempo | Cartão do benefício | Cartão do empréstimo |
|---|---|---|
| 0 a 10 s | "Oi! Seu cartão do Banco Sereno chegou. Vamos desbloquear juntos?" | Igual |
| 10 a 25 s | "Passo 1: ligue para o número que está na carta e escolha a loja e a hora." | "Passo 1: abra o app. O cartão aparece logo na tela inicial." |
| 25 a 40 s | "Passo 2: no dia marcado, leve o cartão e um documento com foto." | "Passo 2: toque em Desbloquear, confirme os números do cartão e crie a senha." |
| 40 a 52 s | "Passo 3: na loja, você confirma sua digital e cria a senha." | "Se o app não abrir, ligue para o número da carta ou vá a uma loja." |
| 52 a 60 s | "Pronto! Use o chip e a senha nas compras. O banco nunca pede sua senha." | Igual |

## 6. Áudio nas telas do app

Cada tela tem um botão **Ouvir** no topo, que lê o título, o texto principal e o botão de ação, nessa ordem. Exemplo da tela inicial com cartão a desbloquear:

> "Olá, Valdir. Seu cartão de crédito chegou e está bloqueado. Para usar, toque no botão Desbloquear cartão, no meio da tela. Se preferir, ligue para zero oitocentos, zero zero zero, zero zero zero um."

| Regra do áudio | Por quê |
|---|---|
| Números ditos em grupos ("zero oitocentos, zero zero zero...") | Fácil de anotar |
| Diz onde está o botão ("no meio da tela") | Quem ouve também precisa achar o botão |
| Nunca lê senha, saldo ou número completo do cartão | Segurança: o áudio pode ser ouvido por outras pessoas |

## 7. Limites

- **Textos não testados com pessoas.** O próximo passo seria um teste de compreensão com idosos, previsto no plano de experimento.
- **WhatsApp com botões exige modelos de mensagem aprovados** pela Meta, com regras de conteúdo e custo por conversa.
- **Prazos e regras são ilustrativos**: entrega em até 10 dias, crédito de volta em até 2 dias.
- **Rascunhos visuais** são ideias de direção. O desenho final é do entregável de peças físicas.
