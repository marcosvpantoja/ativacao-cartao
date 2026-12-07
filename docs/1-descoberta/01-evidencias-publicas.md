# Pesquisa 1: evidências públicas

Levantamento de 05/12/2026, só com fontes públicas. Nenhum dado interno do banco foi usado.

## Resumo

| # | Achado | Força da evidência | O que muda no case |
|---|---|---|---|
| 1 | As instruções de desbloqueio se contradizem entre canais: a cartilha manda ligar, o banco responde que é pelo app, clientes relatam que a central manda ir à loja | Média: documento oficial + relatos públicos lidos por trechos de busca | Nova hipótese: o problema não é só o fluxo do app, é a instrução inconsistente entre canais |
| 2 | Há casos em que o cartão não aparece no app por marcação interna, e o desbloqueio só acontece na loja | Fraca: um relato com resposta do banco | Parte dos casos não tem solução no app por regra, não por usabilidade |
| 3 | A função crédito é bloqueada quando há atraso em qualquer operação de crédito | Média: respostas do banco em relatos | "Não consigo usar o cartão" mistura desbloqueio com bloqueio por política; o case precisa separar os dois |
| 4 | Cerca de 1,7 milhão dos 8,3 milhões de clientes ativos recebem o benefício do INSS no banco (cerca de 20%) | Forte: imprensa sobre o balanço do 3T26 | Corrige a premissa de que a maioria da base é INSS. O consignado é o produto central, mas quem recebe o benefício no banco é uma parte |
| 5 | "Desbloqueio" tem dois sentidos para o público do INSS: desbloquear o cartão e desbloquear o benefício para empréstimos no Meu INSS | Forte: documentação do INSS | Hipótese de confusão de termos para essa persona |
| 6 | O banco emite mais de um tipo de cartão: múltiplo (débito e crédito), consignado e consignado de benefício | Forte: documentos do banco | O fluxo de desbloqueio pode variar por tipo; o case precisa escolher um |
| 7 | A tela inicial do app prioriza crédito e não mostra o cartão | Média: imagem de divulgação, data desconhecida | Reforça a hipótese de falta de orientação ao receber o cartão |

## 1. Canais de desbloqueio em contradição

- **Cartilha oficial do cartão consignado e de benefício consignado:** "Realize o desbloqueio do seu cartão ligando para o número 0800.730.0003." Guias de terceiros (Mobills, iDinheiro) repetem o mesmo número.
- **Respostas do banco no Reclame Aqui:** o desbloqueio "deve ser realizado diretamente pelo titular da conta, através do aplicativo".
- **Relatos de clientes no Reclame Aqui:** um cliente diz que o app não oferecia a opção e que a agência também não resolvia. Outro recebeu da central a informação de que o desbloqueio era feito "somente na loja".
- **Central de ajuda do banco no Reclame Aqui:** tem um vídeo "Como desbloquear cartão". O conteúdo não foi aberto.

**Duas fontes oficiais, duas instruções:**

![Print da FAQ oficial do banco: com conta digital, desbloqueio pelo app com o QR Code da correspondência; demais clientes, telefone ou loja](../img/prints/faq-desbloqueio.png)

*Print da FAQ oficial do banco (PDF público, arquivo de 2022, página 15).*

![Print da cartilha do cartão consignado: desbloqueio ligando para 0800.730.0003](../img/prints/cartilha-desbloqueio.png)

*Print da cartilha do cartão consignado e de benefício consignado (PDF público de 2024, página 4).*

```mermaid
flowchart LR
    C(["Cliente com o<br/>cartão na mão"])
    C --> T["Cartilha oficial:<br/>ligue 0800"]
    C --> A["Resposta do banco:<br/>pelo aplicativo"]
    C --> L["Central, segundo clientes:<br/>só na loja"]
    T -.-> X{"Qual vale para<br/>o meu cartão?"}
    A -.-> X
    L -.-> X
```

Leitura: são três canais (telefone, app, loja) com instruções diferentes, conforme o documento ou o atendente. Para um cliente com pouca familiaridade digital, a instrução errada vira uma ida desnecessária à loja ou uma ligação a mais.

Limites: as páginas do Reclame Aqui bloquearam a leitura automática (erro 403). Os trechos vêm dos resultados de busca, sem data, cidade nem perfil confirmados. Os relatos vão de 2019 a 2026, e a cartilha pode se referir só ao cartão consignado.

## 2. Cartão invisível no app

Em um relato, o banco explicou que um cartão reemitido não aparecia no app porque uma dívida do cliente tinha sido cedida a uma recuperadora de crédito, e uma política interna impede a visualização. O desbloqueio teve de ser feito na loja.

## 3. Bloqueio da função crédito por política

Em respostas do banco, a função crédito é bloqueada sempre que há atraso em qualquer operação de crédito. A liberação exige empréstimos e fatura em dia e, quando o benefício foi retirado do banco, três meses seguidos de benefício mantido. Em outro caso, a função voltou depois da quitação de um atraso de 8 dias.

## 4. Perfil da base

