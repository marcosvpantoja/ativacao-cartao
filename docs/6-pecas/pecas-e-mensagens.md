# Peças físicas e mensagens

O que chega às mãos e ao celular do cliente: a carta, o envelope, os avisos e o vídeo. É o segundo dos três entregáveis do estudo. A página com todas as peças está em [`index.html`](index.html). Os textos nasceram em [`03-textos-ao-cliente.md`](../2-solucao/03-textos-ao-cliente.md) e os critérios em [`04-especificacao-avisos-carta-video.md`](../2-solucao/04-especificacao-avisos-carta-video.md).

```mermaid
flowchart LR
    E["Envio<br/>WhatsApp · SMS · push"] --> C["Chegada<br/>envelope e carta"]
    C --> A["Aviso de entrega<br/>com o vídeo"]
    A --> D{"Desbloqueou<br/>em 7 dias?"}
    D -- "sim" --> F(["Cartão funcionando"])
    D -- "não" --> L["Lembrete do dia 7<br/>um por semana, até o dia 30"]
    L --> F
    E -. "não pedi" .-> N(["Cancelado, sem cobrança"])
    A -. "não pedi" .-> N
    L -. "não pedi" .-> N
```

## 1. Carta do envelope

Uma folha, frente e verso. A cor da faixa é a cor do cartão.

**Cartão do benefício**

![Carta do benefício](../img/pecas/carta-ben.png)

**Cartão do empréstimo**

![Carta do empréstimo](../img/pecas/carta-emp.png)

| Parte | O que diz | Por quê |
|---|---|---|
| Saudação | "Cida, seu cartão chegou." | Primeiro nome, como no app |
| Três passos | Um número grande e uma frase por passo | Responde "o que eu faço agora?" |
| Telefone | Só o do tipo de cartão, em destaque | Regra única |
| Plano B | Uma frase | Ninguém fica sem saída |
| "Não pediu este cartão?" | "Nenhuma cobrança será feita." | Súmula 532 do STJ |
| Verso | Senha, aviso de segurança e o que levar ou o código do app | A frente fica só com a ação |

## 2. Envelope

![Envelope do benefício](../img/pecas/env-ben.png)

![Envelope do empréstimo](../img/pecas/env-emp.png)

À esquerda, a frente do envelope fechado: discreta, sem dizer que há um cartão dentro. À direita, o envelope aberto visto por trás: a aba levantada e o forro levam o padrão do raio, que repete a instrução e o telefone. Assim o envelope lembra o que fazer mesmo que a carta se perca.

## 3. Mensagens

**Cartão do benefício**

![Mensagens do benefício](../img/pecas/msg-ben.png)

**Cartão do empréstimo**

![Mensagens do empréstimo](../img/pecas/msg-emp.png)

| Momento | Benefício | Empréstimo |
|---|---|---|
| Envio | WhatsApp e SMS | Push, WhatsApp e SMS |
| Entrega | WhatsApp com vídeo e SMS | Push, WhatsApp com vídeo e SMS |
| Dia 7 | WhatsApp e SMS | Push, WhatsApp e SMS |
| Apoio | "Hora marcada" | "O app não abre" |
| Não pedi | WhatsApp e SMS | WhatsApp e SMS |

Todos os SMS foram contados pelo gerador e cabem em 160 caracteres, sem acento.

## 4. Vídeo de 1 minuto

![Quadros do vídeo do benefício](../img/pecas/vid-ben.png)

![Quadros do vídeo do empréstimo](../img/pecas/vid-emp.png)

Cinco quadros por tipo de cartão, com a frase grande na tela. São o roteiro em quadros, não o vídeo gravado.

## 5. Regras de envio

| Regra | Como vale |
|---|---|
| Telefone | Sempre o do tipo de cartão do cliente |
| Horário | Nenhuma mensagem entre 20h e 8h |
| Frequência | Um lembrete por semana, no máximo, até o dia 30 |
| Dado sensível | Nenhuma peça leva senha, saldo ou número completo |
| Quem não pediu | Cartão cancelado não recebe carta, lembrete nem vídeo |
| Sem WhatsApp | O SMS leva o telefone no lugar do vídeo |
| Mesma frase em todo lugar | Carta, mensagem, vídeo e app usam as mesmas palavras |

## O que mudou em relação aos rascunhos

| Ponto | Antes | Agora | Motivo |
|---|---|---|---|
| Estilo da carta | Correspondência pessoal, com caligrafia e estampa botânica | Marca do Ágil: faixa na cor do cartão, títulos em Archivo | A marca mudou e ficou sóbria |
| Cor por tipo | Lavanda e azul-claro | Menta e verde-profundo | Paleta do livro de marca |
| Frente do envelope | Sem definição | Discreta, sem citar o cartão | Um envelope que anuncia o cartão facilita furto de correspondência |
| Passo 2 do empréstimo | "Confirme os números do cartão e o CPF" | "Confirme os 4 últimos números do cartão" | O app deixou de pedir o CPF |
| Nome nas mensagens | "Banco Ágil" | "Ágil" | Nome da marca |

## Limites

- Peças não testadas com clientes. Os prazos (10 dias, 2 minutos, 15 minutos) são ilustrativos.
- O código da carta é um desenho e não abre nada.
- Mensagens com botões no WhatsApp dependem de modelos aprovados pela plataforma e têm custo por conversa.
- O vídeo existe só como roteiro em quadros.
- O envio da carta junto com o cartão e o padrão interno do envelope dependem da gráfica e do emissor; o custo não foi estimado.
- Gerado por `scripts/gerar_pecas.py`.
