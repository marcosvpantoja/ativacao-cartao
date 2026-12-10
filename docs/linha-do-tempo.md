# Linha do tempo do raciocínio

O caminho do estudo, passo a passo: o que se perguntou, o que se fez, o que se descobriu e o que mudou. O registro das decisões, com antes e depois, fica em [`evolucao.md`](evolucao.md). Aqui fica a sequência do pensamento. Os horários são de Brasília e marcam o início de cada passo.

```mermaid
timeline
    title 05/12/2026, do rascunho à linha de base
    22h37 : Rascunho do case
          : Recorte no desbloqueio e na ativação
    22h45 : Imagens do app e do cartão
          : Fontes públicas e contradição de canais
    22h51 : Relatos de usuários
          : Acesso ao app entra como fator
    23h02 : 40 mil avaliações das lojas
          : Reclame Aqui e quatro instruções oficiais
    23h23 : Funil dos dados até o recorte
          : Personas
    23h40 : Problema em uma frase e ponto de chegada
          : Métrica principal e linha de base simulada
    23h48 : Simulação ancorada em dados reais
    23h53 : Revisão dos documentos e publicação
    00h15 : Soluções candidatas e priorização RICE
    18h29 : Jornada enxuta, impacto ancorado e receita do cartão
    18h35 : RICE revisado e três entregáveis finais
    18h48 : Regra única de desbloqueio por tipo de cartão
    19h22 : Regra única validada
    19h25 : Jornada futura por persona
    19h27 : Práticas do setor no Brasil e no mundo
    19h33 : Balanço e publicação no GitHub
    19h36 : Tom, canais, carta e a questão da marca
    19h55 : Textos ao cliente, carta e vídeo
    19h59 : Especificação dos avisos, da carta e do vídeo
```

```mermaid
timeline
    title 07/12/2026, da marca ao protótipo
    Nome : Banco fictício passa a se chamar Ágil
         : Primeira versão do protótipo
    Marca : Três versões do livro de marca
          : Mascote cancelado
    Referência : Livro refeito em 26 lâminas
               : Raio no lugar do K, fotos creditadas
    Refino : Fotos em formas de canto arredondado
           : Lâminas na cor exata da paleta
    Wireframes : 18 telas em 7 fluxos
    Design system : Tokens e 13 componentes
                  : Cores de erro e atenção criadas
    Alta definição : 18 telas navegáveis, com áudio
                   : 7 fluxos conferidos por roteiro
    Usabilidade : Casas de dígito e teclado na tela
                : 14 telas medidas
    Peças : Carta, envelope, mensagens e vídeo
```

**Como o problema foi se estreitando:**

```mermaid
flowchart TD
    A["Autosserviço de cartão<br/>(rascunho)"] --> B["Desbloqueio e ativação<br/>(recorte, 22h37)"]
    B --> C["Instrução contraditória entre canais<br/>(fontes públicas, 22h46)"]
    C --> D["Acesso ao app como fator<br/>(relatos, 22h51)"]
    D --> E["165 avaliações do caminho até o primeiro uso<br/>(funil dos dados, 23h23)"]
    E --> F["Problema em uma frase<br/>e quatro frentes (23h40)"]
    F --> G["Primeiro uso em 30 dias<br/>63,2% na linha de base (23h45)"]
    G --> H["Nove soluções, RICE por cartão<br/>(00h15 e 18h35)"]
    H --> I["Regra única como base<br/>(18h48)"]
```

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

**Registro:** [`pesquisa/01-evidencias-publicas.md`](1-descoberta/01-evidencias-publicas.md).

### 5. 22:51 · Relatos de usuários: o que fortalece as teses

**Pergunta:** o que os próprios clientes dizem, em avaliações, reclamações e vídeos?

**Achados:**
- Em 500 avaliações da App Store, **29% tratam de acesso ao app** (senha, selfie, cadastro), e nenhuma de desbloqueio.
- Reclamações de desbloqueio citam o app e o telefone falhando juntos.
- Tutoriais de terceiros sobre desbloqueio somam cerca de 48 mil visualizações.
- Familiares operam o app de idosos.

**Bifurcação:** surgiu a proposta de trocar o problema por "acesso ao app".

**Decisão:** o problema continua sendo a ativação. Acesso ao app, telefone que falha, instrução contraditória, cartão ausente no app, uso por terceiros e bloqueios por política **entram como fatores da abordagem e da solução**.

**Registro:** [`pesquisa/02-relatos-de-usuarios.md`](1-descoberta/02-relatos-de-usuarios.md) e a tabela de fatores na [etapa 0](1-descoberta/00-enquadramento.md).

### 6. 23:02 · Dados quantitativos das lojas de apps

**Pergunta:** quanto pesa o processo de cartões em satisfação e reclamações?

**O que se fez:** coleta de 40.000 avaliações da Google Play e 524 da App Store, filtradas para cartão, com gráficos.

**Achados:**
- 911 avaliações da Google Play falam de cartão, com nota média de 2,41.
- Foram lidas à mão as 50 que citam desbloqueio. A barreira mais citada é o **telefone ou atendimento que não resolve** (19 de 50). Só 2 apontam erro na própria tela de desbloqueio.
- **Não há NPS público do processo.** As estrelas são um substituto fraco: parte do público dá 5 estrelas pedindo ajuda.

**Registro:** [`pesquisa/03-dados-de-cartoes.md`](1-descoberta/03-dados-de-cartoes.md).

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

**Registro:** [`persona.md`](1-descoberta/05-persona.md).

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

**Registro:** seção "O que o estudo resolve e onde chega" na [etapa 0](1-descoberta/00-enquadramento.md) e o roteiro no README.

### 11. 23:45 · Métricas e linha de base simulada

**Pergunta:** como medir se o cliente chega ao primeiro uso, sem dados reais?

**Opções consideradas:** primeiro uso em até 30 dias (resultado), desbloqueio sem atrito (meio) e custo por cartão ativado (eficiência).

