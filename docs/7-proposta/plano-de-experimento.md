# Plano de experimento

Como o piloto da [proposta de uma página](proposta-de-uma-pagina.pdf) seria feito e como se decidiria seguir ou parar. É um plano, não um resultado: nenhum teste foi feito, e as metas são hipóteses ancoradas em referências públicas, definidas contra a [linha de base simulada](../1-descoberta/06-metricas.md).

```mermaid
flowchart LR
    A["Safra de cartões novos<br/>pedidos pelo cliente"] --> B{"Sorteio por cartão<br/>dentro de cada tipo"}
    B --> C["Controle<br/>como hoje"]
    B --> D["Pacote novo<br/>regra única · avisos · carta · app"]
    C --> E["30 dias de janela"]
    D --> E
    E --> F["Primeiro uso<br/>em até 30 dias"]
    F --> G{"Decisão<br/>combinada antes"}
    G -->|"ganho dentro da meta<br/>e proteções intactas"| H(["Seguir"])
    G -->|"sem ganho ou proteção quebrada"| I(["Parar"])
```

## 1. Pergunta

O pacote (regra única por tipo de cartão, avisos no caminho, carta com envelope e app em um passo por tela) aumenta o primeiro uso em 30 dias entre os cartões pedidos pelo cliente, sem aumentar as reclamações de cartão não solicitado?

## 2. Desenho

| Item | Definição |
|---|---|
| Unidade | Cartão novo enviado a quem pediu. Cartões cancelados por "não pedi" saem do cálculo nos dois grupos |
| Divisão | Sorteio por cartão, separado para o empréstimo e para o benefício, meio a meio |
| Controle | Segue como hoje: mesma carta, mesmos avisos, mesmo app |
| Pacote novo | Regra única, avisos de envio, entrega e dia 7, carta e envelope, app em um passo por tela |
| Medida principal | Primeiro uso em até 30 dias após o envio |
| Leitura | Diferença entre os dois grupos, com intervalo de confiança de 95%, no total e por tipo de cartão |
| Prazo mínimo | Um mês de envio, 30 dias de espera e uma semana de leitura |

**Por que o sorteio é por cartão e não por cliente:** o problema é do cartão, e um cliente pode ter os dois tipos. Separar por tipo evita que o controle fique só com um deles, porque os dois têm bases diferentes (67,0% no benefício, 61,9% no empréstimo).

## 3. Metas: três cenários

A meta não pode vir de dados do banco, que o estudo não tem. Cada cenário usa uma referência pública, e nenhuma mede exatamente este pacote.

| Cenário | Ganho no primeiro uso | Primeiro uso final | De onde vem |
|---|---|---|---|
| Cauteloso | +2 pontos | 65,2% | Mensagem de ativação na etiqueta do cartão: +1 a 3% de ativação (Entrust, fornecedor) |
| Médio | +4 pontos | 67,2% | Avisos por e-mail, push e SMS para quem não ativou: ativação no mês da emissão de 3,6% para 7,6% no ICICI Bank (Mastercard, 2025). É também o limite da régua do estudo para "impacto 2" |
| Otimista | +6 pontos | 69,2% | Soma dos dois acima. Sem referência de que somam: o RICE já avisa que soluções sobre o mesmo cartão não somam o ganho |

```mermaid
xychart-beta
    title "Primeiro uso em 30 dias, por cenário (%)"
    x-axis ["Linha de base", "Cauteloso", "Médio", "Otimista"]
    y-axis "%" 60 --> 72
    bar [63.2, 65.2, 67.2, 69.2]
```

**O que cada cenário vale.** Cada ponto equivale a cerca de 76 cartões por mês, ou 911 por ano, numa base de 10 mil cartões enviados por mês. A receita usa o mesmo cálculo da proposta (R$ 104 a R$ 317 por cartão de crédito ativo, por ano) e é um teto, porque supõe que todos os cartões têm função crédito.

| Cenário | Cartões a mais por ano | Receita bruta por ano |
|---|---|---|
| Cauteloso (+2) | 1.822 | R$ 189 mil a R$ 578 mil |
| Médio (+4) | 3.644 | R$ 379 mil a R$ 1,16 milhão |
| Otimista (+6) | 5.466 | R$ 568 mil a R$ 1,73 milhão |

