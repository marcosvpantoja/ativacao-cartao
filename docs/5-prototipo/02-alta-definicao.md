# Protótipo, etapa 2: alta definição

As 18 telas dos [wireframes](01-wireframes.md), montadas com os componentes do [design system](../4-design-system/design-system.md) e navegáveis de verdade. O protótipo está em [`index.html`](index.html). Para abrir: `python3 scripts/servir.py` e acessar `http://localhost:8765/5-prototipo/index.html`.

```mermaid
flowchart LR
    W["Wireframes<br/>ordem, texto e botões"] --> D["Design system<br/>tokens e 13 componentes"] --> P["Alta definição<br/>7 fluxos navegáveis"]
    P --> T(["Próximo: teste com clientes"])
```

## O que funciona

| Recurso | Como |
|---|---|
| Dois tipos de cartão | Troca entre empréstimo (Seu Valdir) e benefício (Dona Cida); telas, cores, telefone e botão principal mudam |
| Os 7 fluxos | Do aviso de entrega ao cartão funcionando, cancelado ou com hora marcada |
| Estado do cartão | Bloqueado, com hora marcada, ativo ou cancelado; a tela "Meu cartão" e a tela inicial acompanham |
| Validação | Final do cartão em quatro casas e senha de 4 números, digitada uma vez e não óbvia |
| Erro com saída | Na segunda falha dos dados, ligar para o telefone do cartão vira o botão principal |
| Ouvir | Lê o título e a instrução de cada tela em português; nunca lê senha nem número completo |
| Retomada | O lembrete do dia 7 volta para o passo em que a pessoa parou |
| Painel de apoio | Ao lado do aparelho: atalho para cada tela, o que a tela resolve e como testar |

## Fluxo 1: chegada do cartão

![Chegada do cartão](../img/prototipo/fluxo-1-chegada.png)

## Fluxo 2: desbloqueio no app (empréstimo)

![Desbloqueio](../img/prototipo/fluxo-2-desbloqueio.png)

## Fluxo 3: marcar hora na loja (benefício)

![Marcar hora](../img/prototipo/fluxo-3-marcar-hora.png)

## Fluxo 4: plano B

![Plano B](../img/prototipo/fluxo-4-plano-b.png)

## Fluxo 5: status com motivo

![Status](../img/prototipo/fluxo-5-status.png)

## Fluxo 6: não pedi este cartão

![Não pedi](../img/prototipo/fluxo-6-nao-pedi.png)

## Fluxo 7: lembrete do dia 7

![Lembrete](../img/prototipo/fluxo-7-lembrete.png)

## O que mudou dos wireframes para cá

| Ponto | Wireframe | Alta definição | Motivo |
|---|---|---|---|
| Tela inicial | Lista simples | Bloco verde-profundo com a saudação e o botão principal em menta | O passo principal ganha peso; o resto fica abaixo |
| Tela inicial do benefício depois de marcar | Não existia | Mostra "Sua hora está marcada" e o botão para ver | A tela inicial precisa refletir o estado |
| Senha | Senha e repetição | Quatro casas, digitada uma vez, com "Mostrar os números"; recusa as óbvias | Menos digitação para a terceira idade |
| Dados do passo 1 | Final do cartão e CPF | Só o final do cartão, com teclado na tela | O app já sabe quem é o cliente |
| Cartão cancelado | Igual ao ativo | Aparece em cinza | O estado não depende só da etiqueta |
| Plano B do empréstimo | "Ir a uma loja" como botão | "Tentar de novo no app" como botão; a loja vira aviso | O telefone e o app resolvem antes da loja |

## Como foi conferido

Os sete fluxos foram percorridos no navegador por um roteiro automático de 24 passos, incluindo os erros de dados e de senha, sem nenhum erro de código. As imagens deste documento vêm desse roteiro.

A análise de usabilidade e as simplificações estão em [`03-usabilidade.md`](03-usabilidade.md).

## Limites

- Não foi testado com clientes. É o que falta para saber se os textos e os passos funcionam com o público do estudo.
- O áudio usa a voz do navegador, que varia de aparelho para aparelho.
- "Ligar agora" abre o discador com um número fictício.
- Não há login, e nada do que se digita é enviado ou guardado.
- Feito para a largura de um celular; não há versão para tablet.