**Decisões:**
- **Métrica principal:** primeiro uso em até 30 dias. As outras duas viraram métricas de apoio.
- **Refinamento:** o denominador passou de cartões entregues para cartões enviados, para que o recebimento (27% das queixas do caminho) fique dentro da métrica. Só entra quem quer o cartão, por causa do cliente que recebe sem pedir.
- **Proteções:** fraude em 30 dias, reclamações de cartão não solicitado e CSAT após o desbloqueio.
- **Natureza dos dados:** tudo é hipótese. Sem dados internos, a linha de base foi simulada a partir das pesquisas.

**Como se simulou:** 10.000 cartões, cartão a cartão, com parâmetros marcados como evidência ou suposição. A simulação foi calibrada até a mistura de barreiras ficar a menos de 7 pontos da composição observada na Google Play.

**Linha de base simulada:**
- 65,1% dos cartões enviados a quem quer chegam ao primeiro uso em 30 dias.
- O cartão do benefício gera quase o dobro de contatos humanos por cartão ativado (1,51 contra 0,86).

**Registro:** [etapa 1](1-descoberta/06-metricas.md), [`scripts/simular_baseline.py`](../scripts/simular_baseline.py) e [`data/sintetico/baseline.csv`](../data/sintetico/baseline.csv).

### 12. 23:48 · Ancorar a simulação nos dados reais

**Pergunta:** os dados simulados se parecem com os reais? Dá para trabalhar mais perto deles?

**O que se fez:**
- A parcela do cartão do benefício trocou uma suposição (40%) por um dado real: 1,7 milhão de 8,3 milhões de clientes (20%).
- Entrou um dado oficial: a API aberta do Banco Central mostra que só 41% dos cartões de crédito emitidos no país estão ativos, e 25% dos de débito.
- Entrou uma análise de sensibilidade das suposições de maior peso.

**Verossimilhança, em quatro checagens:**
- A mistura de barreiras simulada fica a no máximo 3 pontos da pesquisa.
- O peso do benefício nas barreiras (23%) fica entre as avaliações (9%) e as reclamações (26%).
- A ordem de grandeza de cartões não usados é real, pelo Banco Central.
- A métrica fica entre 57% e 69% em todos os cenários.

**Divergência registrada:** nas avaliações que citam desbloqueio, o atendimento pesa mais que o acesso ao app. Na simulação, calibrada pelo caminho inteiro, acontece o contrário.

**Resultado:** linha de base de 63,2% de primeiro uso em 30 dias, com a justificativa e os gráficos no topo da [etapa 1](1-descoberta/06-metricas.md).

### 13. 23:53 · Revisão e publicação

**O que se fez:**
- Os documentos foram revisados e ganharam gráficos: linha do tempo, mapa do problema, contradição de canais, jornadas das personas e temas das avaliações.
- O registro de evolução foi reorganizado em blocos por horário.
- A pedido do dono do estudo, entraram imagens para facilitar a leitura: seis gráficos em SVG (funil da Google Play, passos do caminho, quatro instruções oficiais, barreiras reais contra simuladas, cartões ativos no Banco Central e linha de base), gerados por `scripts/gerar_graficos.py` a partir dos números dos documentos.
- Prints de reclamações e lojas ficaram de fora nesta etapa: mostram material do banco e dados de terceiros, e exigiriam anonimização.
- O repositório foi publicado no GitHub, com um commit por etapa no horário em que cada etapa aconteceu.

## 06/12/2026

### 14. 00:15 · Solução e priorização

**Pergunta:** quais soluções atacam as quatro frentes, e em que ordem?

**Decisões do dono do estudo:**
- Priorizar com RICE clássico, em vez de estimar o impacto pelo simulador. O simulador só devolveria, em forma de número, o efeito que nós mesmos supuséssemos para cada solução.
- Fazer um ranking por tipo de cartão. A linha de base mostrou que o cartão do empréstimo vai pior (61,9% de primeiro uso, 47,5% de acerto de canal) e tem 80% do volume, enquanto a narrativa estava centrada no cartão do benefício.

**O que se fez:** nove soluções candidatas, com alcance tirado da linha de base simulada e o motivo de cada nota de impacto, confiança e esforço.

**O que se descobriu:**
- A instrução no envelope por tipo de cartão lidera nos dois cartões.
- Os caminhos divergem: no benefício vêm a preparação da ida à loja e a consulta do atendente; no empréstimo, o cartão visível na tela inicial do app.
- A regra única por tipo de cartão aparece no meio da lista, mas é pré-requisito das soluções de instrução.
- O envelope lidera em parte por ser barato, com confiança de 50%: é o que mais precisa de teste.

**Revisão do dono do estudo:** o protótipo cobre os dois tipos de cartão. O pacote da primeira entrega ainda não foi aprovado. A nota de impacto ganhou uma explicação com exemplos, porque não estava clara.

### 15. 18:29 · Quatro decisões para fechar a solução

**Pergunta:** como tornar a priorização efetiva e a solução relevante a ponto de ser levada adiante?

**Decisões do dono do estudo:**
- **Primeira entrega:** a jornada completa em versão enxuta, com uma parte mínima de cada frente (regra única, caminho guiado, motivo do bloqueio, familiar ou procurador).
- **Nota de impacto:** ancorar em referências externas públicas, em vez de só julgamento.
- **Envelope:** buscar evidência do que vem hoje no envelope antes de decidir a posição dele.
- **Argumento central:** a receita do cartão, ou seja, mais cartões chegando ao primeiro uso.

**Próximo:** três pesquisas em paralelo (referências de impacto, envelope, receita por cartão ativo) e a revisão do RICE com o que vier delas.

### 16. 18:35 · RICE revisado e entregáveis finais

**O que voltou das pesquisas:**
- Quase não existe evidência independente do efeito de cada solução sobre a ativação. A mais próxima é a do ICICI Bank: lembretes levaram a ativação no mês de 3,6% para 7,6%.
- A correspondência do cartão traz um QR Code para o app (FAQ oficial de 2022). Serve a quem tem conta digital, não à Dona Cida.
- 53,9% dos idosos já ficaram sem atendimento porque ele era só por app (Procon-SP, set/2026).
- Um cartão de crédito ativo rende entre R$ 104 e R$ 209 por ano só de intercâmbio. Um cartão nunca usado rende zero e já custou a emissão.