- 8,3 milhões de clientes ativos em setembro de 2026, alta de 29,4% em um ano. Cliente ativo é quem tem ao menos um produto ativo no fim do trimestre.
- Cerca de 1,7 milhão de aposentados e pensionistas recebem o benefício por uma conta no banco.
- Participação de 10,0% no consignado do INSS em setembro de 2026, a primeira vez acima de dois dígitos.
- O banco descreve a jornada como "pensada também para clientes que não são nativos digitais".
- Analistas do BTG apontam uma base de clientes relativamente vulnerável.

## 5. Dois sentidos de "desbloqueio" para o público do INSS

O INSS permite bloquear ou desbloquear o benefício para empréstimos pelo Meu INSS. É um processo diferente do desbloqueio do cartão. As regras do INSS dizem ainda que a compra com chip e senha não depende do desbloqueio do benefício.

## 6. Tipos de cartão

O banco tem condições gerais separadas para o cartão múltiplo (débito e/ou crédito) e para o cartão consignado e o cartão consignado de benefício do INSS. A segunda via é pedida pela Central de Atendimento (3004 2221 nas capitais, 0800 602 0022 nas demais localidades).

## 7. Imagens analisadas

Duas imagens públicas, analisadas em 05/12/2026. Não foram copiadas para o repositório, por serem material do banco.

**Tela inicial do app** (arquivo de tutorial de Open Finance, data e versão desconhecidas):
- O banner "Traga seu benefício e tenha crédito liberado hoje" e a pessoa de exemplo, uma mulher mais velha, indicam o público do INSS.
- Dos 13 atalhos, 7 são de crédito (empréstimos, consignado, FGTS, propostas). O cartão só aparece na aba "Cartões" da barra inferior, sem aviso de cartão a desbloquear.
- O ícone de chat com o atendimento fica sempre visível no topo.
- Letras e ícones grandes, com rótulos explícitos: o problema provável é encontrar a tarefa, não ler a tela.

**Foto do cartão** (imagem de divulgação):
- Mastercard com chip e pagamento por aproximação. A primeira compra costuma pedir chip e senha, um segundo obstáculo depois do desbloqueio.
- Validade 02/27, o que sugere uma foto de 2021 ou 2022.
- O envelope aparece ao fundo. O que vem escrito nele, o primeiro ponto de contato do desbloqueio, é desconhecido.

## 8. Reputação e satisfação

- Reclame Aqui: nota média de 8,4 de 10 nos últimos seis meses e 90,5% de reclamações resolvidas.
- NPS de 78, divulgado pelo próprio banco no 3T26.

## Fontes

- [Finsiders, 14/08/2026: Agibank pisa no acelerador do INSS, mas trava no freio dos custos](https://finsidersbrasil.com.br/bancos-digitais/agibank-pisa-no-acelerador-do-inss-mas-trava-no-freio-dos-custos/)
- [Finsiders, 13/11/2026: Agibank já fatura do aposentado sem emprestar](https://finsidersbrasil.com.br/bancos-digitais/agibank-ja-fatura-do-aposentado-sem-emprestar-mas-credito-mais-rentavel-continua-empacado/)
- [Letsmoney, 12/11/2026: Agi lucra R$ 276 mi e leva originação a R$ 10,2 bi no 3º tri](https://www.letsmoney.com.br/credito/agi-originacao-lucro/)
- [Investing.com: transcrição da teleconferência do 3T26](https://www.investing.com/news/transcripts/earnings-call-transcript-agi-inc-posts-strong-q3-2026-profit-growth-93CH-5020027)
- [Agibank: cartilha do cartão consignado e de benefício consignado](https://static.agibank.com.br/web_public/site/CARTILHA+CARTAO+CONSIGNADO+E+BENEFICIO+CONSIGNADO.pdf)
- [Agibank: condições gerais do cartão múltiplo](https://static.agibank.com.br/web_public/site/CONDI%C3%87%C3%95ES+GERAIS+DO+CART%C3%83O+M%C3%9ALTIPLO+(D%C3%89BITO+EOU+CR%C3%89DITO).pdf)
- [Agibank: condições gerais do cartão consignado e do cartão consignado de benefício](https://static.agibank.com.br/web_public/site/CONDI%C3%87%C3%95ES+GERAIS+DO+CART%C3%83O+CONSIGNADO+E+CART%C3%83O+CONSIGNADO+DE+BENEF%C3%8DCIO+INSS.pdf)
- [Reclame Aqui: Desbloquear cartão](https://www.reclameaqui.com.br/agibank/desbloquear-cartao_K2YY2yYLJKufTWSi/)
- [Reclame Aqui: Desbloqueio cartão](https://www.reclameaqui.com.br/agibank/desbloqueio-cartao_X5LESPBTEy0guPKz/)
- [Reclame Aqui: Desbloqueio de cartão](https://www.reclameaqui.com.br/agibank/desbloqueio-de-cartao_txfNjP9WR_6UHrnC/)
- [Reclame Aqui: Cartão bloqueado](https://www.reclameaqui.com.br/agibank/cartao-bloqueado_42414886/)
- [Reclame Aqui: página da empresa](https://www.reclameaqui.com.br/empresa/agibank/)
- [Mobills: Cartão Agibank](https://www.mobills.com.br/blog/cartao-de-credito/cartao-agibank/)
- [INSS: passo a passo de desbloqueio do benefício](https://www.gov.br/inss/pt-br/centrais-de-conteudo/imagens/Passoapassodesbloqueiocomcontabancria.pdf)
