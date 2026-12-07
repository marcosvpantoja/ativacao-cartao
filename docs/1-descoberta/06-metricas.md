# Etapa 1: métricas

Escrito em 05/12/2026. **Tudo nesta etapa é hipótese.** O estudo não tem dados internos do banco. A linha de base é **simulada**, ancorada nos dados das pesquisas públicas e num dado oficial do Banco Central. Ela serve para demonstrar o método. Nenhum número aqui descreve o banco de verdade.

## Por que dá para trabalhar com os dados simulados

A simulação não inventa a forma do problema. Ela foi construída para reproduzir o que as fontes reais mostram, e a verossimilhança foi checada em quatro pontos.

### 1. A mistura de barreiras reproduz a da Google Play

**Dado real:** as 165 avaliações negativas da Google Play sobre o caminho até o primeiro uso (pesquisa 3, seção 1.2), normalizadas para somar 100%. **Dado simulado:** as barreiras registradas nos 7.590 cartões enviados a quem quer o cartão.

![Barreiras na pesquisa real e na simulação, lado a lado](../img/barreiras-pesquisa-simulacao.svg)

| Barreira | Pesquisa real | Simulação | Diferença |
|---|---|---|---|
| Acesso ao app | 39% | 37% | -2 |
| Recebimento | 23% | 22% | -1 |
| Canal que não resolve (atendimento ou loja) | 18% | 21% | +3 |
| Cartão não aparece no app | 13% | 13% | 0 |
| Senha ou bloqueio por política | 6% | 7% | +1 |

**Leitura.** A maior diferença é de 3 pontos. A simulação distribui as barreiras como os clientes reais descrevem.

### 2. O peso do cartão do benefício fica entre as fontes reais

| Fonte | Peso do público do INSS ou do benefício |
|---|---|
| Base de clientes (Finsiders, 3T26) | 20% recebem o benefício no banco. **É o parâmetro da simulação** |
| Avaliações da Google Play sobre cartão | 9% citam INSS, aposentadoria, pensão ou benefício (83 de 911) |
| Reclamações lidas no Reclame Aqui | 26% envolvem INSS ou consignado (10 de 38) |
| **Simulação:** parcela das barreiras que vêm do cartão do benefício | **23%** |

**Leitura.** O peso do benefício nas barreiras simuladas (23%) fica entre o das avaliações (9%) e o das reclamações (26%). A parcela dos cartões vem de um dado real: 1,7 milhão de 8,3 milhões de clientes.

### 3. A ordem de grandeza do "cartão emitido e não usado" é real

**Dado real:** a API aberta do Banco Central informa, por trimestre, os cartões emitidos e os ativos no país. Pela definição do Banco Central, um cartão ativo teve uso recente. Vale conferir o critério exato na documentação, antes de uso formal.

![Cartões ativos sobre emitidos no Brasil, 3T26: crédito 41,3%, débito 25,4%, pré-pago 23,0%](../img/cartoes-ativos-bc.svg)

| Função | Emitidos | Ativos | Ativos sobre emitidos |
|---|---|---|---|
| Crédito | 636,5 milhões | 263,1 milhões | 41,3% |
| Débito | 626,9 milhões | 159,5 milhões | 25,4% |
| Pré-pago | 289,2 milhões | 66,5 milhões | 23,0% |

A proporção é estável: o crédito ficou entre 41% e 44% nos cinco trimestres de 3T25 a 3T26.

**Leitura.** No país, mais da metade dos cartões emitidos não está em uso. É uma medida de estoque, diferente da métrica do estudo, que acompanha uma safra de cartões por 30 dias. Mas confirma a ordem de grandeza: é normal que uma parte grande dos cartões enviados não chegue ao uso. Na simulação, **49,6% de todos os cartões enviados** e **63,2% dos enviados a quem quer o cartão** chegam ao primeiro uso em 30 dias.

### 4. A conclusão não depende de uma suposição só

As suposições de maior peso foram variadas uma a uma para ver quanto a métrica principal se move.

```mermaid
xychart-beta horizontal
    title "Primeiro uso em 30 dias por cenário (simulação, %)"
    x-axis ["Desistência alta (45%)", "Uso após desbloqueio 85%", "App do empréstimo pior (35%)", "Entrega atrasada 25%", "Base", "Entrega atrasada 8%", "App do empréstimo melhor (60%)", "Uso após desbloqueio 97%", "Desistência baixa (15%)"]
    y-axis "% dos cartões enviados a quem quer" 50 --> 70
    bar [57.5, 59.3, 61.5, 62.4, 63.2, 64.0, 67.3, 67.3, 68.6]
```