**O que mudou:** o aviso de envio e entrega passou a ser a solução mais bem sustentada (1º no empréstimo, 3º no benefício). O envelope continua 1º no benefício, com impacto menor e confiança maior.

**Decisões do dono do estudo:** três entregáveis finais (protótipo do app em HTML no repositório, peças físicas e mensagens, proposta de uma página), com um banco fictício. Em paralelo, desenvolver a regra única, a jornada futura, os textos ao cliente e o esqueleto da especificação.

### 17. 18:48 · Regra única de desbloqueio

**Pergunta:** qual regra todos os canais devem seguir?

**O que se fez:** as oito fontes oficiais e públicas foram postas lado a lado. Os quatro tipos de cartão viraram uma tabela de decisão com canal principal, plano B, o que levar e a senha, mais as situações que não são desbloqueio (atraso, senha errada, cartão oculto, débito sem crédito, bloqueio preventivo).

**O que se descobriu:** o banco usa dois critérios diferentes para indicar o canal: a FAQ separa por conta digital, e as respostas separam por tipo de cartão. A regra proposta junta os dois. A senha pode chegar numa segunda carta, separada do cartão.

**Decisões de desenho, a validar com o dono do estudo:** telefone único de desbloqueio; telefone como plano B oficial do cartão do empréstimo; segunda via com a regra do cartão original; familiar ou procurador como plano B do benefício sem conta.

### 18. 19:22 · Validação da regra única

**Decisões do dono do estudo:** um telefone de desbloqueio por tipo de cartão (empréstimo e benefício); telefone ou loja como plano B do cartão do empréstimo; segunda via com a regra do cartão original; atendimento agendado como plano B do benefício sem conta.

**Consequência:** o telefone do benefício não desbloqueia, agenda. O primeiro desbloqueio continua presencial, mas o cliente sai de casa sabendo que aquela loja resolve o cartão dele.

### 19. 19:25 · Jornada futura

**Pergunta:** como fica o caminho até o primeiro uso com a regra única aplicada?

**O que se fez:** uma linha do tempo do dia 0 ao dia 30, dois mapas de serviço (Dona Cida e Seu Valdir) com cliente, ponto de contato e bastidores, jornadas de experiência antes e depois, e o caminho mínimo da Márcia.

**O que se descobriu:** a maior mudança não é uma tela, é o momento: o banco passa a falar no envio e na entrega, antes de o cliente travar. A jornada também definiu a lista de telas do protótipo e de peças físicas.

### 20. 19:27 · Como o setor atende quem não pode ir à loja

**Pergunta do dono do estudo:** atendimento agendado, procurador e visita a acamados são prática do setor? Como bancos do Brasil e do mundo fazem?

**O que se descobriu:** procurador é prática comum, por regra do INSS. Agendamento é comum na Espanha (81% das agências com horário ampliado para idosos) e raro no Brasil. Visita em casa é rara: só a Índia obriga, e lá os bancos resistiram. Nenhuma fonte mede o efeito sobre a ativação de cartão.

**O que mudou:** a jornada da Márcia passou a separar procurador de representante legal (Portaria INSS 1.347/2026). Desbloqueio sem ir à loja e cartão do cuidador viraram próxima fase.

### 21. 19:33 · Balanço e publicação

**Pedido do dono do estudo:** subir tudo para o GitHub, atualizar a linha do tempo a cada interação e fazer um balanço do que foi feito e do que falta antes da próxima etapa.

**O que se fez:** os commits locais desde a etapa 2 foram publicados. A linha do tempo passa a ganhar um passo a cada interação, não só a cada etapa.

**Balanço:** feitos o enquadramento, as pesquisas 1 a 4, as personas, as métricas com linha de base simulada, a solução com o RICE revisado, a regra única validada e a jornada futura. Faltam os textos ao cliente, o esqueleto da especificação e os três entregáveis (protótipo do app, peças físicas e mensagens, proposta de uma página).

### 22. 19:36 · Decisões para os textos ao cliente

**Decisões do dono do estudo:**
- Tratar o cliente pelo primeiro nome, com um recurso de áudio nas telas do app.
- Falar por SMS, WhatsApp e push.
- Carta com passo a passo ilustrado e design diferente da carta bancária comum, mais um vídeo explicativo enviado pelo WhatsApp.

**Marca do protótipo:** o dono do estudo perguntou por que não usar a marca real. Nem a marca real nem uma imitação num protótipo público, porque uma tela de banco convincente pode ser usada para enganar clientes reais. Ficou **Banco Sereno**, identidade própria, com as qualidades do público (contraste alto, letra grande, tom acolhedor).

### 23. 19:55 · Textos ao cliente

**O que se fez:** 11 mensagens por canal para os dois cartões, a carta do envelope em duas versões, o roteiro do vídeo de 1 minuto e o áudio das telas. A carta segue a referência do dono do estudo (correspondência pessoal, estampa botânica). A estampa repetindo a instrução no interior do envelope virou ideia a evoluir no protótipo.

**Decisão:** o SMS sai sem acento, para caber em uma mensagem. Os prazos e telefones são ilustrativos.

### 24. 19:59 · Especificação dos avisos, da carta e do vídeo

**O que aconteceu:** as perguntas sobre a especificação não foram entendidas. Foram reescritas com o exemplo da Dona Cida (história e critério de aceite). O dono do estudo escolheu o formato história com critério e começar só pelo bloco de comunicação.

**O que se fez:** seis itens (aviso de envio, aviso de entrega, lembrete do dia 7, "não pedi este cartão", carta e vídeo), cada um com a história e de 3 a 5 critérios de teste, mais regras que valem para todos e a forma de medir.

