# Protótipo, etapa 1: wireframes

Todas as telas do app em baixa fidelidade, sem marca, organizadas por fluxo. Servem para validar a ordem das telas, o texto e os botões antes do visual. A versão navegável pelo navegador está em [`wireframes.html`](wireframes.html); a etapa seguinte é a alta definição, com a marca do Ágil.

São 7 fluxos e 18 telas. Em todas: botão Ouvir no topo, um passo por tela e um caminho de ajuda.

```mermaid
flowchart LR
    A["1.1 Aviso de entrega"] --> E["1.2 Tela inicial<br/>empréstimo"]
    A --> B["1.3 Tela inicial<br/>benefício"]
    E --> D1["2.1 Confirmar dados"] --> D2["2.2 Criar senha"] --> D3(["2.3 Cartão desbloqueado"])
    D1 -. "erro" .-> D1e["2.1e Dados não conferem"] -.-> P1
    B --> L1["3.1 Escolher loja"] --> L2["3.2 Dia e hora"] --> L3(["3.3 Hora marcada"])
    E -. "ajuda" .-> P1["4.1 Plano B<br/>telefone desbloqueia"]
    B -. "ajuda" .-> P2["4.2 Plano B<br/>telefone marca hora"]
    P2 --> L1
    E -. "não pedi" .-> N1["6.1 Confirmar"] --> N2(["6.2 Cancelado"])
    B -. "não pedi" .-> N1
    L3 --> S1["5.1 Meu cartão<br/>bloqueado, com motivo"]
    D3 --> S2["5.2 Meu cartão<br/>ativo"]
    R["7.1 Lembrete do dia 7"] --> R2["7.2 Retomada"] --> L1
```

| Fluxo | Quem | Telas | O que resolve |
|---|---|---|---|
| 1. Chegada do cartão | Os dois | 1.1, 1.2, 1.3 | O aviso leva à tela certa, com um único próximo passo |
| 2. Desbloqueio no app | Seu Valdir, empréstimo | 2.1, 2.1e, 2.2, 2.3 | Três passos, com erro que explica o que conferir |
| 3. Marcar hora na loja | Dona Cida, benefício | 3.1, 3.2, 3.3 | Evita a viagem perdida e diz o que levar |
| 4. Plano B | Os dois | 4.1, 4.2 | Telefone do cartão e loja, com o que cada um resolve |
| 5. Status com motivo | Os dois | 5.1, 5.2 | Por que está bloqueado e o que fazer |
| 6. Não pedi este cartão | Os dois | 6.1, 6.2 | Cancelar sem cobrança, com registro |
| 7. Lembrete do dia 7 | Os dois | 7.1, 7.2 | Retomar de onde parou |

## Fluxo 1: chegada do cartão

![Fluxo 1](../img/wireframes/fluxo-1.png)

## Fluxo 2: desbloqueio no app

![Fluxo 2](../img/wireframes/fluxo-2.png)

## Fluxo 3: marcar hora na loja

![Fluxo 3](../img/wireframes/fluxo-3.png)

## Fluxo 4: plano B

![Fluxo 4](../img/wireframes/fluxo-4.png)

## Fluxo 5: status com motivo

![Fluxo 5](../img/wireframes/fluxo-5.png)

## Fluxo 6: não pedi este cartão

![Fluxo 6](../img/wireframes/fluxo-6.png)

## Fluxo 7: lembrete do dia 7

![Fluxo 7](../img/wireframes/fluxo-7.png)

## Decisões de desenho

| Decisão | Motivo |
|---|---|
| Um passo por tela, com barra de progresso | Público com pouca intimidade com o digital |
| Botão principal muda conforme o cartão | Regra única: o do benefício não desbloqueia no app |
| "Não consigo" e "Preciso de ajuda" em toda tela de tarefa | Nenhum beco sem saída; leva ao telefone do cartão |
| Três horários grandes em vez de calendário | Menos toques e menos leitura |
| "Não pedi este cartão" visível na tela inicial e no status | Súmula 532 do STJ; proteção contra cartão não solicitado |
| Erro diz o que conferir | "Olhe a frente do cartão" é mais útil que "dados inválidos" |

## O que mudou depois

Na alta definição, o passo 1 deixou de pedir o CPF e a senha passou a ser digitada uma vez só, em quatro casas, com teclado na tela. Os wireframes acima mostram a versão anterior. Ver [`03-usabilidade.md`](03-usabilidade.md).

## Fora desta versão

- Caminho da Márcia (procurador ou representante legal), que depende da loja.
- Tela do atendente e agenda das lojas.
- Login e abertura de conta.

## Limites

- Wireframes não foram testados com clientes. Textos, quantidade de passos e horários são propostas.
- Distâncias, lojas e datas são ilustrativas.
- Gerado por `scripts/gerar_wireframes.py`.