| Cenário | Total | Benefício | Empréstimo |
|---|---|---|---|
| Base | 63,2% | 67,0% | 61,9% |
| Desistência após falha: 15% / 45% | 68,6% / 57,5% | 70,4% / 61,3% | 67,9% / 56,1% |
| Uso após desbloqueio: 85% / 97% | 59,3% / 67,3% | 62,6% / 70,3% | 58,1% / 66,2% |
| Sucesso do app no empréstimo: 35% / 60% | 61,5% / 67,3% | 67,1% / 66,6% | 59,5% / 67,5% |
| Entrega atrasada: 8% / 25% | 64,0% / 62,4% | 66,9% / 66,7% | 63,0% / 60,9% |

**Leitura.** Em todos os cenários, entre 31% e 43% dos cartões enviados a quem quer não chegam ao primeiro uso. A desistência após uma falha é a suposição que mais move o resultado (11 pontos), e é a que o banco mais precisaria medir.

### Onde a simulação diverge

Entre os clientes que citam desbloqueio na Google Play (50 avaliações), o canal de apoio que não resolve é a barreira mais citada (38%), à frente do acesso ao app (14%). Na simulação, o acesso ao app aparece em 67% dos cartões com falha de desbloqueio, e o atendimento em 25%.

A divergência vem de uma escolha: a simulação foi calibrada para a visão do caminho inteiro (165 avaliações), não para a das avaliações que citam desbloqueio. Quem escreve sobre desbloqueio já chegou ao cartão e procurou ajuda. Quem trava no acesso ao app muitas vezes nem chega a falar de desbloqueio. As duas visões estão registradas, e a solução precisa cobrir as duas barreiras.

### Quanto da simulação é ancorado

| Origem do parâmetro | Parâmetros |
|---|---|
| **Dado real** | Parcela do cartão do benefício (20%); primeiro desbloqueio do benefício só na loja; falha do app dividida entre acesso e cartão que não aparece (3 para 1); senha ou bloqueio por política depois do desbloqueio (7%) |
| **Calibrado contra a pesquisa** | Atraso na entrega; sucesso do app no cartão do empréstimo; sucesso do telefone |
| **Suposição** | Volume enviado, cartões sem pedido, não entrega, titular do benefício sem app, desistência, tentativas, uso após o desbloqueio, fraude, reclamação de quem não pediu |

As suposições afetam o nível da métrica (seção 4), mas não a forma do problema, que vem dos dados reais (seções 1 e 2).

---

## Métrica principal

**Primeiro uso em até 30 dias**

> Percentual dos cartões enviados a clientes que querem o cartão que têm a primeira transação em até 30 dias do envio.

| Elemento | Definição |
|---|---|
| Denominador | Cartões **enviados** no período a clientes que querem o cartão |
| Numerador | Desses, os que têm a primeira transação (compra ou saque) em até 30 dias do envio |
| Quem quer o cartão | Cartão do benefício do INSS (o titular precisa dele para receber) e cartão pedido pelo cliente. Cartões enviados junto com o empréstimo sem pedido ficam fora e entram numa proteção |
| Janela | 30 dias a partir do envio |
| Recortes obrigatórios | Por tipo de cartão: benefício do INSS e múltiplo ou consignado do empréstimo |

**Por que "enviados" e não "entregues".** O recebimento é 27% das queixas negativas sobre o caminho até o primeiro uso (pesquisa 3). Contar a partir da entrega deixaria de fora quem nunca recebeu ou recebeu tarde.

**Por que só quem quer o cartão.** Parte dos clientes de empréstimo recebe o cartão sem ter pedido (persona Seu Valdir). Se entrassem no denominador, a métrica subiria empurrando cartão para quem não quer, num público que já reclama de venda casada.

## Árvore de métricas