**Aprendizado:** perguntas de decisão precisam de exemplo no enunciado quando usam termos de produto.

### 25. 07/12 · Protótipo do app e nome do banco

**O que se fez:** primeira versão do protótipo em HTML (`docs/5-prototipo/index.html`), com as duas jornadas (empréstimo: desbloqueio no app; benefício: agendamento na loja), botão Ouvir, plano B, status com motivo e "Não pedi este cartão".

**Decisão:** o dono do estudo trocou o nome do banco fictício de Banco Sereno para **Banco Ágil**. Documentos, script e peças foram atualizados; os registros de decisão antigos mantêm o nome anterior como histórico. A identidade visual continua própria, sem elementos do Agibank.

### 26. 07/12 · Livro de marca (três versões) e fim do mascote

**O que aconteceu:** a primeira versão trouxe um mascote em forma de raio ("Fagulha"), no estilo de feltro de uma referência. O dono do estudo achou simples e pediu mais complexidade, com visual sóbrio e cores profundas, porque é um banco. A segunda versão usou petróleo, floresta e ouro. Depois ele enviou uma referência de livro de marca (projeto Kollab, no Behance) e pediu o banco nas cores dela. O Behance bloqueou a leitura automática (erro 403); abrir pelo Chrome funcionou, e as 25 páginas foram lidas para entender a paleta e a ordem das lâminas.

**O que se fez:** livro de marca em lâminas (capa, propósito, três camadas, desafio e solução, conceito do logotipo, variações, personalidade, cores, tipografia, ícones e padrão, cartões, app, envelope, voz, acessibilidade, limites), logotipo em Sora com o raio no lugar do acento, símbolo e sua construção, ícones, padrão, dois cartões físicos, envelopes, duas telas do app e uma abertura animada. Paleta: menta `#40FFBC`, verde-profundo `#003734`, névoa `#D2FCE3`, abismo `#001410`, branco e verde-progresso.

**Decisão:** o mascote foi **cancelado**. O raio fica como símbolo sóbrio da marca, sem rosto nem expressões. O cartão do empréstimo é verde-profundo e o do benefício é menta; a cor lavanda e azul-gelo dos rascunhos antigos sai.

**Aprendizado:** a referência era o nível de trabalho e a sobriedade, não um estilo ilustrado; e vale pedir a referência visual antes de desenhar. Nenhuma imagem da referência foi copiada para o repositório.

### 27. 07/12 · Livro de marca refeito na composição da referência

**O que aconteceu:** o dono do estudo disse que o livro não estava parecido com a referência e pediu uma réplica fiel, com fotos de banco de imagens e mais refino, e definiu que o logotipo teria o raio no lugar do K.

**O que se fez:** as 24 páginas da referência foram estudadas uma a uma e o livro foi refeito em 26 lâminas de 1400 px, na mesma ordem e composição: cartão no tecido, colagem, logotipo, manifesto, três camadas, oportunidade e solução, conceito, propósito, construção do símbolo, navegador, ícones, atributos, cores, tipografia, outdoor, notebook, loja de apps, painel, celular, loja, cartões de visita, posts, equipe e crachá. Duas lâminas são do estudo: os dois cartões e os créditos. Fotos do Unsplash, com as pessoas recortadas do fundo; mockups feitos em HTML e CSS (perspectiva calculada para o outdoor).

**Decisão:** copiar a estrutura, a paleta e os tipos de peça, e declarar isso; não copiar o logotipo, os textos nem as fotos da referência. O símbolo é um raio feito de duas formas encaixadas. Clientes das fotos são pessoas maduras, como o público do estudo.

**Limite:** o livro usa Poppins no texto, como a referência; a fonte de alta legibilidade para o app e a carta fica como recomendação a testar.

### 28. 07/12 · Revisão das peças com foto e refino final

**O que aconteceu:** o dono do estudo aprovou só dois usos de foto: o retrato de estúdio recortado sobre a menta e a foto dentro da forma de canto arredondado. Explicou que o problema era a forma como as fotos tinham sido desenhadas nas outras peças.

**O que se fez:** saíram a cena do tecido, o outdoor fotografado e os clientes recortados do fundo. Entraram sete fotos de uma mesma série (mesma luz e ambiente), sempre dentro de formas de canto arredondado, com luz em diagonal. A capa virou uma composição plana com foto, cartão e título; o outdoor virou um anúncio plano. No refino: cor de destaque corrigida dentro de peças escuras, ícone de aproximação do cartão redesenhado, retratos redondos trocados e lâminas exportadas com a cor exata da paleta.

**Aprendizado:** recorte de fundo só funciona em retrato de estúdio; para foto de ambiente, a forma arredondada resolve melhor e dá unidade ao livro.

### 29. 07/12 · Protótipo, etapa 1: wireframes

**O que aconteceu:** o dono do estudo aprovou o livro de marca e pediu ênfase no protótipo, em duas etapas: wireframes e depois alta definição. Aprovou os sete fluxos propostos.

**O que se fez:** 18 telas em baixa fidelidade, sem marca, em 7 fluxos (chegada do cartão, desbloqueio no app, marcar hora na loja, plano B, status com motivo, "não pedi este cartão" e lembrete do dia 7), com a indicação de para onde cada botão leva e uma nota do que cada tela resolve.

**Decisão:** o caminho do procurador, a tela do atendente e o login ficam fora desta versão.

### 30. 07/12 · Design system

**O que aconteceu:** os wireframes foram aprovados. O dono do estudo perguntou se havia um design system; não havia, só o livro de marca. Pediu um, baseado no livro, direto e objetivo, e pediu para tirar do livro os botões de abertura e de protótipo.

**O que se fez:** tokens (cor por função, texto, espaço, raio, toque) e 13 componentes tirados dos wireframes, em `docs/4-design-system/agil.css`, com uma página viva e um resumo. Os botões flutuantes saíram do livro de marca.

**Decisão:** criadas as cores de erro e de atenção, que a paleta não tinha; botão principal em fundo claro é verde-profundo, porque menta sobre branco não tem contraste; texto do app em Poppins regular, com 18 px no mínimo.

