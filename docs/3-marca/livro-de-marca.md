# Livro de marca do Ágil

Banco fictício do estudo de caso. O livro completo tem 26 lâminas e está em [`index.html`](index.html); a abertura animada, em [`abertura.html`](abertura.html). Para abrir: `python3 scripts/servir.py` e acessar `http://localhost:8765/3-marca/index.html`. As lâminas também estão exportadas em [`laminas/`](laminas/).

A composição, a ordem das lâminas e a paleta seguem a referência indicada pelo dono do estudo, o projeto [Kollab, no Behance](https://www.behance.net/gallery/253620959/Kollab-Brand-Identity-Branding). O símbolo (um raio no lugar do K), o logotipo, os textos e as peças são próprios. As fotos são do Unsplash: [`creditos-imagens.md`](creditos-imagens.md).

```mermaid
flowchart LR
    E["Estratégia<br/>posicionamento · direção · mensagens"] --> I["Identidade<br/>logotipo · cores · tipografia · símbolo"]
    I --> A["Aplicação<br/>cartão · app · outdoor · loja · posts · crachá"]
```

## Capa e visão geral

![Capa](laminas/01.jpg)

![Colagem das peças](laminas/02.jpg)

## Logotipo e construção

![Logotipo](laminas/03.jpg)

![Construção do símbolo](laminas/09.jpg)

O símbolo usa duas formas encaixadas para construir um raio, com as junções internas em curva.

## Estratégia

![Manifesto](laminas/04.jpg)

![Três camadas](laminas/05.jpg)

![Propósito e pessoas](laminas/08.jpg)

## Cores e tipografia

![Cores](laminas/13.jpg)

![Tipografia](laminas/14.jpg)

| Cor | Código | Uso |
|---|---|---|
| Menta | `#40FFBC` | Símbolo, ações e destaques |
| Verde-profundo | `#003734` | Cor da marca |
| Névoa | `#D2FCE3` | Fundos claros |
| Abismo | `#001410` | Fundos mais fundos |
| Branco | `#FCFCFC` | Telas e papel |
| Progresso | `#23C48E` | Sucesso e apoio |

Títulos em Archivo Expandida, texto em Poppins. Menta nunca leva texto sobre fundo claro (contraste de 1,3:1) e branco nunca vai sobre Progresso (2,2:1).

## Aplicações

![Ícones e ícone do app](laminas/11.jpg)

![Anúncio](laminas/15.jpg)

![Site no notebook](laminas/16.jpg)

![App no celular](laminas/19.jpg)

![Cartões de visita](laminas/21.jpg)

![Posts](laminas/22.jpg)

![Quem atende](laminas/23.jpg)

![Crachá e placa](laminas/24.jpg)

## Os dois cartões do estudo

![Cartões do empréstimo e do benefício](laminas/25.jpg)

O cartão do empréstimo é verde-profundo e desbloqueia no aplicativo. O do benefício é menta e desbloqueia na loja, com hora marcada.

## Como as fotos entram

Toda foto aparece dentro de uma forma de canto arredondado (quarto de círculo, arco, pílula ou círculo), sobre cor sólida e com uma luz em diagonal. Só um retrato de estúdio é usado recortado do fundo. Cenas fotográficas com arte aplicada (tecido, outdoor) foram retiradas.

## Limites

- Tudo é fictício: banco, nomes, cargos, telefones e endereços. As pessoas das fotos são modelos de banco de imagens.
- O nome lembra uma palavra comum do mercado; antes de qualquer uso real seria preciso pesquisa de marca registrada.
- A semelhança de estrutura com a referência é proposital e está declarada. Nenhuma imagem, logotipo ou texto dela foi copiado.
- O livro usa Poppins no texto, como a referência. No aplicativo e na carta para clientes com baixa visão, a recomendação anterior de fonte de alta legibilidade e tamanho mínimo de 18 px continua valendo e precisa de teste.
- As cartas e os rascunhos antigos em `docs/img/pecas/` ainda estão na identidade anterior.
- Gerado por `scripts/gerar_livro_marca.py`, com o cabeçalho em `scripts/marca_cabeca.html`.