```mermaid
flowchart TD
    P["Primeiro uso em até 30 dias<br/>(principal)"]
    P --> A1["Recebimento<br/>% entregues em até 10 dias"]
    P --> A2["Acerto de canal<br/>% desbloqueados no primeiro canal tentado"]
    P --> A3["Tempo até o primeiro uso<br/>mediana de dias desde o envio"]
    P --> A4["Esforço<br/>contatos humanos por cartão ativado"]
    P --> A5["Idas à loja sem solução"]
    P -.-> G1["Proteção: fraude e contestação<br/>nos primeiros 30 dias"]
    P -.-> G2["Proteção: reclamações de<br/>cartão não solicitado"]
    P -.-> G3["Proteção: CSAT após o desbloqueio"]
```

Cada métrica de apoio corresponde a uma frente de solução:
- **Recebimento:** caminho guiado, que avisa quando o cartão chega e o que fazer.
- **Acerto de canal:** regra única por tipo de cartão.
- **Esforço e idas à loja sem solução:** regra única e caminho guiado.
- **Tempo até o primeiro uso:** motivo do bloqueio e caminho para familiar e procurador.

## Métricas de apoio e proteções

| Métrica | Papel | Definição | Por que existe |
|---|---|---|---|
| Recebimento em até 10 dias | Apoio | % dos cartões enviados entregues em até 10 dias | Recebimento é 27% das queixas do caminho |
| Acerto de canal na primeira tentativa | Apoio | % dos desbloqueios feitos no primeiro canal tentado | Mede o "não sabem qual canal desbloqueia" |
| Tempo até o primeiro uso | Apoio | Mediana de dias do envio à primeira transação | Mostra se o caminho ficou mais curto, não só mais frequente |
| Contatos humanos por cartão ativado | Apoio | Ligações e visitas à loja dividido pelos cartões com primeiro uso | Liga a solução à pressão de eficiência do banco |
| Idas à loja sem solução | Apoio | Visitas que terminam sem desbloqueio | A dor mais cara para a persona principal |
| Fraude e contestação em 30 dias | Proteção | % dos cartões ativados com fraude ou contestação | Um caminho mais fácil não pode abrir porta para fraude, num público vulnerável |
| Reclamações de cartão não solicitado | Proteção | % dos clientes que receberam sem pedir e reclamaram | Impede que a ativação seja empurrada |
| CSAT após o desbloqueio | Proteção | Satisfação de quem concluiu o desbloqueio, de 1 a 5 | Substitui o "NPS após a tarefa" do rascunho, que na prática é CSAT |

## Linha de base simulada

**Como foi gerada.** O script [`scripts/simular_baseline.py`](../../scripts/simular_baseline.py) simula 10.000 cartões enviados em um mês, cartão a cartão:
1. Entrega, no prazo ou com atraso.
2. Primeiro canal tentado, que varia com o tipo de cartão e com o cliente ter ou não app.
3. Sucesso ou falha em cada canal.
4. Desistência.
5. Primeiro uso.

O resultado está em [`data/sintetico/baseline.csv`](../../data/sintetico/baseline.csv). A semente é fixa, e o script também roda a análise de sensibilidade.

### Funil simulado

**Caminho dos dados:** 10.000 enviados → 7.590 a quem quer o cartão → até o primeiro uso.

![Linha de base simulada: 7.590 enviados a quem quer, 7.265 entregues, 5.841 desbloqueados, 4.799 com primeiro uso](../img/linha-de-base.svg)

| Etapa | Cartões | % da etapa anterior |
|---|---|---|
| Enviados (todos) | 10.000 | |
| Enviados a quem quer o cartão | 7.590 | 76% |
| Entregues em até 30 dias | 7.265 | 96% |
| Desbloqueados | 5.841 | 80% |
| Primeiro uso em até 30 dias | 4.799 | 82% |

**Onde os 2.791 que não chegaram ao uso ficaram:**
- 1.424 tentaram e não desbloquearam.
- 1.042 desbloquearam e não usaram em 30 dias (inclui senha ou bloqueio por política).
- 325 não receberam o cartão.

### Resultado por tipo de cartão

| Métrica | Total | Cartão do benefício | Cartão do empréstimo |
|---|---|---|---|
| Cartões enviados a quem quer | 7.590 | 2.010 | 5.580 |
| **Primeiro uso em até 30 dias** | **63,2%** | 67,0% | 61,9% |
| Acerto de canal na primeira tentativa | 51,7% | 63,3% | 47,5% |
| Mediana de dias até o primeiro uso | 15 | 15 | 15 |
| Contatos humanos por cartão ativado | 1,05 | 1,50 | 0,88 |
| Idas à loja sem solução | 467 | 183 | 284 |
| Fraude e contestação em 30 dias | 0,4% | 0,2% | 0,4% |
| Reclamações de cartão não solicitado | 5,2% de 2.410 | | |