### 31. 07/12 · Protótipo, etapa 2: alta definição

**O que se fez:** as 18 telas dos wireframes montadas com o design system, navegáveis, para os dois tipos de cartão: aviso, tela inicial, desbloqueio em três passos, marcar hora na loja, plano B, status com motivo, "não pedi este cartão" e lembrete do dia 7. Áudio em cada tela, validação dos campos e um painel ao lado que diz o que cada tela resolve.

**Como foi conferido:** um roteiro automático percorreu os sete fluxos em 24 passos, com os erros incluídos, sem falha de código.

**Decisão:** a tela inicial e a tela "Meu cartão" passam a refletir o estado do cartão (bloqueado, com hora marcada, ativo, cancelado). A versão 1 do protótipo, anterior à marca, foi substituída.

**Limite:** ainda não testado com clientes.

### 32. 07/12 · Simplificação para a terceira idade e análise de usabilidade

**O que aconteceu:** o dono do estudo apontou que a página de teste tinha texto ilegível no rodapé, que os campos de número eram largos demais e que a senha podia ser mais direta, por se tratar de terceira idade. Pediu um teste de usabilidade, como mapa de calor.

**O que se fez:** página de teste reorganizada (cabeçalho, três colunas, aviso legível). Final do cartão e senha em quatro casas de um dígito, com teclado grande na própria tela; a senha passa a ser digitada uma vez, com "Mostrar os números"; o CPF saiu do app. O desbloqueio caiu de 31 para 12 toques. Um roteiro mediu 14 telas (alvos de toque, espaços, texto, leitura) e gerou mapas de alcance do polegar.

**O que a análise achou:** duas telas exigiam rolagem e três textos estavam difíceis; foram corrigidos.

**Limite, dito com clareza:** os mapas são um modelo, não toques de pessoas. O teste com clientes de 60 anos ou mais continua faltando e é o único que pode dizer se a usabilidade está simplificada. O roteiro dos testes está no documento.

### 33. 07/12 · Peças físicas e mensagens

**O que se fez:** carta do envelope (frente e verso) para os dois cartões, envelope por fora e por dentro, as mensagens de cada momento em WhatsApp, SMS e push, e o roteiro do vídeo em cinco quadros. Tudo com a marca do Ágil e as mesmas frases do app.

**Decisão:** a frente do envelope não cita o cartão, porque anunciar o conteúdo facilita furto de correspondência; a instrução vai por dentro, no padrão do raio. A carta deixou a direção de correspondência pessoal (caligrafia e estampa botânica) e seguiu a marca. O passo do empréstimo não cita mais o CPF.

**Conferência:** o gerador contou os SMS; todos cabem em 160 caracteres.

### 34. 07/12 · Refino das peças e ícone das páginas

**O que se fez:** mais uma passada de desenho nas peças. A carta ganhou a miniatura do cartão ao lado da saudação e uma faixa no verso; o interior do envelope passou a mostrar a carta saindo; os quadros do vídeo ganharam o número do passo, a legenda em bloco e a marca de progresso; a página ganhou a sequência dos dias no topo. Todas as páginas do estudo passaram a usar o mesmo ícone de aba, o raio do Ágil.

**Por quê:** as páginas abriam com um ícone que não era da marca, apontado pelo dono do estudo.

**Correção:** o primeiro desenho do envelope aberto estava errado: a aba apontava para baixo, como num envelope fechado, com a carta na frente. O dono do estudo não entendeu a imagem, com razão. Foi redesenhado com a aba levantada e o forro à mostra. A pedido do dono do estudo, a carta saiu da imagem: fica só o envelope aberto.

### 35. 07/12 · Organização das pastas e ícone das páginas

**O que aconteceu:** o dono do estudo pediu para reajustar o visual e a organização dos arquivos, e avisou que o ícone da aba continuava errado.

**O que se fez:** as pastas de `docs/` passaram a seguir a ordem do estudo, numeradas de 1 a 6 (descoberta, solução, marca, design system, protótipo, peças). Um roteiro reescreveu os links e outro confere que nenhum quebrou. O ícone da aba ganhou versões PNG e ICO.

**Por que o ícone não tinha mudado:** a primeira correção usou só um arquivo SVG, que o Safari não aceita como ícone de aba, e não havia o `favicon.ico` que os navegadores procuram por padrão.

**Conferência:** 204 links locais verificados, nenhum quebrado.

**O que quebrou e foi corrigido:** a renumeração mudou os endereços das páginas, e as abas abertas no endereço antigo caíram. O conferidor só olhava os links de dentro do repositório, não os endereços já abertos no navegador. Um servidor próprio (`scripts/servir.py`) passou a redirecionar os endereços antigos. No envelope aberto, a aba e o forro eram dois desenhos com padrões separados, que não casavam na dobra; viraram um padrão único e contínuo.

**Removido:** uma página inicial com o resumo do estudo tinha sido criada sem pedido. O dono do estudo considerou desnecessária, e ela saiu.

### 36. 07/12 · Proposta de uma página

**O que aconteceu:** o dono do estudo pediu a explicação do que era a proposta antes de criá-la e definiu que ela seria só um PDF, sem página.

**O que se fez:** um PDF de uma folha para quem decide: o problema, por que acontece, a proposta em quatro frentes, quanto vale um cartão ativo, como testar e o que se pede. O rodapé diz o que é simulado e de onde vêm os números de receita.

**Correção antes de publicar:** a primeira redação chamava o pensionista de "o mais afetado" e citava 67,0% contra 61,9%, mas o número maior é o do cartão do benefício. A frase foi reescrita.

**Limite:** a meta do piloto não está definida; isso fica para o plano de experimento.

### 37. 07/12 · Plano de experimento, usabilidade por hipóteses e decisões de encerramento