## 4. Tamanho da amostra

Teste de duas proporções, nível de 5% e poder de 80%, sobre a linha de base de 63,2%. O cálculo foi conferido por simulação: com o tamanho do cenário médio, o teste detectou o ganho em 80% das 1.500 repetições.

| Ganho a detectar | Cartões por grupo | Total | Meses de envio (7.590 por mês) |
|---|---|---|---|
| +1 ponto | 36.297 | 72.594 | 9,6 |
| +2 pontos | 9.019 | 18.038 | 2,4 |
| +4 pontos | 2.225 | 4.450 | 0,6 |
| +6 pontos | 975 | 1.950 | 0,3 |

**Por tipo de cartão, o benefício é o gargalo.** Ele recebe só 2.010 dos 7.590 cartões por mês.

| Ganho a detectar | Benefício (base 67,0%) | Empréstimo (base 61,9%) |
|---|---|---|
| +2 pontos | 8,5 meses | 3,3 meses |
| +4 pontos | 2,1 meses | 0,8 mês |
| +6 pontos | 0,9 mês | 0,4 mês |

**Leitura.** Um piloto de um mês de envio só detecta ganhos de 4 pontos ou mais no total. Detectar o cenário cauteloso pede cerca de 2,5 meses de envio. Para o benefício, só se separa o efeito com ganhos grandes ou com vários meses; no primeiro piloto, a leitura por tipo é indicativa.

## 5. Proteções

O pacote só segue se estas medidas não piorarem. São o que impede de ganhar primeiro uso à custa do cliente.

| Medida | Linha de base | Regra de parada |
|---|---|---|
| Reclamações de cartão não solicitado | 5,2% dos cartões enviados a quem não quer | Qualquer aumento claro no grupo novo para o piloto |
| Cartões cancelados por "não pedi" | A medir | Mais que o controle indica envio a quem não pediu; revisar quem entra |
| Ligações ao atendimento por cartão bloqueado | A medir | Subir mais de 10% sobre o controle |
| Acerto do canal na primeira tentativa | 51,7% | Servir de explicação: se o primeiro uso sobe, deve subir também |

## 6. Regra de decisão, combinada antes

| Resultado do pacote contra o controle | Decisão |
|---|---|
| Intervalo de confiança inteiro acima de zero, ganho de pelo menos 2 pontos, proteções intactas | Seguir e ampliar |
| Ganho positivo, mas menor que 2 pontos, ou intervalo que inclui zero | Prolongar o piloto até o tamanho do cenário cauteloso, uma vez |
| Ganho zero ou negativo, ou qualquer proteção quebrada | Parar e investigar |

## 7. Segunda fase: separar o efeito de cada parte

O pacote junta quatro mudanças, e um ganho não diz qual delas o produziu. Na segunda fase, se o pacote funcionar, cada parte entra sozinha contra o controle. A ordem vem do RICE: no cartão do empréstimo, os avisos de envio e entrega ficam em primeiro (4.464), e no benefício a instrução no envelope (3.062).

## 8. O que pode dar errado

| Risco | Efeito | O que fazer |
|---|---|---|
| O atendimento aprende a regra única e a usa com o grupo de controle | O controle melhora e o ganho some | Treinar o atendimento só depois do piloto, ou medir por ligação |
| Cartão enviado e não entregue | Dilui o efeito nos dois grupos | Contar só os cartões entregues, nos dois grupos |
| Época do ano | Fim de ano e começo de mês mudam o comportamento | O sorteio simultâneo protege; não comparar com meses anteriores |
| Metas ancoradas em fornecedores | Efeitos de fornecedor tendem a ser otimistas | Por isso o cenário médio, e não o otimista, é a referência |
| Linha de base simulada | O nível de 63,2% pode estar errado | Trocar pela linha de base real antes de fixar a meta |

## Limites

- Nenhuma referência mediu este pacote. Os cenários são hipóteses.
- A linha de base de 63,2% é simulada e varia de 57% a 69% conforme as suposições. O tamanho da amostra muda com ela.
- A receita é um teto: supõe cartão de crédito e médias nacionais.
- O estudo não tem dados do banco; as medidas marcadas "a medir" dependem deles.
- O plano não foi executado, e o estudo não será testado com pessoas reais.