**Leitura.**
- Na simulação, mais de 1 em cada 3 cartões enviados a quem quer não chega ao uso em 30 dias.
- O cartão do benefício gera **70% mais contatos humanos** por cartão ativado (1,50 contra 0,88).
- O cartão do empréstimo erra mais o canal na primeira tentativa (48% de acerto), porque o app falha no acesso.

### Parâmetros da simulação

**E** = dado real. **C** = calibrado contra a pesquisa. **S** = suposição declarada.

| Parâmetro | Valor | Tipo | Base |
|---|---|---|---|
| Cartões enviados no mês | 10.000 | S | Escala para demonstração |
| Parcela do cartão do benefício | 20% | E | 1,7 milhão de 8,3 milhões de clientes recebem o benefício no banco (Finsiders, 13/11/2026) |
| Cartões do empréstimo enviados sem pedido | 30% | S | Relatos qualitativos; 1,9% das avaliações sobre cartão citam cartão não pedido, mas isso não mede a população |
| Cartão não entregue em 30 dias | 4% | S | |
| Cartão entregue com atraso (15 a 25 dias) | 15% | C | Calibrado para o recebimento pesar cerca de 23% das barreiras |
| Titular do benefício sem conta e sem app | 50% | S | Relato de cartão do benefício sem app para quem não tem conta |
| Primeiro desbloqueio do benefício | Sucesso de 90% na loja, 10% no app e 5% no telefone | E | Resposta do banco: o primeiro desbloqueio "não pode ser realizado de forma remota ou digital" |
| Sucesso do app no cartão do empréstimo | 45% | C | Acesso ao app é a maior barreira (pesquisa 3) |
| Sucesso do telefone no cartão do empréstimo | 65% | C | O telefone é a barreira mais citada no desbloqueio (pesquisa 3) |
| Falha no app: acesso contra cartão que não aparece | 75% e 25% | E | Proporção de 3 para 1 na pesquisa 3 |
| Desistência após uma falha | 25% (benefício), 30% (empréstimo) | S | Testada de 15% a 45% na sensibilidade |
| Máximo de tentativas | 3 | S | |
| Senha ou bloqueio por política depois do desbloqueio | 7% | E | Senha do cartão é 7% do caminho (pesquisa 3) |
| Usa o cartão depois de desbloquear | 92% | S | Testado de 85% a 97% na sensibilidade |
| Fraude ou contestação em 30 dias | 0,4% | S | |
| Reclamação entre quem recebeu sem pedir | 5% | S | |

## Metas

Ainda não há metas. Elas serão hipóteses do plano de experimento (etapa 5), definidas contra esta linha de base simulada e com o efeito mínimo que o teste precisa detectar.

## Limites

- **Números ilustrativos.** A linha de base mostra o método, não o banco.
- **O nível da métrica depende de suposições.** A forma do problema vem de dados reais, mas o nível (63,2%) se move entre 57% e 69% conforme as suposições.
- **O dado do Banco Central é de estoque**, não de safra de 30 dias. Serve como referência de ordem de grandeza, não como linha de base.
- **"Quem quer o cartão" exige um dado** que o banco precisaria ter: se o cartão foi pedido pelo cliente ou enviado com o empréstimo.
- **A primeira transação do cartão do benefício pode ser um saque**, não uma compra. Em uso real, a definição precisa aceitar os dois.

## Fontes

- [Banco Central: API de dados abertos, estoque e transações de cartões](https://olinda.bcb.gov.br/olinda/servico/MPV_DadosAbertos/versao/v1/aplicacao#!/recursos/Quantidadeetransacoesdecartoes), consultada em 05/12/2026.
- [Finsiders, 13/11/2026: base de clientes e beneficiários do INSS](https://finsidersbrasil.com.br/bancos-digitais/agibank-ja-fatura-do-aposentado-sem-emprestar-mas-credito-mais-rentavel-continua-empacado/).
- Pesquisas 1 a 3 deste estudo, em `docs/1-descoberta/`.
