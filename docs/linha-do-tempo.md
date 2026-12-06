# Linha do tempo do raciocínio

O caminho do estudo, passo a passo: o que se perguntou, o que se fez, o que se descobriu e o que mudou. O registro das decisões, com antes e depois, fica em [`evolucao.md`](evolucao.md). Aqui fica a sequência do pensamento. Os horários são de Brasília e marcam o início de cada passo.

## 05/12/2026

### 1. 22:37 · Ponto de partida: o rascunho do case

**Pergunta:** qual problema de Cartões vale resolver em um banco de porte médio que combina atendimento digital e presencial?

**O que havia:** um rascunho de duas páginas. O problema era o autosserviço de cartão ("tarefas comuns que o app não resolve acabam no atendimento humano"), com o desbloqueio como subproblema, quatro hipóteses, cinco métricas e quatro perguntas em aberto.

**Leitura crítica do rascunho:**
- A métrica principal cobria todas as tarefas de cartão, mas só o desbloqueio seria medido.
- A hipótese da assistência com IA já era uma solução, não um problema a validar.
- "NPS após a tarefa" é, na prática, CSAT.
- Desbloqueio e primeiro uso são passos diferentes.
- Um dado de contexto estava ligado ao trimestre errado.

**Decisão:** o problema passa a ser o **desbloqueio e a ativação do cartão**, e o autosserviço amplo vira contexto. O estudo é um case público de portfólio, independente do banco, com dados sintéticos declarados.

### 2. 22:40 · Montagem do repositório

**O que se fez:** repositório no mesmo formato dos estudos anteriores, com etapas, registro de evolução e documentos em português. A etapa 0 recebeu o enquadramento do problema.

### 3. 22:45 · Primeiras evidências: duas imagens públicas

**Pergunta:** o que o app e o cartão mostram sobre o problema?

**Achados:**
- A tela inicial do app prioriza crédito (7 de 13 atalhos) e não mostra o cartão. Não há aviso de cartão a desbloquear.
- O app parece pensado para o público do INSS, com o banner "Traga seu benefício", uma mulher mais velha como exemplo e letras grandes.
- O atendimento por chat fica sempre visível, mais perto que o autosserviço.

**Hipótese que nasceu aqui:** o problema provável é *encontrar* a tarefa, não ler a tela.

**Decisão:** as imagens ficam fora do repositório público, só descritas.

### 4. 22:46 · Pesquisa em fontes públicas

**Pergunta:** o que imprensa, documentos do banco e relatos públicos dizem sobre o desbloqueio e a base de clientes?

**Achados:**
- **Os canais se contradizem.** A cartilha manda ligar, o banco responde que é pelo app, e clientes relatam que a central manda ir à loja.
- **Há bloqueios que não são desbloqueio:** cartão oculto no app por dívida cedida e função crédito bloqueada por atraso.
- **"Desbloqueio" tem dois sentidos** para o público do INSS: o do cartão e o do benefício para empréstimos.

**Correções:**
- Uma premissa da análise inicial estava errada. A maioria da base não é do INSS: cerca de 1,7 milhão de 8,3 milhões recebem o benefício no banco.
- O banco não adiou lucro. Ele lucra; o que ficou para 2027 foi a recuperação da eficiência.

**Registro:** [`pesquisa/01-evidencias-publicas.md`](pesquisa/01-evidencias-publicas.md).

### 5. 22:51 · Relatos de usuários: o que fortalece as teses

**Pergunta:** o que os próprios clientes dizem, em avaliações, reclamações e vídeos?

**Achados:**
- Em 500 avaliações da App Store, **29% tratam de acesso ao app** (senha, selfie, cadastro), e nenhuma de desbloqueio.
- Reclamações de desbloqueio citam o app e o telefone falhando juntos.
- Tutoriais de terceiros sobre desbloqueio somam cerca de 48 mil visualizações.
- Familiares operam o app de idosos.

**Bifurcação:** surgiu a proposta de trocar o problema por "acesso ao app".

**Decisão:** o problema continua sendo a ativação. Acesso ao app, telefone que falha, instrução contraditória, cartão ausente no app, uso por terceiros e bloqueios por política **entram como fatores da abordagem e da solução**.

**Registro:** [`pesquisa/02-relatos-de-usuarios.md`](pesquisa/02-relatos-de-usuarios.md) e a tabela de fatores na [etapa 0](etapas/00-enquadramento.md).

### 6. 23:02 · Dados quantitativos das lojas de apps

**Pergunta:** quanto pesa o processo de cartões em satisfação e reclamações?