**O que aconteceu:** o dono do estudo perguntou o que faltava para concluir e definiu que nada será testado com pessoas reais: ou se pula, ou se criam suposições com os dados reais que existem. Respondeu quatro perguntas: usabilidade por hipóteses, com declaração de limites; metas em três cenários ancorados; especificação restante pulada e declarada; e não entendeu o que é o GitHub Pages nem se é obrigatório.

**O que se fez:** o plano de experimento, com desenho, três cenários (+2, +4 e +6 pontos), tamanho de amostra conferido por simulação, proteções, regra de decisão combinada antes e riscos. E um documento que cruza cada tela do protótipo com as 165 avaliações reais, as 50 de desbloqueio e a pesquisa do Procon-SP, para apontar onde o risco de a pessoa travar é maior.

**O achado que mais importa:** o dado real mostra que a maior queixa é o acesso ao app (45%) e a maior barreira no desbloqueio é o telefone que não resolve (38%). O protótipo começa depois do acesso ao app, e o plano B depende de um telefone que o estudo não especificou. Os dois pontos mais citados estão fora do que foi desenhado, e o estudo declara isso.

**Decisão:** as regras de telefone, os bastidores e o procurador ficam fora, declarados como risco. O estudo não afirma que a usabilidade está simplificada, só que foi desenhada para isso.

**Pendente:** a publicação no GitHub Pages, que depende de o dono do estudo decidir se quer.

### 38. 07/12 · Publicação no GitHub Pages

**O que aconteceu:** depois de explicado o que é o GitHub Pages e que não é obrigatório, o dono do estudo pediu para publicar todas as páginas, mas sem uma página de entrada que reúna tudo, só com os links separados.

**O que se fez:** o Pages foi ligado na pasta `docs/` do ramo principal, com um arquivo que impede o processamento do Jekyll. Seis páginas e o PDF da proposta ficaram no ar, cada uma no seu endereço, e o endereço raiz ficou sem página, de propósito. Conferido no endereço público: todas respondem, as fontes Archivo e Poppins carregam, nenhuma imagem está quebrada e o ícone da aba aparece. Os endereços estão no README.

**Por que sem página de entrada:** é uma decisão do dono do estudo; a página inicial feita antes também tinha sido removida por não ter sido pedida.

### 39. 07/12 · Abertura animada refeita

**O que aconteceu:** o dono do estudo gostou da ideia da abertura, uma luz e depois o raio aparecendo, e pediu um design de apresentação mais profissional.

**O que se fez:** a animação virou uma sequência de cinco tempos, em cerca de cinco segundos: a luz cresce no escuro enquanto os círculos da marca se desenham; o contorno do raio é traçado no meio da luz; o raio acende, com um anel de luz e faíscas; o raio desliza para a esquerda e o nome se revela; um fio e a frase "Seu banco, com calma" fecham. Depois, o raio respira em repouso. Há botão e tecla R para repetir, e a animação respeita a opção "reduzir movimento".

**Defeito achado na conferência:** o raio aparecia acima da luz. Uma caixa vazia dentro da página dividia a tela em duas linhas e empurrava o conjunto para cima. Foi corrigido e conferido em sete instantes da animação.

### 40. 07/12 · README reescrito como narrativa

**O que aconteceu:** o dono do estudo pediu um README que explicasse o estudo passo a passo, amarrasse todos os documentos e seguisse uma ordem de informações e de narrativa, até a resolução.

**O que se fez:** o README virou uma história em onze capítulos, cada um com uma pergunta, o achado, uma imagem e o link do documento: por que importa, o que as fontes mostram, como o setor faz, para quem, como medir, o que fazer primeiro, a solução, a marca, o produto, o que chega ao cliente, e quanto vale e como provar. Abre com o problema em uma frase e a resposta em uma imagem (a proposta de uma página), com três formas de ler (2 minutos, 10 minutos ou tudo), e fecha com o que o estudo não sabe, os endereços publicados, a estrutura e os créditos.

**Conferência:** os números foram relidos contra os documentos de origem. Uma frase sobre as "quatro instruções" estava imprecisa e foi corrigida para os quatro canais e três conjuntos de telefones que a regra única registra.

### 41. 07/12 · Capa, resumo e histórico por etapas

**O que aconteceu:** o dono do estudo pediu para subir tudo ao GitHub com commits, organizar as tags, retirar o Claude como coautor, trocar a "resposta em uma imagem" do README por uma referência ao documento, acrescentar uma foto de capa e um resumo no topo, e fazer de todo o histórico uma sequência de etapas do projeto, em vários commits.

**O que se fez:**
- **README:** capa e resumo no topo. A proposta deixou de aparecer como imagem; o README aponta para o PDF e para os capítulos.
- **Coautor:** conferido, e nenhum commit tinha o Claude como coautor; todos os 50 tinham só o dono do estudo como autor. O GitHub também lista só ele como contribuidor.
- **Histórico:** os 50 commits foram reorganizados em **28 commits, um por etapa**, na ordem do estudo (enquadramento, três pesquisas, personas, métrica, priorização, quatro peças de solução, marca, protótipo em três etapas, design system, peças, organização, proposta, plano de experimento, publicação, abertura e README). Os commits de correção foram incorporados à etapa a que pertenciam. As datas originais foram mantidas, e a árvore de arquivos final ficou idêntica à anterior. Foi preciso um envio forçado, porque o histórico mudou.
- **Tags:** seis marcos e a versão 1.0; descrição e tópicos do repositório definidos.

**Cuidado com o envio forçado:** quem tivesse clonado o repositório antes ficaria com um histórico diferente. A cópia do histórico original ficou só na máquina local, na branch `backup/historico-original`, sem ser enviada ao GitHub.

### 42. 07/12 · Uma tag por commit

**O que aconteceu:** o dono do estudo pediu que cada commit fosse organizado em uma tag.

**O que se fez:** cada um dos 30 commits, um por etapa do projeto, recebeu uma tag `etapa-NN-nome`, de `etapa-01-enquadramento` a `etapa-30-registro-das-tags`. As seis tags de versão por marco e a `v1.0` continuam, como agrupamento das etapas. As tags têm a data do commit e como mensagem o título da etapa.

