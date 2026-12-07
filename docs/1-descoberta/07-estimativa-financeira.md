# Etapa 1: estimativa financeira do problema

Escrito em 07/12/2026. Este documento responde a uma pergunta só: **quanto custa, em reais, o cartão que chega ao cliente e não é usado?** A conta usa apenas os dados que o estudo já tem. O volume é **simulado** (linha de base da [etapa de métricas](06-metricas.md)) e o valor por cartão vem de **médias nacionais** ([priorização](../2-solucao/00-priorizacao.md)). Nenhum número descreve o banco de verdade.

## O resultado, em cinco linhas

| | Por ano, para cada 10.000 cartões enviados por mês |
|---|---|
| Cartões enviados a quem quer, sem primeiro uso em 30 dias | **33.492** (36,8%) |
| Receita bruta que esses cartões deixam de gerar | **R$ 3,5 a 10,6 milhões** (teto) |
| Cada ponto a mais no primeiro uso | **911 cartões**, ou **R$ 95 a 290 mil** |
| Cenário médio da solução (+4 pontos) | **3.644 cartões**, ou **R$ 379 mil a 1,16 milhão** |
| Atendimento humano ligado a esses cartões | **60.576 contatos**; custo por contato **desconhecido** |

Tudo é **receita bruta, não lucro**, e **teto**: supõe que todos os cartões têm função crédito. O que o estudo não sabe está na seção [O que falta para fechar a conta](#o-que-falta-para-fechar-a-conta).

## 1. Como a conta é feita

```mermaid
flowchart LR
    A["10.000 cartões<br/>enviados por mês<br/>(simulado)"] --> B["7.590 a quem<br/>quer o cartão"]
    B --> C["4.799 com primeiro<br/>uso em 30 dias<br/>(63,2%)"]
    B --> D["2.791 parados<br/>por mês"]
    D --> E["x 12 meses<br/>= 33.492 por ano"]
    E --> F["x valor por cartão ativo<br/>R$ 104 a R$ 317 por ano<br/>= R$ 3,5 a 10,6 mi"]
```

| Entrada | Valor | Tipo | Origem |
|---|---|---|---|
| Cartões enviados por mês | 10.000 | Suposição | Escala de demonstração ([métricas](06-metricas.md)) |
| Enviados a quem quer o cartão | 7.590 | Simulado | Mesma base; os cartões sem pedido ficam fora, por causa da Súmula 532 do STJ |
| Primeiro uso em 30 dias | 63,2% (faixa de 57% a 69%) | Simulado e calibrado | Reproduz as barreiras reais da Google Play com diferença máxima de 3 pontos |
| Gasto anual por cartão de crédito ativo | R$ 12.214 | Calculado | R$ 3,1 tri (Abecs, 2025) ÷ 253,8 milhões de cartões ativos (Banco Central) |
| Intercâmbio médio do crédito | 1,71% | Real | Banco Central, 2º semestre de 2025 |
| Anuidade do cartão múltiplo do banco | R$ 8,99 por mês | Real | Tabela de tarifas do banco, dez/2025 |
| Gasto do público | 50% a 100% da média nacional | Suposição | O público tende a gastar menos do que a média |

**Receita bruta por cartão ativo, por ano:**

| Cartão | Conta | Valor |
|---|---|---|
| Crédito, só intercâmbio | R$ 12.214 × 1,71% × (50% a 100%) | R$ 104 a R$ 209 |
| Crédito, com anuidade | acima, mais R$ 8,99 × 12 (R$ 108) | R$ 212 a R$ 317 |
| Débito | R$ 6.262 × 0,5% × (50% a 100%) | R$ 16 a R$ 31 |

Para o teto, o estudo usa **R$ 104 a R$ 317**: o menor valor de crédito sem anuidade e o maior com anuidade.

## 2. O tamanho do problema

### 2.1 Quantos cartões ficam parados

O funil da simulação, repetido por 12 meses:

| Grupo | Por mês | Por ano |
|---|---|---|
| Enviados a quem quer o cartão | 7.590 | 91.080 |
| Com primeiro uso em 30 dias | 4.799 | 57.588 |
| **Sem primeiro uso em 30 dias** | **2.791** | **33.492** |

![Onde ficam os 33.492 cartões parados em um ano](../img/parados-por-ano.svg)

| Onde o cartão parou | Por ano | Receita bruta que deixa de gerar (teto) |
|---|---|---|
| Tentaram e não desbloquearam | 17.088 | R$ 1,78 a 5,42 milhões |
| Desbloquearam e não usaram em 30 dias | 12.504 | R$ 1,30 a 3,96 milhões |
| Não receberam o cartão | 3.900 | R$ 0,41 a 1,24 milhão |
| **Total** | **33.492** | **R$ 3,48 a 10,62 milhões** |

**Leitura.**
- O maior grupo (51%) é o de quem **tentou desbloquear e não conseguiu**. É o ponto que a regra única, os avisos e o app simplificado atacam.
- Os **3.900 que não receberam o cartão** não são problema de desbloqueio. Eles entram no total do problema, mas a solução não os recupera.
- Para comparar: os 57.588 cartões que chegam ao uso geram R$ 6,0 a 18,3 milhões no mesmo teto. Os parados são **37% do que os cartões enviados a quem quer poderiam gerar**.

### 2.2 Onde o problema pesa mais

| | Cartão do benefício | Cartão do empréstimo |
|---|---|---|
| Enviados a quem quer, por mês | 2.010 | 5.580 |
| Primeiro uso em 30 dias | 67,0% | 61,9% |
| **Parados por ano** | **7.956** | **25.536** |
| Contatos humanos por cartão ativado | 1,50 | 0,88 |

O cartão do **empréstimo** concentra a maior parte dos cartões parados (76%), porque é o maior volume e o app falha no acesso. O cartão do **benefício** tem a taxa de uso um pouco melhor, mas gera **70% mais contatos humanos** por cartão ativado, porque o primeiro desbloqueio depende da loja.

### 2.3 Por que o tempo importa

Quem não ativa cedo dificilmente ativa depois. Pela TSYS (2019, citada por um fornecedor, a Media Logic), entre os cartões que não ativam em 90 dias, só **5%** ativam mais tarde. Quem ativa em até 30 dias gasta **30% mais**. A fonte é de fornecedor, de outro mercado. Ela só reforça a janela de 30 dias da métrica: **o cartão parado tende a continuar parado, e o custo não se desfaz sozinho.**

## 3. O que a solução recupera

Cada ponto percentual de primeiro uso equivale a **76 cartões por mês**, ou **911 por ano**.

| Cenário | Ganho | Primeiro uso | Cartões a mais por ano | Receita bruta por ano (teto) | Parte do problema |
|---|---|---|---|---|---|
| Cauteloso | +2 pontos | 65,2% | 1.822 | R$ 189 a 578 mil | 5% |
| **Médio** | **+4 pontos** | **67,2%** | **3.644** | **R$ 379 mil a 1,16 milhão** | **11%** |
| Otimista | +6 pontos | 69,2% | 5.466 | R$ 568 mil a 1,73 milhão | 16% |

![O problema inteiro e o que cada cenário recupera](../img/receita-cenarios.svg)

**Leitura.** Mesmo no cenário otimista, a solução recupera **menos de um sexto** do problema. É coerente: o estudo ataca o desbloqueio e o caminho até ele, e não a entrega, o uso após o desbloqueio nem a vontade do cliente de usar o cartão. As metas de +2, +4 e +6 pontos são hipóteses, e nenhuma fonte pública mediu o efeito deste pacote. O [plano de experimento](../7-proposta/plano-de-experimento.md) existe para medir isso.

### 3.1 Por tipo de cartão

O mesmo ganho vale valores diferentes conforme a função do cartão:

| Cenário | Crédito com anuidade (R$ 212–317) | Crédito só com intercâmbio (R$ 104–209) | Débito (R$ 16–31) |
|---|---|---|---|
| +2 pontos (1.822) | R$ 386 a 578 mil | R$ 189 a 381 mil | R$ 29 a 56 mil |
| **+4 pontos (3.644)** | **R$ 773 mil a 1,16 milhão** | **R$ 379 a 762 mil** | **R$ 58 a 113 mil** |
| +6 pontos (5.466) | R$ 1,16 a 1,73 milhão | R$ 568 mil a 1,14 milhão | R$ 87 a 169 mil |

### 3.2 E se nem todos os cartões forem de crédito

O teto supõe 100% de crédito. A tabela mostra o cenário médio (+4 pontos) com parte dos cartões na função débito. A faixa vai do menor valor (crédito só com intercâmbio, débito de gasto baixo) ao maior (crédito com anuidade, débito de gasto médio):

| Parcela de cartões com função crédito | Receita bruta por ano (+4 pontos) |
|---|---|
| 100% (teto do estudo) | R$ 379 mil a 1,16 milhão |
| 75% | R$ 299 a 895 mil |
| 50% | R$ 219 a 634 mil |

O estudo **não sabe a parcela real**. É o primeiro dado a pedir ao banco.

## 4. Atendimento humano

Na simulação, os cartões enviados a quem quer geram **5.048 contatos humanos por mês** (ligações e visitas à loja), ou **60.576 por ano**. Isso dá **1,05 contato por cartão ativado**.

| | Contatos por ano | Por cartão ativado |
|---|---|---|
| Cartão do benefício | 24.312 | 1,50 |
| Cartão do empréstimo | 36.264 | 0,88 |
| **Total** | **60.576** | **1,05** |

Houve ainda **467 idas à loja sem solução por mês** (5.604 por ano).

**O custo em reais é desconhecido.** O estudo não tem o custo por contato do banco e não vai inventá-lo. A conta fica assim: **cada R$ 1 de custo por contato vale R$ 60,6 mil por ano**, e cada 10% de contatos evitados são 6.058 atendimentos a menos. Esse valor soma-se à receita da seção 3, não a substitui. No 2º trimestre de 2026, as despesas administrativas do banco subiram 21% e o índice de eficiência piorou, então reduzir atendimento tem peso real para ele.

## 5. O que o resultado permite dizer

- **O problema é grande o bastante para merecer atenção:** mais de 1 em cada 3 cartões enviados a quem quer não chega ao uso, e o teto da receita perdida passa de R$ 3 milhões por ano para cada 10 mil cartões enviados por mês.
- **A solução recupera uma parte pequena e plausível:** no cenário médio, R$ 379 mil a 1,16 milhão por ano, 11% do problema.
- **Uma régua para o custo da solução:** no cenário médio, a receita bruta anual vai de R$ 379 mil a 1,16 milhão. Um custo anual da solução acima desse valor não se paga em um ano, mesmo antes de descontar a margem. O estudo **não tem o custo da solução** (desenvolvimento, peças físicas, operação), então não calcula retorno nem prazo de retorno.
- **Para outro volume**, multiplique tudo por volume ÷ 10.000. Por exemplo, 100.000 cartões enviados por mês multiplicam os valores por 10. Isso só vale se as taxas do funil forem as mesmas.

## O que falta para fechar a conta

| Dado | Por que importa | Quem tem |
|---|---|---|
| Volume real de cartões enviados e a taxa real de primeiro uso | Substitui a linha de base simulada (hoje entre 57% e 69%) | O banco |
| Função de cada cartão (crédito, débito, múltiplo) | Define se o valor é R$ 16–31 ou R$ 104–317 por ano | O banco |
| Gasto médio do público do benefício e do empréstimo | Troca os 50% a 100% da média nacional por um valor medido | O banco |
| Custo de emissão e envio por cartão | O dinheiro já gasto no cartão parado; hoje sem valor | O banco |
| Custo por contato (ligação e visita à loja) | Transforma os 60.576 contatos em reais | O banco |
| Custo da solução | Permite calcular retorno e prazo | O próprio projeto |
| Margem sobre a receita de intercâmbio e anuidade | Passa de receita bruta para resultado | O banco |

## Limites

- **Volume e taxas são simulados.** O 63,2% se move de 57% a 69% conforme as suposições; as faixas de receita mudam junto.
- **O valor por cartão é média nacional**, do Banco Central e da Abecs, e não do banco.
- **É receita bruta e teto.** Não é lucro, não desconta custos e supõe função crédito em todos os cartões.
- **Cartões sem pedido ficam de fora**, por ser prática abusiva. Aumentar a ativação não pode ser feito empurrando cartão.
- **Os ganhos dos cenários são hipóteses.** A única forma de saber o efeito real é o piloto do plano de experimento.
- **Cada ano é igual ao mês simulado.** Não há sazonalidade, crescimento nem queda do volume.

**Como reproduzir:** `python3 scripts/estimar_impacto.py` lê `data/sintetico/baseline.csv` e imprime todas as tabelas. Os gráficos saem de `python3 scripts/gerar_graficos.py`.
