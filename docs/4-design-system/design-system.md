# Design system do Ágil

As peças e as regras para montar as telas do app. Deriva do [livro de marca](../3-marca/livro-de-marca.md) e fecha o que ele deixou em aberto. Página viva em [`index.html`](index.html); tokens e componentes em [`agil.css`](agil.css).

```mermaid
flowchart LR
    M["Livro de marca<br/>cores · fontes · símbolo · foto"] --> T["Tokens<br/>cor por função · texto · espaço · raio · toque"]
    W["Wireframes<br/>18 telas, 7 fluxos"] --> C["13 componentes"]
    T --> C --> P["Protótipo em alta definição"]
```

## Princípios

1. **Um passo por tela.** Uma pergunta, uma ação principal.
2. **Sempre há saída.** Toda tela de tarefa leva ao telefone do cartão ou à loja.
3. **Grande e legível.** Texto de 18 px, toque de 56 px, contraste alto.

## Cores por função

| Função | Token | Cor | Contraste |
|---|---|---|---|
| Ação em fundo claro | `--acao` | `#003734` | Texto branco 12,8:1 |
| Ação em fundo escuro | `--acao-escuro` | `#40FFBC` | Texto Profundo 10,2:1 |
| Texto | `--texto` | `#001410` | Sobre Branco 18,5:1 |
| Texto suave | `--texto-suave` | `#35524D` | Sobre Branco 8,3:1 |
| Fundo suave | `--fundo-suave` | `#D2FCE3` | |
| Sucesso | `--sucesso` | `#0A6B4B` | Sobre Branco 6,4:1 |
| Erro (novo) | `--erro` | `#B42318` | Sobre Branco 6,4:1 |
| Atenção (novo) | `--atencao` | `#7A4B00` | Sobre o fundo `#FFF1CC` 6,6:1 |

Proibido: Menta com texto sobre fundo claro (1,3:1) e Branco sobre Progresso (2,2:1).

## Texto e medidas

| Estilo | Tamanho | Uso |
|---|---|---|
| Destaque | 32 px, Archivo Expandida | Tela inicial e confirmações |
| Título | 24 px, Archivo Expandida | Título de cada passo |
| Subtítulo | 20 px, Poppins semibold | Destaque dentro da tela |
| Corpo | 18 px, Poppins regular | Texto e botões; mínimo para instrução |
| Apoio | 16 px | Rótulos e dicas |
| Mínimo | 14 px | Só etiquetas e contadores |

Espaços: 4, 8, 12, 16, 24, 32 e 48 px. Raio: 12 px em campos, 20 px em blocos, pílula em botões. Toque: 56 px no principal, 48 px no mínimo.

## Componentes

Quinze: botão (principal, secundário, perigo, texto), campo de texto, opção de escolha, barra de passos, etiqueta de estado, cartão (dois tipos), bloco de telefone, aviso (sucesso, erro, atenção, informação), barra do topo, botão Ouvir, lista, notificação, foto, casas de dígito e teclado de números.

![Botões e campos](../img/design-system/componentes-1.png)

![Opções, cartões, avisos](../img/design-system/componentes-2.png)

## Anatomia da tela

![Anatomia da tela](../img/design-system/anatomia-da-tela.png)

Topo fixo, progresso, título, no máximo dois campos ou três opções, uma ação principal e uma saída para a ajuda.

## Decisões que o livro de marca deixou em aberto

| Questão | Decisão | Motivo |
|---|---|---|
| Cor de erro e de atenção | Vermelho `#B42318` e âmbar `#7A4B00` | A paleta só tinha verdes; o app precisa sinalizar erro e bloqueio |
| Fonte do texto | Poppins regular, 18 px no mínimo | Mantém a marca; o peso fino do livro não entra no app |
| Botão principal em fundo claro | Verde-profundo com texto branco | Menta sobre branco não tem contraste |
| Verde de sucesso | `#0A6B4B`, mais escuro que o Progresso | O Progresso da marca não passa em texto |

## Limites

- Cores novas, tamanhos e áreas de toque são propostas ainda não testadas com clientes.
- Não há modo escuro nem versão para tablet.
- Banco fictício de estudo de caso.