### 43. 07/12 · Estimativa financeira do problema

**O que aconteceu:** o dono do estudo pediu para explicar o problema, os dados, a solução e o impacto, e depois o custo do problema. Pediu então números de impacto financeiro, e que eles entrassem no README em uma seção detalhada e em um material só sobre essa estimativa, baseado nos dados que o estudo já tem.

**O que se fez:**
- **Conferência antes de responder:** ao citar os valores por cartão, faltava dizer a base. Foram relidos o README, o plano de experimento e a priorização. O valor é **por ano**, é **receita bruta** e é **teto** (supõe função crédito).
- **Conta refeita a partir da base simulada:** o novo `scripts/estimar_impacto.py` lê `data/sintetico/baseline.csv` e calcula cartões parados, receita por cenário, mix crédito e débito e contatos humanos. Os números do material saem dele.
- **Material novo:** [`07-estimativa-financeira.md`](1-descoberta/07-estimativa-financeira.md), com a conta passo a passo, dois gráficos, a sensibilidade ao tipo de cartão e ao mix, os limites e a lista de dados que faltam.
- **README:** a linha "Valor" do resumo foi reescrita e o capítulo 11 ganhou a seção "O impacto financeiro em detalhe".

```mermaid
flowchart LR
    A["Base simulada<br/>10.000 por mês"] --> B["33.492 cartões<br/>parados por ano"]
    B --> C["R$ 3,5 a 10,6 mi<br/>teto do problema"]
    B --> D["+4 pontos<br/>3.644 cartões"]
    D --> E["R$ 379 mil a 1,16 mi<br/>por ano"]
```

**O que o estudo mostra:** 36,8% dos cartões enviados a quem quer não chegam ao uso; o teto da receita perdida é de R$ 3,5 a 10,6 milhões por ano para cada 10.000 cartões enviados por mês. A solução, no cenário médio, recupera 11% disso. Só a receita tem valor em reais: o custo por contato, o custo de emissão e o custo da solução não existem no estudo, e o material diz isso.

**Registro:** [`1-descoberta/07-estimativa-financeira.md`](1-descoberta/07-estimativa-financeira.md).

### 44. 10/12 · README animado

**O que aconteceu:** o dono do estudo pediu para reformatar o GitHub com mais animações durante a leitura, deixando os fluxogramas e os gráficos animados e usando o livro de marca.

**A restrição:** o README do GitHub não executa JavaScript nem CSS próprio, e os fluxogramas em Mermaid não se mexem. O que o GitHub renderiza é **SVG animado** (CSS e SMIL dentro do arquivo). Por isso cada figura virou um SVG autônomo, com a paleta do livro de marca (menta, verde-profundo, névoa, abismo) e as fontes Archivo e Poppins embutidas, só com os caracteres usados.

**O que se fez:**
- **Capa animada** no lugar da imagem: título, descrição, foto, cartão e selos entram em sequência, e o cartão e os selos flutuam.
- **Números do estudo** logo no resumo, com a etiqueta do que é simulado, teto ou hipótese.
- **Faixa de progresso** antes de cada um dos 11 capítulos, com o ato da história (I o problema, II contexto e métrica, III a resposta, IV a prova), o capítulo atual e um raio que chega até ele.
- **Fluxogramas animados** no lugar do Mermaid: o mapa de leitura e a conta do impacto financeiro. Novos: o antes e depois da regra única e o desenho do experimento. Pontos de luz percorrem as setas.
- **Gráficos animados:** funil da Google Play, quatro instruções, passos do caminho, linha de base, RICE, cartões parados e cenários de receita. As barras crescem em sequência.
- **Acessibilidade:** cada figura tem título e descrição; quem ativou "reduzir movimento" no sistema vê tudo parado, já no estado final.

```mermaid
flowchart LR
    A["Mermaid<br/>parado"] --> B["SVG animado<br/>com a marca"]
    B --> C["Ciclo que se repete<br/>para quem rolar até a figura"]
```

**Decisão de desenho:** as animações do corpo do README repetem em ciclo, com uma pausa longa no estado final, porque quem lê só chega à figura depois de rolar a página. Só a capa toca uma vez.

**Limite:** os documentos dentro de `docs/` continuam com os gráficos estáticos e o Mermaid; só o README foi reformatado.

**Registro:** `scripts/gerar_animacoes.py` e `docs/img/anim/`.

### 45. 10/12 · Refino técnico e de alinhamento das animações

**O que aconteceu:** o dono do estudo achou o README animado bom, mas pediu mais um refino técnico, de design e de alinhamento: algumas figuras estavam desalinhadas, descentralizadas e pouco refinadas.

**O que se fez:** as 24 figuras foram renderizadas lado a lado, no estado final, e os defeitos foram listados antes de mexer.

| Defeito achado | Correção |
|---|---|
| Larguras e margens diferentes em cada figura (800, 900 e 1000 pixels; margens de 12 a 28) | Uma largura única de 840 pixels, perto da largura em que o GitHub mostra o README, e uma margem única de 32 |
| Texto de 11 a 12 pixels que encolhia para cerca de 10 na página | Corpo de 14,5, apoio de 12,5 e rodapé de 11,5, já na escala real |
| Quatro instruções fora do centro (margem direita de 12 contra 28 à esquerda) | Largura dos cartões calculada pela margem; botão centrado, com o anel de pulso em volta dele |
| "2.791 parados" estourava a caixa tracejada na linha de base | Texto curto, com a conta de largura feita pela fonte |
| Rótulos e valores encostando na borda nos gráficos de barras | Coluna de rótulos, barras e valores calculadas pelo texto mais largo, para o conjunto ocupar toda a largura útil |
| Primeiro bloco da conta financeira fora do centro entre os dois ramos | Posição calculada a meio caminho entre as duas linhas |
| Saídas da regra única assimétricas em relação ao eixo | Posições simétricas e subtítulo afastado dos canais |
| Rodapés sobrepondo blocos | Altura de cada figura calculada pelo conteúdo |
| Faixa de capítulo com o rótulo "capítulo N" espremido na borda | Numeração 1 a 11 sob todos os pontos, com o atual em destaque |
| Raio solto no fim do mapa, sem seta | Círculo com o raio, seta e legenda dentro da margem |

