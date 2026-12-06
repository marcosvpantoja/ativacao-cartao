# Evolução do produto e das decisões

Registro cronológico das decisões. Cada mudança traz antes, depois, motivo e fonte. Os horários são de Brasília. A narrativa do raciocínio está em [`linha-do-tempo.md`](linha-do-tempo.md).

## 05/12/2026

### 22:39 · Início do estudo e recorte do problema

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Natureza do projeto | Rascunho de case para discussão | Estudo de caso público, independente, com dados sintéticos declarados | Decisão do dono do estudo |
| Recorte do problema | Autosserviço de cartão como problema, desbloqueio como subproblema | Desbloqueio e ativação como problema, autosserviço como contexto | A métrica principal cobria todas as tarefas, mas só o desbloqueio seria medido. Revisão do rascunho de 05/12/2026 |

### 22:46 · Análise das imagens públicas

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Imagens do banco | Tela do app e foto do cartão recebidas para análise | Analisadas e descritas em `docs/pesquisa/`; arquivos fora do repositório | O material é do banco; o repositório é público |

### 22:50 · Pesquisa em fontes públicas

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Contexto financeiro | Custos adiaram a projeção de lucro para 2027 | O banco lucra; o que foi para 2027 é a recuperação da eficiência. Clientes: mais de 600 mil no 2T26 e quase 700 mil no 3T26 | Releitura das fontes (Finsiders e Letsmoney) |
| Premissa sobre o público | A maioria da base seria de aposentados do INSS (afirmação da análise inicial, sem fonte) | Cerca de 1,7 milhão de 8,3 milhões recebem o benefício no banco (perto de 20%); consignado é o produto central | Finsiders, 13/11/2026. A premissa anterior era exagerada |
| Hipóteses de causa | Falta de orientação ou atrito no fluxo do app | Somam-se: instrução contraditória entre canais (telefone, app, loja), cartão invisível no app por regra interna e confusão com o desbloqueio do benefício no Meu INSS | Cartilha oficial, relatos do Reclame Aqui e documentação do INSS |
| Escopo do "não consigo usar" | Desbloqueio e primeiro uso tratados juntos | Separar desbloqueio de bloqueio da função crédito por atraso | Respostas do banco no Reclame Aqui: o bloqueio por atraso é política, não usabilidade |

### 23:00 · Relatos de usuários e fatores da solução

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Acesso ao app e canais | Fora do case | O problema continua sendo desbloqueio e ativação. Acesso ao app (senha, reconhecimento facial, cadastro), falha do telefone e instrução contraditória entre canais entram como fatores da abordagem e da proposta de solução | 143 de 500 avaliações da App Store (29%) tratam de acesso e nenhuma de desbloqueio; reclamações de desbloqueio citam falha de cadastro e de telefone (`docs/pesquisa/02-relatos-de-usuarios.md`). Proposta de trocar o problema por "acesso ao app" recusada pelo dono do estudo: o recorte de ativação se mantém e as evidências se somam à solução |

### 23:06 · Dados das lojas de apps

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Base quantitativa | Só 500 avaliações da App Store | 40.000 avaliações da Google Play (911 sobre cartão, 50 sobre desbloqueio) e 524 da App Store, com gráficos | Pedido do dono do estudo por dados de satisfação, reclamações e problemas só do processo de cartões. Ver `docs/pesquisa/03-dados-de-cartoes.md` |
| Barreira principal do desbloqueio | Fluxo do app ou falta de orientação | Canal de apoio que não resolve (19 de 50) e acesso ao app (7 de 50); erro no próprio fluxo só em 2 | Leitura manual das 50 avaliações de desbloqueio da Google Play |
| Medida de satisfação | "NPS após a tarefa" | NPS do processo não é público; substitutos são as notas das lojas (média 2,41 nas avaliações de cartão), com ressalva: parte do público usa a avaliação como pedido de ajuda | 20 das 235 avaliações de 5 estrelas sobre cartão são reclamações |
| Reclame Aqui | Fonte de contagem por tema | Só nota geral e reclamações individuais; contagem depende de coleta manual | O site bloqueia leitura automática (403) e o estudo não contorna o bloqueio |

