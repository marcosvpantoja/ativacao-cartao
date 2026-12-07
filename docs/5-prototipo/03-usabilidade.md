# Protótipo, etapa 3: usabilidade para a terceira idade

Este documento registra o que foi simplificado no protótipo, o que uma análise automática das telas mediu e o que só um teste com pessoas pode responder.

**Nota:** o estudo não fará teste com pessoas. A parte de usabilidade que depende de pessoas é tratada por hipóteses, com dados reais, em [`04-usabilidade-por-hipoteses.md`](04-usabilidade-por-hipoteses.md). A seção 6 abaixo, com o roteiro dos testes, fica como referência do que seria feito, não como pendência.

**Aviso de leitura:** nada aqui é dado de usuário. Os mapas são um modelo de alcance do polegar aplicado às telas, e as medidas vêm do próprio código. Servem para achar defeitos objetivos; não provam que o app é fácil para quem tem mais de 60 anos.

```mermaid
flowchart LR
    S["Simplificação<br/>casas de dígito · teclado na tela · senha única"] --> A["Análise automática<br/>14 telas medidas"]
    A --> C["Correções<br/>2 telas com rolagem · 3 textos"]
    C --> T(["Falta: teste com pessoas"])
```

## 1. O que foi simplificado

| Ponto | Antes | Depois | Por quê |
|---|---|---|---|
| Final do cartão | Um campo largo | Quatro casas, um número em cada | A pessoa vê quantos números faltam |
| Senha | Dois campos largos (senha e repetição) | Quatro casas, digitadas uma vez, com "Mostrar os números" | Menos digitação; conferir olhando substitui repetir |
| Teclado | O do aparelho | Teclado de números grande, na própria tela | Não muda de teclado, não cobre o botão, teclas de 52 px ou mais |
| CPF | Pedido no passo 1 | Não é pedido no app | O app já sabe quem é o cliente; o CPF continua valendo no telefone |
| Página de teste | Texto pequeno no rodapé | Cabeçalho, três colunas e aviso legível | O texto do rodapé não dava para ler |

**Esforço do desbloqueio, em toques:** de 31 para 12.

```mermaid
xychart-beta
    title "Toques para desbloquear o cartão"
    x-axis ["Antes", "Depois"]
    y-axis "Toques" 0 --> 35
    bar [31, 12]
```

Antes: abrir o aviso, tocar em desbloquear, tocar em cada campo (4 vezes), 4 números do cartão, 11 do CPF, continuar, 8 da senha e desbloquear. Depois: abrir o aviso, desbloquear, 4 números, continuar, 4 números e desbloquear.

## 2. O que a análise automática mediu

Um roteiro abriu 14 telas no navegador e mediu cada elemento tocável, o menor texto, a quantidade de palavras e um índice de leitura.

| Tela | Alvos de toque | Menor alvo | Menor espaço entre alvos | Ação principal no alcance | Menor texto | Palavras | Leitura (0 a 100) |
|---|---|---|---|---|---|---|---|
| 1.1 Aviso | 2 | 48 px | 8 px | sem ação principal | 16 px | 20 | 81 |
| 1.2 Início empréstimo | 4 | 48 px | 16 px | média | 14 px | 26 | 74 |
| 2.1 Confirmar o cartão | 15 | 48 px | 8 px | fácil | 14 px | 21 | 81 |
| 2.2 Criar a senha | 16 | 48 px | 8 px | fácil | 14 px | 23 | 60 |
| 2.3 Desbloqueado | 2 | 48 px | folgado | fácil | 14 px | 25 | 75 |
| 5.2 Meu cartão ativo | 2 | 48 px | folgado | sem ação principal | 14 px | 19 | 57 |
| 4.1 Plano B | 4 | 48 px | 16 px | fácil | 14 px | 48 | 81 |
| 1.3 Início benefício | 4 | 48 px | 16 px | média | 14 px | 33 | 71 |
| 3.1 Escolher a loja | 6 | 48 px | 16 px | fácil | 14 px | 19 | 69 |
| 3.2 Dia e hora | 7 | 48 px | 16 px | fácil | 14 px | 23 | 86 |
| 3.3 Hora marcada | 3 | 48 px | 16 px | fácil | 14 px | 37 | 49 |
| 5.1 Meu cartão bloqueado | 3 | 48 px | 16 px | fácil | 14 px | 34 | 76 |
| 6.1 Não pedi | 3 | 48 px | 16 px | sem ação principal | 16 px | 21 | 56 |
| 6.2 Cancelado | 2 | 48 px | folgado | sem ação principal | 18 px | 30 | 52 |