**O que se fez:** coleta de 40.000 avaliações da Google Play e 524 da App Store, filtradas para cartão, com gráficos.

**Achados:**
- 911 avaliações da Google Play falam de cartão, com nota média de 2,41.
- Foram lidas à mão as 50 que citam desbloqueio. A barreira mais citada é o **telefone ou atendimento que não resolve** (19 de 50). Só 2 apontam erro na própria tela de desbloqueio.
- **Não há NPS público do processo.** As estrelas são um substituto fraco: parte do público dá 5 estrelas pedindo ajuda.

**Registro:** [`pesquisa/03-dados-de-cartoes.md`](pesquisa/03-dados-de-cartoes.md).

### 7. 23:07 · Reclame Aqui

**Primeiras tentativas:** a leitura automática foi bloqueada pela verificação anti-robô, e o estudo não contornou o bloqueio. A coleta foi feita num navegador visível, com a verificação resolvida pelo dono do estudo.

**Achados:**
- "Não consigo acessar minha conta" tem 890 reclamações, mais de seis vezes as 137 de "bloqueio ou desbloqueio de cartão".
- Foram lidas 38 reclamações da categoria, com a resposta do banco. Em 7 o motivo do bloqueio não foi explicado ao cliente, e em 4 familiares ou procuradores foram recusados.
- **O próprio banco dá quatro instruções diferentes para o desbloqueio:** telefone, app, app ou loja, e só loja. A instrução muda conforme o tipo de cartão e a fonte.

**Consequência:** o tipo de cartão entrou como variável do problema.

### 8. 23:23 · O funil dos dados até o recorte

**Pergunta:** como mostrar o caminho dos números, da base inteira até o problema estudado?

**O que se fez:** o mesmo funil para as três fontes: base → negativas → sobre cartão → caminho até o primeiro uso → desbloqueio.

**Achados:**
- Na Google Play: 19.121 negativas → 570 sobre cartão → 165 sobre o caminho até o primeiro uso → 35 de desbloqueio.
- Dentro do caminho, **acesso ao app (45%) e recebimento (27%) aparecem mais que o desbloqueio (21%)**.

**Leitura:** o desbloqueio é o ponto de chegada, e a maior parte das barreiras está nos passos antes dele.

### 9. 23:27 · Personas

**Pergunta:** quem passa por esse problema?

**Proposta:** cinco perfis tirados das evidências. O dono do estudo escolheu manter todos:
- **Principal:** Dona Cida, pensionista do INSS com o cartão do benefício.
- **Secundária:** Márcia, filha que cuida da conta do pai.
- **Comparação e restrição da métrica:** Seu Valdir, que recebe o cartão com o empréstimo, às vezes sem ter pedido.
- **Anti-persona:** Júlia, cliente digital de iPhone.
- **Ator de operação:** o atendente de loja e central.

**Decisão sobre o cartão:** comparar os dois tipos, o cartão do benefício do INSS e o múltiplo ou consignado do empréstimo. A recomendação era focar só no cartão do benefício. A tensão ficou registrada: a comparação dobra as jornadas a desenhar.

**Achados que mudaram o desenho:**
- 94% das notas do app vêm do Android, o que sustenta o perfil da persona principal.
- O cliente que não pediu o cartão impõe uma restrição: a ativação não pode ser meta sem proteção contra empurrar cartão para quem não quer.

**Registro:** [`persona.md`](persona.md).

### 10. 23:40 · O que vamos resolver e onde vamos chegar

**Pergunta:** antes das métricas, o que o estudo resolve com o que tem, e onde termina?

**Raciocínio:**
- Os dados mostram que a falha está mais no caminho até o desbloqueio do que na tela de desbloqueio.
- O estudo não tem acesso a sistemas nem a dados internos. Pode desenhar como o cliente descobre a regra e é guiado, mas não pode mudar regras de segurança nem consertar o login do app.

**Decisões:**
- **Problema em uma frase:** clientes que recebem um cartão, principalmente pensionistas do INSS com o cartão do benefício, não chegam ao primeiro uso porque não sabem qual canal desbloqueia o cartão deles, e os caminhos até o desbloqueio (app, telefone, loja) falham ou se contradizem.
- **Quatro frentes de solução:** regra única por tipo de cartão, caminho guiado até o primeiro uso, motivo do bloqueio e caminho para familiar e procurador.
- **Fora do escopo:** taxas reais, mudança de regras de segurança e conserto do app.
- **Ponto de chegada:** especificação, protótipo navegável e plano de experimento com dados sintéticos.

**Registro:** seção "O que o estudo resolve e onde chega" na [etapa 0](etapas/00-enquadramento.md) e o roteiro no README.