### 23:22 · Reclame Aqui

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Reclame Aqui (revisto em 05/12/2026) | Só nota geral | Reputação de seis meses, principais problemas de três anos e leitura de 38 reclamações de bloqueio ou desbloqueio | Coleta em navegador visível, com a verificação anti-robô resolvida pelo dono do estudo |
| Instrução de desbloqueio | Contradição entre canais vista em relatos | Contradição confirmada nas próprias respostas do banco: telefone (cartilha), app (2ª via), app ou loja (cartão benefício consignado), só loja (cartão magnético do benefício) | `docs/pesquisa/03-dados-de-cartoes.md`, seção 3.4 |
| Tipo de cartão | A escolher | O tipo muda a regra de desbloqueio; o cartão do benefício do INSS exige loja no primeiro acesso, e o cartão consignado de benefício sem conta não tem app | Respostas do banco no Reclame Aqui (09 e 10/2026) |

### 23:26 · Funil dos dados até o recorte

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Leitura dos dados | Números por fonte, sem ligação entre si | Funil igual para as três fontes: base → negativas → sobre cartão → caminho até o primeiro uso → desbloqueio. Google Play: 19.121 → 570 → 165 → 35. App Store: 457 → 14 → 2 → 0. Reclame Aqui: 185 → 38 lidas → 13 → 4 | Pedido do dono do estudo: mostrar o caminho dos dados até o recorte. Ver `docs/pesquisa/03-dados-de-cartoes.md` |
| Peso dos passos no caminho | Desbloqueio como centro | Na Google Play, acesso ao app (45%) e recebimento (27%) aparecem mais que o desbloqueio (21%) entre as 165 negativas do caminho | Funil da Google Play, seção 1.2 |

### 23:32 · Personas

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Personas | Rascunho com cliente novo, cliente pouco digital e operação | Principal: pensionista do INSS com cartão do benefício. Secundária: familiar ou procurador. Comparação e restrição da métrica: cliente que recebe o cartão com o empréstimo, às vezes sem pedir. Anti-persona: cliente digital de iPhone. Ator: atendente de loja e central | Pesquisas 1 a 3. Escolha do dono do estudo entre cinco perfis propostos. Ver `docs/persona.md` |
| Tipo de cartão (decidido) | A escolher; recomendação: só o cartão do benefício do INSS | Os dois comparados: cartão do benefício do INSS e cartão múltiplo ou consignado do empréstimo | Decisão do dono do estudo. Tensão: dobra as jornadas e pode diluir a solução |
| Restrição da métrica de ativação | Ativação como métrica de apoio, sem condição | Ativação só entre quem quer o cartão, ou com proteção: reclamações de cartão não solicitado não podem subir | Relatos de cartão recebido sem pedido (Google Play) |

### 23:44 · O que o estudo resolve e onde chega

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Enunciado do problema | Desbloqueio e ativação, com fatores do caminho | "Clientes que recebem um cartão, principalmente pensionistas do INSS com o cartão do benefício, não chegam ao primeiro uso porque não sabem qual canal desbloqueia o cartão deles, e os caminhos até o desbloqueio falham ou se contradizem" | Funil e leitura das pesquisas 1 a 3. Aprovado pelo dono do estudo |
| Frentes de solução | Abertas | Regra única por tipo de cartão, caminho guiado até o primeiro uso, motivo do bloqueio, caminho para familiar e procurador | Escolha do dono do estudo entre as quatro propostas |
| Ponto de chegada | Aberto | Especificação, protótipo navegável e plano de experimento com dados sintéticos | Escolha do dono do estudo: as três entregas |
