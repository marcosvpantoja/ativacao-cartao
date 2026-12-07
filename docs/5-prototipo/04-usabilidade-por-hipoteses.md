# Protótipo, etapa 4: usabilidade por hipóteses

O estudo não terá teste com pessoas reais. Em vez de fingir um resultado, este documento cruza as telas do protótipo com o que já se sabe de fontes reais, aponta onde o risco de a pessoa travar é maior e diz o que o protótipo não cobre. **Nada aqui é resultado de teste: é uma estimativa feita com dados públicos, e cada linha diz de onde vem.**

```mermaid
flowchart LR
    R["Dados reais do estudo<br/>165 avaliações do caminho<br/>50 sobre desbloqueio<br/>pesquisa do Procon-SP"] --> H["Hipóteses<br/>onde a pessoa trava"]
    T["Telas do protótipo<br/>18 telas, 7 fluxos"] --> H
    H --> L["Risco por tela<br/>e lacunas do desenho"]
```

## 1. O que os dados reais dizem

**As 165 avaliações negativas da Google Play sobre o caminho até o primeiro uso** (pesquisa 3, seção 1.2), por passo citado:

```mermaid
xychart-beta
    title "Passos citados nas 165 avaliações (%)"
    x-axis ["Acesso ao app", "Recebimento", "Desbloqueio", "Cartão não aparece", "Senha"]
    y-axis "% das 165" 0 --> 50
    bar [45, 27, 21, 15, 7]
```

**Barreiras nas 50 avaliações específicas de desbloqueio:**

| Barreira | Avaliações | % das 50 |
|---|---|---|
| Telefone ou atendimento não resolve | 19 | 38% |
| Acesso ao app | 7 | 14% |
| Loja não resolve ou manda para o app | 5 | 10% |
| Cartão não reconhecido ou bloqueio anterior | 4 | 8% |
| Cartão não pedido ou não recebido | 3 | 6% |
| Dados do cartão recusados no fluxo | 2 | 4% |
| Senha do cartão bloqueada | 2 | 4% |
| Só diz que não consegue, sem a causa | 20 | 40% |

**Pesquisa do Procon-SP (setembro de 2026, 812 idosos):** 53,9% já ficaram sem atendimento porque era só por aplicativo, e 29,8% dos que têm dificuldade com aplicativos precisam da ajuda de outra pessoa.

**Cuidado ao ler:** as avaliações vêm de quem reclamou, não de todos os clientes, e são do app atual do banco de referência, não do protótipo. Mostram onde as pessoas travam hoje, não onde travariam aqui.

## 2. Risco por tela

Risco = o quanto a tela se parece com o que as avaliações reais descrevem. Não é uma medida de uso.

| Tela | Onde a pessoa pode travar | Evidência | Risco | O que o desenho já faz | O que continua em aberto |
|---|---|---|---|---|---|
| 1.1 Aviso de entrega | Não vê o aviso ou não o reconhece como do banco | Recebimento: 27% das 165 | Médio | Três canais e o mesmo texto da carta | O aviso só chega a quem tem o número certo no cadastro |
| 1.2 e 1.3 Tela inicial | O cartão não aparece no app | Cartão não aparece: 15% das 165 e 8% das 50 | Médio | O cartão é a primeira coisa da tela | Não há tela para "o cartão não aparece"; a pessoa cai no plano B |
| 2.1 Confirmar o cartão | Confunde quais são os 4 números | Dados recusados: 4% das 50 ("números do terceiro bloco") | Médio | Quatro casas, "estão na frente do cartão" e erro que diz o que conferir | Se o cartão físico tem outro formato, a instrução muda |
| 2.2 Criar a senha | Esquece ou digita errado; senha bloqueada | Senha: 7% das 165; bloqueada: 4% das 50 | Médio | Senha digitada uma vez, com "Mostrar os números" | **Não há tela de senha esquecida ou bloqueada** |
| 3.1 a 3.3 Marcar hora | Não entende que o benefício só desbloqueia na loja | Loja não resolve: 10% das 50 | Alto | A tela inicial diz isso antes da tentativa, e a hora marcada lista o que levar | A regra real da loja não é pública; se a loja não puder desbloquear, o fluxo inteiro falha |
| 4.1 e 4.2 Plano B | O telefone não resolve | **Telefone não resolve: 38% das 50, a maior barreira** | **Alto** | Telefone do tipo certo do cartão, e o texto diz o que ele faz | **A regra e os telefones não foram especificados**; o protótipo só assume que o telefone resolve |
| 5.1 e 5.2 Meu cartão | Não entende por que está bloqueado | Bloqueio anterior: 8% das 50 | Baixo | O motivo vem em uma frase | Casos de bloqueio por política não estão no protótipo |
| 6.1 e 6.2 Não pedi | Não acha a opção | Não pedido: 6% das 50 | Baixo | Visível na tela inicial e no aviso | Falta definir o que acontece com a carta e a cobrança já geradas |
| 7.1 e 7.2 Lembrete | Ignora o lembrete | Sem dado de efeito | Médio | Um por semana, no máximo, e volta ao passo em que parou | Sem referência de quanto o lembrete ajuda |

## 3. O que o protótipo não cobre, e os dados mostram que importa

1. **Acesso ao app é a maior queixa (45%) e o protótipo começa depois dele.** O desenho supõe que a pessoa já entrou no app. Para quem não consegue entrar, a saída é o telefone, e o telefone é a barreira número um (38%). Os dois pontos mais citados estão fora do que foi desenhado.
2. **A regra e os telefones, deixados sem especificação nesta versão, são o ponto mais frágil.** O plano B depende de o telefone resolver, e o dado real mostra que hoje ele não resolve.
3. **Senha esquecida ou bloqueada não tem tela.**
4. **"O cartão não aparece no app" não tem tela.**
5. **O benefício depende da loja, e a regra da loja não é pública.**

Esses cinco pontos são o que um teste com pessoas ou o acesso a dados reais do banco deveria atacar primeiro.

## 4. O que a análise de telas já mediu

A [análise automática](03-usabilidade.md) mediu 14 telas: alvos de toque de 48 px ou mais, textos de instrução de 16 px ou mais, nenhuma tela com rolagem e contraste acima de 5,7:1. Isso reduz erros de leitura e de toque. Não mede se a pessoa entende o que fazer.

## 5. Como ler o conjunto

| O que | Natureza |
|---|---|
| Medidas das telas (tamanho, contraste, rolagem) | Medição direta, no código |
| Mapa de alcance do polegar | Modelo |
| Evidência por tela (avaliações, Procon-SP) | Dado real, de outro produto e de quem reclamou |
| Risco por tela | Julgamento do estudo, a partir da evidência |
| Se a pessoa de 60 anos ou mais consegue desbloquear sozinha | **Não sabido** |

## Declaração de limites

- Nenhum teste de usabilidade foi feito, nem será feito neste estudo. O que se afirma sobre usabilidade é medição de tela, modelo e hipótese.
- Os dados reais descrevem o app atual do banco de referência, não o protótipo.
- O protótipo é uma proposta de desenho. Não se pode dizer que "a usabilidade para a terceira idade está simplificada", só que ela foi desenhada para isso e que os riscos conhecidos estão listados acima.