**O que também entrou:** uma marca discreta (o raio, em menta) no canto de cada figura, e blocos com o texto centrado na horizontal e na vertical, com ajuste automático do tamanho da fonte à largura da caixa.

**Registro:** `scripts/gerar_animacoes.py` (sistema de layout no início da seção de figuras).

### 46. 10/12 · O que chega ao cliente, em vitrines e fluxogramas

**O que aconteceu:** o dono do estudo pediu para formatar e melhorar a forma de mostrar o que chega ao cliente, porque as imagens não estavam em boa visualização, e para acrescentar dois fluxogramas explicando para que serve cada peça.

**O que estava ruim:** o capítulo 10 mostrava duas capturas de tela soltas, só do cartão do benefício, com fundo claro que destoava do tema escuro do GitHub, o envelope aberto cortado e nenhuma explicação da função de cada peça.

**O que se fez:**
- **Recortes novos** das peças, direto da página que as gera: oito imagens em alta resolução (carta e envelope, frente e verso, abertos e fechados, nos dois cartões), com fundo transparente e cortadas rente ao contorno. `scripts/recortar_pecas.py`.
- **Duas vitrines animadas**, uma da carta e uma do envelope, com as peças sobre uma mesa clara da marca, que dá contraste às versões escuras. Os botões "benefício" e "empréstimo" alternam sozinhos, e a sombra é desenhada no SVG, suave.
- **Dois fluxogramas animados.** A carta: cada parte responde a uma dúvida do cliente (é para mim, o que faço, para quem ligo, e se não conseguir, e se não pedi, e a senha), com o motivo de cada uma, até o cartão pronto para o primeiro uso. O envelope: viaja com a frente discreta, o cliente o abre, a aba e o forro repetem a instrução, e, se a carta se perder, a instrução continua no envelope.
- **Capítulo 10 reescrito** em três partes (a carta, o envelope e o que mais chega), com a tabela dos avisos por tipo de cartão e as regras de envio.

```mermaid
flowchart LR
    A["Captura solta<br/>só do benefício"] --> B["Vitrine animada<br/>nos dois cartões"]
    B --> C["Fluxograma:<br/>para que serve"]
```

**O que o estudo diz e não diz:** os fluxogramas só usam o que já está nos documentos das peças (textos, regras e motivos). O vídeo continua só como roteiro em quadros, e as peças não foram testadas com clientes.

**Registro:** `scripts/recortar_pecas.py`, `scripts/gerar_animacoes.py` e `docs/img/pecas/recortes/`.

### 47. 10/12 · Verificador técnico das figuras

**O que aconteceu:** o dono do estudo mandou uma captura do fluxograma do envelope com letras saindo das caixas ("Logo, destinatário e remetente." passava da borda do bloco 2 e "repetem a instrução" cruzava a borda do bloco 4) e pediu que a entrega só viesse depois de uma garantia do refino técnico.

**O erro:** as figuras tinham sido conferidas a olho, em tamanho reduzido, e os dois estouros passaram. A conferência visual não é garantia.

**O que se fez:** um verificador automático, `scripts/conferir_figuras.py`, que abre cada figura no Chrome, congela a animação no estado final (e nos dois cartões, nas vitrines) e mede cada texto com as fontes reais. Ele acusa:

| Problema | Regra |
|---|---|
| Texto que cruza a borda de uma caixa | Parte dentro, parte fora |
| Texto encostado | Menos de 6 pixels de folga |
| Texto fora do losango | Qualquer canto do texto fora da decisão |
| Texto fora da margem | Menos de 14 pixels da borda da figura |
| Dois textos sobrepostos | Os retângulos se cruzam |

**O que ele achou:** testado primeiro contra o defeito da captura, acusou os dois estouros e mais dois rótulos apertados ("Sim" e "Não"). Rodando nas 28 figuras, achou 9 problemas: os 4 do envelope, 1 em `numeros.svg` (o número cruzava a etiqueta "TETO") e 4 causados por um defeito de construção das vitrines (o texto dos botões era desenhado duas vezes, um sobre o outro).

**O que se corrigiu:** blocos do envelope refeitos (texto em três linhas curtas, bloco 4 mais largo, ilustração menor, rótulos "Sim" e "Não" mais largos); a etiqueta dos números virou cabeçalho do cartão, acima do número; cada botão das vitrines passou a ter um texto só visível por vez.

**Resultado:** 28 figuras conferidas, 0 problemas. Também foram revistas a olho em dobro de resolução.

**O que o verificador não garante:** ele mede texto contra caixas. Não avalia gosto, equilíbrio de espaço nem se as setas apontam para o lugar certo; isso continua sendo revisão visual.

**Registro:** `scripts/conferir_figuras.py`.

### Onde o estudo está

- **Definido:** o problema em uma frase, as evidências, o funil, as personas, as frentes de solução, o ponto de chegada, as métricas, a linha de base simulada e ancorada e a estimativa financeira do problema.
- **Feito na solução:** regra única, jornada futura, textos ao cliente e especificação dos avisos, da carta e do vídeo.
- **Feito na marca e no produto:** livro de marca do Ágil (26 lâminas), wireframes do app (18 telas, 7 fluxos), design system (tokens e 13 componentes) e protótipo em alta definição, navegável.
- **Feito nas peças:** carta, envelope, mensagens e roteiro do vídeo com a marca do Ágil.
- **Feito na proposta:** PDF de uma página para quem decide.
- **Feito no fechamento:** plano de experimento, usabilidade por hipóteses e declaração de limites.
- **Decidido não fazer:** teste com pessoas e especificação de regra, telefones e bastidores.
- **Publicado:** seis páginas e o PDF no GitHub Pages, com endereços separados e sem página de entrada.
