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