Como ler:
- **Menor alvo:** a referência é 48 px. Nenhuma tela ficou abaixo.
- **Espaço entre alvos:** a referência é 8 px. As teclas ficam no limite.
- **Leitura:** índice de Flesch adaptado ao português, estimado. Acima de 75 é muito fácil; de 50 a 75, fácil. É impreciso em telas com poucas frases.
- **Menor texto de 14 px:** só no rótulo "Passo 1 de 3" e nas etiquetas. Instrução nunca fica abaixo de 16 px.

## 3. Mapa de alcance do polegar

Verde é a área fácil de alcançar com o polegar da mão que segura o aparelho; amarelo exige esticar; vermelho exige a outra mão. Os contornos marcam cada alvo de toque, e o contorno grosso marca a ação principal.

![Mapa do fluxo do empréstimo](../img/usabilidade/mapa-emprestimo.png)

![Mapa do fluxo do benefício](../img/usabilidade/mapa-beneficio.png)

![Mapa das telas de apoio](../img/usabilidade/mapa-apoio.png)

O modelo supõe uso com uma mão. Muitas pessoas mais velhas seguram o aparelho com uma mão e tocam com o indicador da outra, e para elas o tamanho e o espaço dos alvos importam mais que o alcance.

## 4. O que a análise achou e o que foi feito

| Achado | Onde | O que foi feito |
|---|---|---|
| A tela passava da altura do aparelho e exigia rolar | Criar a senha, Hora marcada | Compactadas; nenhuma das 14 telas rola agora |
| Texto difícil | Hora marcada, Cancelado | "O atendimento leva cerca de 15 minutos" virou "Leva uns 15 minutos"; "Você recebe a confirmação por SMS" virou "Você vai receber um SMS" |
| Ação principal na área amarela | Telas iniciais | Mantido de propósito: o botão fica junto da saudação, onde o olho chega primeiro. É uma escolha a confirmar em teste |
| Leitura abaixo de 60 | Meu cartão ativo, Não pedi, Cancelado, Hora marcada | Em parte vem da frase fixa "Nenhuma cobrança será feita", que é uma garantia e fica |
| Espaço de 8 px entre as teclas | Teclado | No limite da referência. Aumentar exigiria teclas menores; fica para o teste |

## 5. Lista de conferência para a terceira idade

| Critério | Situação |
|---|---|
| Um passo por tela | Atende |
| Alvos de toque de 48 px ou mais | Atende em todas as telas |
| Texto de instrução de 16 px ou mais | Atende |
| Contraste de texto acima de 4,5:1 | Atende (mínimo de 5,7:1 no design system) |
| Nenhuma tela exige rolar | Atende, depois da correção |
| Sempre há uma saída para falar com alguém | Atende: "Não consigo" ou "Preciso de ajuda" em toda tela de tarefa |
| Erro diz o que fazer | Atende |
| Sem limite de tempo | Atende |
| Áudio da instrução | Existe; a qualidade depende da voz do aparelho |
| Não depende de memória | Parcial: a senha escolhida precisa ser lembrada depois |
| Funciona com a fonte do aparelho ampliada | **Não verificado** |
| Funciona com leitor de tela | **Não verificado** |

## 6. Testes que faltam, com pessoas

A análise acima não substitui nenhum destes. Em ordem de custo:

| Teste | O que responde | Como fazer |
|---|---|---|
| Teste moderado de tarefa | A pessoa consegue desbloquear ou marcar a hora sozinha? | 5 a 8 pessoas de 60 anos ou mais, uma por vez, com o protótipo no celular. Duas tarefas. Medir conclusão, tempo, erros e pedidos de ajuda |
| Teste do primeiro toque | O botão principal é o primeiro que a pessoa toca? | Mostrar a tela inicial e pedir "desbloqueie o cartão". Anotar onde toca primeiro |
| Teste de 5 segundos | A pessoa entende a tela de relance? | Mostrar a tela por 5 segundos e perguntar o que era para fazer |
| Compreensão do texto | As frases são entendidas? | Pedir que explique com as próprias palavras "Para desbloquear, é preciso ir a uma loja" e "Nenhuma cobrança será feita" |
| Comparação do teclado | O teclado na tela é melhor que o do aparelho? | Metade das pessoas com cada versão; comparar erros de digitação |
| Mapa de calor real | Onde as pessoas tocam e onde desistem | Só com o app em uso, gravando toques de sessões reais, com consentimento |

Critério sugerido para dizer que está simplificado: pelo menos 4 em cada 5 pessoas concluem a tarefa sem ajuda, e ninguém fica preso em uma tela sem saber o que fazer.

## Limites

- Os mapas são um modelo, não o registro de toques de pessoas.
- O índice de leitura é uma estimativa e não mede se a frase é entendida.
- A contagem de 31 toques do "antes" é uma estimativa do caminho mais curto na versão anterior.
- O roteiro mediu um tamanho de tela (368 por 788 px). Celulares menores não foram verificados.
