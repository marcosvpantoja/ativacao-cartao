# Evolução do produto e das decisões

Registro cronológico das decisões. Cada mudança traz antes, depois, motivo e fonte. Os horários são de Brasília. A narrativa do raciocínio está em [`linha-do-tempo.md`](linha-do-tempo.md).

```mermaid
timeline
    title Decisões que mudaram o estudo
    section 05/12/2026
        22h39 : Recorte no desbloqueio e na ativação
        23h00 : Acesso ao app entra como fator, sem trocar o problema
        23h22 : Quatro instruções oficiais para o mesmo desbloqueio
        23h44 : Problema em uma frase e ponto de chegada
        23h47 : Métrica principal, primeiro uso em 30 dias
        23h52 : Simulação ancorada em dados reais
    section 06/12/2026
        00h15 : RICE com ranking por tipo de cartão
        18h29 : Jornada completa enxuta e receita do cartão
        18h35 : RICE ancorado em referências externas
        18h48 : Regra única de desbloqueio
```

## 05/12/2026

### 22:39 · Início do estudo e recorte do problema

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Natureza do projeto | Rascunho de case para discussão | Estudo de caso público, independente, com dados sintéticos declarados | Decisão do dono do estudo |
| Recorte do problema | Autosserviço de cartão como problema, desbloqueio como subproblema | Desbloqueio e ativação como problema, autosserviço como contexto | A métrica principal cobria todas as tarefas, mas só o desbloqueio seria medido. Revisão do rascunho de 05/12/2026 |

### 22:46 · Análise das imagens públicas

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Imagens do banco | Tela do app e foto do cartão recebidas para análise | Analisadas e descritas em `docs/1-descoberta/`; arquivos fora do repositório | O material é do banco; o repositório é público |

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
| Acesso ao app e canais | Fora do case | O problema continua sendo desbloqueio e ativação. Acesso ao app (senha, reconhecimento facial, cadastro), falha do telefone e instrução contraditória entre canais entram como fatores da abordagem e da proposta de solução | 143 de 500 avaliações da App Store (29%) tratam de acesso e nenhuma de desbloqueio; reclamações de desbloqueio citam falha de cadastro e de telefone (`docs/1-descoberta/02-relatos-de-usuarios.md`). Proposta de trocar o problema por "acesso ao app" recusada pelo dono do estudo: o recorte de ativação se mantém e as evidências se somam à solução |

### 23:06 · Dados das lojas de apps

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Base quantitativa | Só 500 avaliações da App Store | 40.000 avaliações da Google Play (911 sobre cartão, 50 sobre desbloqueio) e 524 da App Store, com gráficos | Pedido do dono do estudo por dados de satisfação, reclamações e problemas só do processo de cartões. Ver `docs/1-descoberta/03-dados-de-cartoes.md` |
| Barreira principal do desbloqueio | Fluxo do app ou falta de orientação | Canal de apoio que não resolve (19 de 50) e acesso ao app (7 de 50); erro no próprio fluxo só em 2 | Leitura manual das 50 avaliações de desbloqueio da Google Play |
| Medida de satisfação | "NPS após a tarefa" | NPS do processo não é público; substitutos são as notas das lojas (média 2,41 nas avaliações de cartão), com ressalva: parte do público usa a avaliação como pedido de ajuda | 20 das 235 avaliações de 5 estrelas sobre cartão são reclamações |
| Reclame Aqui | Fonte de contagem por tema | Só nota geral e reclamações individuais; contagem depende de coleta manual | O site bloqueia leitura automática (403) e o estudo não contorna o bloqueio |

### 23:22 · Reclame Aqui

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Reclame Aqui (revisto em 05/12/2026) | Só nota geral | Reputação de seis meses, principais problemas de três anos e leitura de 38 reclamações de bloqueio ou desbloqueio | Coleta em navegador visível, com a verificação anti-robô resolvida pelo dono do estudo |
| Instrução de desbloqueio | Contradição entre canais vista em relatos | Contradição confirmada nas próprias respostas do banco: telefone (cartilha), app (2ª via), app ou loja (cartão benefício consignado), só loja (cartão magnético do benefício) | `docs/1-descoberta/03-dados-de-cartoes.md`, seção 3.4 |
| Tipo de cartão | A escolher | O tipo muda a regra de desbloqueio; o cartão do benefício do INSS exige loja no primeiro acesso, e o cartão consignado de benefício sem conta não tem app | Respostas do banco no Reclame Aqui (09 e 10/2026) |

### 23:26 · Funil dos dados até o recorte

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Leitura dos dados | Números por fonte, sem ligação entre si | Funil igual para as três fontes: base → negativas → sobre cartão → caminho até o primeiro uso → desbloqueio. Google Play: 19.121 → 570 → 165 → 35. App Store: 457 → 14 → 2 → 0. Reclame Aqui: 185 → 38 lidas → 13 → 4 | Pedido do dono do estudo: mostrar o caminho dos dados até o recorte. Ver `docs/1-descoberta/03-dados-de-cartoes.md` |
| Peso dos passos no caminho | Desbloqueio como centro | Na Google Play, acesso ao app (45%) e recebimento (27%) aparecem mais que o desbloqueio (21%) entre as 165 negativas do caminho | Funil da Google Play, seção 1.2 |

### 23:32 · Personas

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Personas | Rascunho com cliente novo, cliente pouco digital e operação | Principal: pensionista do INSS com cartão do benefício. Secundária: familiar ou procurador. Comparação e restrição da métrica: cliente que recebe o cartão com o empréstimo, às vezes sem pedir. Anti-persona: cliente digital de iPhone. Ator: atendente de loja e central | Pesquisas 1 a 3. Escolha do dono do estudo entre cinco perfis propostos. Ver `docs/1-descoberta/05-persona.md` |
| Tipo de cartão (decidido) | A escolher; recomendação: só o cartão do benefício do INSS | Os dois comparados: cartão do benefício do INSS e cartão múltiplo ou consignado do empréstimo | Decisão do dono do estudo. Tensão: dobra as jornadas e pode diluir a solução |
| Restrição da métrica de ativação | Ativação como métrica de apoio, sem condição | Ativação só entre quem quer o cartão, ou com proteção: reclamações de cartão não solicitado não podem subir | Relatos de cartão recebido sem pedido (Google Play) |

### 23:44 · O que o estudo resolve e onde chega

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Enunciado do problema | Desbloqueio e ativação, com fatores do caminho | "Clientes que recebem um cartão, principalmente pensionistas do INSS com o cartão do benefício, não chegam ao primeiro uso porque não sabem qual canal desbloqueia o cartão deles, e os caminhos até o desbloqueio falham ou se contradizem" | Funil e leitura das pesquisas 1 a 3. Aprovado pelo dono do estudo |
| Frentes de solução | Abertas | Regra única por tipo de cartão, caminho guiado até o primeiro uso, motivo do bloqueio, caminho para familiar e procurador | Escolha do dono do estudo entre as quatro propostas |
| Ponto de chegada | Aberto | Especificação, protótipo navegável e plano de experimento com dados sintéticos | Escolha do dono do estudo: as três entregas |

### 23:47 · Métricas e linha de base simulada

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Métrica principal | "Solicitações de cartão resolvidas no app" (rascunho) | Primeiro uso em até 30 dias, entre cartões enviados a quem quer o cartão | Mede o fim do problema ("não chegam ao primeiro uso"). Escolha do dono do estudo entre três opções; alternativas viraram apoio (acerto de canal, contatos por cartão ativado) |
| Denominador da métrica principal | Cartões entregues | Cartões enviados | Recebimento é 27% das queixas do caminho; contar a partir da entrega esconderia quem não recebeu |
| Natureza dos dados | Dados sintéticos para demonstrar o método | Toda a etapa de métricas é hipótese; linha de base simulada com 10.000 cartões, calibrada com a composição de barreiras da pesquisa 3 (diferença máxima de 7 pontos) | Decisão do dono do estudo: sem dados reais, simular a partir das pesquisas. Ver `docs/1-descoberta/06-metricas.md` e `scripts/simular_baseline.py` |
| "NPS após a tarefa" | Métrica de apoio | CSAT após o desbloqueio, como proteção | Era CSAT na definição |

### 23:52 · Ancoragem da simulação nos dados reais

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Ancoragem da simulação | Parcela do benefício em 40% (suposição); verossimilhança só pela mistura de barreiras | Parcela do benefício em 20% (dado real da base); verossimilhança checada em quatro pontos: mistura de barreiras (diferença máxima de 3 pontos), peso do benefício entre as fontes (23% contra 9% e 26%), ordem de grandeza pelo Banco Central (41% dos cartões de crédito emitidos ativos) e sensibilidade (57% a 69%) | Pedido do dono do estudo: trabalhar com dados que se aproximem dos reais e justificar a simulação no topo da etapa de métricas |
| Linha de base | 65,1% de primeiro uso em 30 dias | 63,2% (benefício 67,0%, empréstimo 61,9%) | Consequência da nova parcela do benefício e da recalibração |

### 23:53 · Revisão e imagens

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Visualização dos dados | Gráficos Mermaid, alguns com barras fora de escala ou dez barras alternadas | Seis gráficos em SVG em `docs/img/`, gerados por `scripts/gerar_graficos.py`; Mermaid mantido para fluxos, jornadas e temas | Pedido do dono do estudo: gráficos, imagens e prints para melhorar a leitura |
| Prints de evidências | Não havia | Fora do repositório por enquanto | São material do banco e de terceiros; exigiriam anonimização antes de publicar |

## 06/12/2026

### 00:15 · Solução e priorização

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Método de priorização | Proposta de estimar o impacto pelo simulador da etapa 1 | RICE clássico, com alcance tirado da linha de base simulada e impacto, confiança e esforço por julgamento declarado | Escolha do dono do estudo. O simulador devolveria como número o efeito que nós mesmos supuséssemos |
| Cartão que orienta a priorização | Foco narrativo no cartão do benefício (Dona Cida) | Dois rankings, um por tipo de cartão | Na simulação, o cartão do empréstimo tem 80% do volume e o pior acerto de canal (47,5%); o do benefício tem mais contatos por cartão (1,50) e o público mais vulnerável. Escolha do dono do estudo |
| Soluções | Quatro frentes, sem soluções | Nove candidatas; envelope por tipo de cartão lidera os dois rankings; a regra única vira pré-requisito | `docs/2-solucao/00-priorizacao.md` |
| Escopo do protótipo | Suposto só para o cartão do benefício | Os dois tipos de cartão | Decisão do dono do estudo (06/12/2026). O pacote da primeira entrega segue em revisão |
| Leitura da nota de impacto | Escala citada sem explicação | Tabela com o significado de cada degrau, exemplos do estudo e uma conta completa | Pedido do dono do estudo: a nota de impacto não estava clara |

### 18:29 · Decisões para fechar a etapa 2

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Primeira entrega | Proposta: regra única + envelope + aviso + loja (benefício) + tela inicial (empréstimo) | Jornada completa enxuta: uma versão mínima de cada uma das quatro frentes | Escolha do dono do estudo: mostrar a solução de ponta a ponta. O RICE passa a definir a profundidade de cada frente, não a entrada |
| Nota de impacto | Julgamento numa escala de cinco degraus | Ancorada em referências externas públicas (outros bancos, fintechs, estudos) | Escolha do dono do estudo, para tornar a priorização defensável |
| Envelope por tipo de cartão | 1º nos dois rankings, com confiança de 50% | Em espera até buscar evidência pública do que vem hoje no envelope | Escolha do dono do estudo: subir ou derrubar a confiança antes de decidir |
| Argumento central da proposta | Não definido | Receita do cartão: mais cartões no primeiro uso, mais transação e crédito ativo | Escolha do dono do estudo. A proteção contra cartão não solicitado continua valendo |

### 18:35 · RICE revisado com referências externas e entregáveis finais

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Régua do RICE | Impacto e confiança por julgamento | Impacto pelo tamanho do efeito em referência do mesmo mecanismo; confiança de 80% só com efeito medido por fornecedor, rede ou consultoria, e de 50% sem referência ou só com análogo | Pesquisa de referências: quase não há evidência independente; a régua separa efeito medido de lógica do estudo |
| Envelope por tipo de cartão | Impacto 2/1, confiança 50% | Impacto 1/0,5, confiança 80% | FAQ oficial: a correspondência traz QR Code para o app, só serve a quem tem conta digital. Piloto de fornecedor: +1 a 3% de ativação |
| Aviso de envio e entrega | Impacto 1, 4º nos dois rankings | Impacto 2; 1º no empréstimo, 3º no benefício | ICICI Bank (Mastercard, 2025): ativação no mês de 3,6% para 7,6% |
| Regra única, tela inicial, loja, motivo do bloqueio | Confiança 80% | Confiança 50% | Nenhuma referência de efeito no mesmo mecanismo |
| Argumento de receita | Sem números | Crédito ativo: R$ 104 a R$ 209 por ano de intercâmbio, R$ 212 a R$ 317 com anuidade; débito: R$ 16 a R$ 31; proteção pela Súmula 532 do STJ | Banco Central, Abecs, tabela de tarifas e prospecto F-1 do banco |
| Entregáveis finais | Especificação, protótipo e plano de experimento; depois, seis entregáveis propostos | Três: protótipo do app em HTML, peças físicas e mensagens, proposta de uma página; o resto vira anexo | Decisão do dono do estudo: entrega mais palpável e enxuta |

### 18:48 · Regra única de desbloqueio por tipo de cartão

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Critério do canal | Varia por fonte: conta digital (FAQ), tipo de cartão (respostas), nenhum (cartilha) | Tipo de cartão + ter ou não conta digital com app | Junta os dois critérios que o próprio banco usa. `docs/2-solucao/01-regra-unica.md` |
| Telefone de desbloqueio | Três conjuntos de números nas fontes oficiais | Um telefone único de desbloqueio (decisão de desenho) | FAQ, cartilha e contratos citam números diferentes |
| Plano B do cartão do empréstimo | Telefone só na cartilha do consignado | Telefone único como plano B oficial quando o app falha | Acesso ao app é a maior barreira; Procon-SP: 53,9% dos idosos já ficaram sem atendimento só por app |
| Segunda via | Sempre pelo app (resposta do banco, 05/2026) | Segue a regra do cartão original | A regra atual exclui quem não tem conta digital |
| Plano B do benefício sem conta | Não existia | Familiar ou procurador cadastrado, na loja | O primeiro desbloqueio é presencial por segurança e não muda |

### 18:55 · Regra de documentos visuais

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Atributos visuais | Gráficos em parte dos documentos | Todo documento leva fluxograma, diagrama, gráfico ou imagem, e prints reais quando há fonte pública | Pedido do dono do estudo; vale para as próximas entregas |
| Prints reais | Nenhum no repositório | Recortes de documentos públicos: FAQ e cartilha do banco (só texto, sem marca) e gráfico do Procon-SP, em `docs/img/prints/` | Prints de avaliações e reclamações ficam para depois: exigem navegador e anonimização dos nomes |

### 19:22 · Regra única validada

| Decisão | Proposta (18:48) | Validado | Motivo |
|---|---|---|---|
| Telefone de desbloqueio | Um telefone único | Um telefone por tipo de cartão: empréstimo e benefício | Escolha do dono do estudo: atendimento especializado na regra de cada cartão. A carta imprime só o número do cartão, então o cliente não precisa saber o tipo |
| Plano B do cartão do empréstimo quando o app falha | Telefone | Telefone ou loja, à escolha do cliente | Escolha do dono do estudo |
| Segunda via | Segue o cartão original | Mantido | Validado como proposto |
| Plano B do benefício sem conta | Familiar ou procurador | Atendimento agendado pelo telefone do benefício, na loja que resolve aquele cartão | Escolha do dono do estudo. Quem não pode ir segue pela frente de familiar e procurador |

### 19:25 · Jornada futura

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Comunicação com o cliente | O cliente pergunta depois que trava | O banco avisa no envio, na entrega e no dia 7 sem desbloqueio, sempre com a regra do cartão | Recebimento é 27% das queixas do caminho; o aviso é a solução mais bem sustentada no RICE revisado |
| Proteção contra cartão não solicitado | Só na métrica | Opção "não pedi este cartão" já no primeiro aviso | Súmula 532 do STJ; risco registrado na persona do Seu Valdir |
| Familiar ou procurador | Frente sem desenho | Caminho mínimo: o telefone do benefício informa e agenda o cadastro do procurador, sem sistema novo | Jornada completa enxuta; a regra só aparecia depois da reclamação |
| Telas e peças | Lista genérica | Lista de telas do protótipo e de peças físicas derivada da jornada | `docs/2-solucao/02-jornada-futura.md`, seção 5 |

### 19:27 · Práticas do setor para quem não pode ir à loja

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Base dos planos B | Desenho do estudo | Comparado com o setor: procurador é comum (regra do INSS); agendamento é comum lá fora (Espanha) e raro aqui (só Mercantil); visita em casa é rara | `docs/1-descoberta/04-praticas-do-setor.md` |
| Jornada da Márcia | Familiar ou procurador como um caso só | Separa procurador de representante legal | Portaria INSS 1.347/2026: a biometria do procurador não identifica o titular |
| Próxima fase | Não existia | Desbloqueio sem ir à loja por reconhecimento facial e cartão do cuidador com limite | Índia (19 milhões de provas de vida digitais) e Reino Unido (Lloyds, Starling) |
| RICE | Preparação da ida à loja com confiança de 50% | Mantido | Nenhuma fonte mede o efeito sobre a ativação |

### 19:36 · Decisões para os textos ao cliente

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Tratamento | Não definido | Pelo primeiro nome, com recurso de áudio nas telas do app para ouvir o conteúdo | Escolha do dono do estudo, pensando no público idoso com pouca familiaridade digital |
| Canais de mensagem | SMS ou WhatsApp | SMS, WhatsApp e push do app | Escolha do dono do estudo: o push alcança quem tem app (Seu Valdir) |
| Carta do envelope | Instrução por tipo de cartão | Carta com passo a passo ilustrado, design diferente da carta bancária comum, e vídeo explicativo enviado pelo WhatsApp | Escolha do dono do estudo |
| Marca do protótipo | Banco fictício neutro | **Banco Sereno**, identidade própria, sem imitar o Agibank | Protótipo público com marca real ou parecida pode ser usado para enganar clientes; escolha do nome pelo dono do estudo |

### 19:55 · Textos ao cliente

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Mensagens | Lista de momentos | 11 mensagens por canal (WhatsApp, SMS, push) para os dois cartões, com a regra do cartão, o plano B e "não pedi" | `docs/2-solucao/03-textos-ao-cliente.md` |
| Carta do envelope | Instrução por tipo de cartão | Direção de correspondência pessoal (referência enviada pelo dono do estudo); caligrafia só na saudação, passos em letra grande sem serifa | Legibilidade para baixa visão |
| Interior do envelope | Não existia | Ideia: estampa botânica repetindo a instrução do cartão, cor por tipo. Registrada como ideia, a evoluir no protótipo | Sugestão do dono do estudo |
| Vídeo e áudio | Não existia | Vídeo de 1 minuto no WhatsApp por cartão; botão Ouvir em cada tela do app | Escolha do dono do estudo |

### 19:59 · Especificação dos avisos, da carta e do vídeo

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Formato | Não definido | História com critérios de aceite no formato Dado, Quando, Então | Escolha do dono do estudo |
| Escopo da primeira versão | Quatro partes da solução | Só avisos, carta e vídeo: seis itens (A1 a A6) | Escolha do dono do estudo. Regra e telefones, app e bastidores ficam para a próxima versão |
| Cartão cancelado por "Não pedi" | Só na métrica | Sai do denominador, não recebe carta nem avisos e deixa registro de data e canal | Súmula 532 do STJ; métrica só conta quem quer o cartão |
| Lembretes | Um lembrete no dia 7 | No máximo um por semana até o dia 30, e nada depois | Evitar cobrança excessiva; precisa de teste |


### 07/12 · Nome do banco fictício

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Nome do banco do protótipo | Banco Sereno | **Banco Ágil**, mantendo identidade própria (paleta petróleo e areia, sem logo, cores ou tom do Agibank) | Escolha do dono do estudo. O nome lembra a palavra do mercado, então a regra de não imitar a marca real continua valendo |

### 07/12 · Livro de marca

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Visual da marca | Paleta areia e petróleo, tom acolhedor | Sóbrio, cores profundas: verde-profundo, menta, névoa, abismo | Pedido do dono do estudo: é um banco |
| Paleta | Petróleo, âmbar, lavanda, azul-gelo | Menta `#40FFBC`, verde-profundo `#003734`, névoa `#D2FCE3`, abismo `#001410`, branco, progresso `#23C48E` | Referência Kollab (Behance) indicada pelo dono do estudo |
| Mascote | "Fagulha", raio de feltro com rosto | Cancelado. O raio é só o símbolo | Pedido do dono do estudo, com a nova referência |
| Cor por tipo de cartão | Lavanda e azul-gelo | Empréstimo verde-profundo; benefício menta | Usar só a paleta da marca |
| Texto sobre menta ou progresso | Livre | Menta nunca sobre fundo claro; branco nunca sobre progresso | Contraste de 1,3:1 e 2,2:1 |

### 07/12 · Livro de marca refeito

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Formato do livro | Página corrida com 16 seções e desenhos | 26 lâminas na ordem e composição da referência, com fotos e mockups | Pedido do dono do estudo: réplica fiel da referência Kollab |
| Logotipo | "ágil" em minúsculas com raio no acento | Símbolo do raio ao lado da palavra "Ágil", como o K da referência | Definição do dono do estudo |
| Símbolo | Raio arredondado com gradiente | Raio plano de duas formas encaixadas, com junções em curva e grade de construção | Mesmo princípio de construção da referência |
| Tipografia | Sora e Atkinson Hyperlegible | Archivo Expandida e Poppins | Aproximar da referência (Bomstad Display e Poppins) com fontes livres |
| Imagens | Só desenhos | Fotos do Unsplash com créditos, pessoas recortadas | Pedido do dono do estudo |
| O que não se copia | Não definido | Logotipo, textos e fotos da referência ficam de fora; a inspiração é declarada | Evitar plágio em portfólio público |

### 07/12 · Revisão das peças com foto

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Tratamento de foto | Recortes de fundo, cena de tecido e outdoor fotografado | Foto dentro de forma de canto arredondado, com luz em diagonal; recorte só no retrato de estúdio | O dono do estudo aprovou apenas esses dois modelos |
| Capa | Cartão dentro de uma dobra de tecido | Composição plana: foto, cartão e título | Mesmo motivo |
| Outdoor | Arte aplicada em perspectiva sobre foto de estrada | Anúncio plano | Mesmo motivo |
| Fotos | 12 de autores diferentes | Série única para os clientes (7 fotos), mais os retratos de equipe | Unidade de luz e ambiente |
| Cor das lâminas exportadas | Levemente lavada | Igual à paleta (`#40FFBC`) | A captura vinha no perfil de cor da tela; passou a ser convertida |

### 07/12 · Design system

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Sistema de componentes | Só o livro de marca | Tokens e 13 componentes em `agil.css` | Pedido do dono do estudo; base para a alta definição |
| Cor de erro e de atenção | Não existiam | `#B42318` e `#7A4B00` | O app precisa sinalizar erro e bloqueio |
| Botão principal em fundo claro | Menta | Verde-profundo com texto branco | Contraste de menta sobre branco é 1,3:1 |
| Fonte do texto no app | Em aberto | Poppins regular, 18 px no mínimo | Manter a marca sem usar o peso fino |
| Botões no livro de marca | "Abertura" e "Protótipo" flutuantes | Removidos | Pedido do dono do estudo |

### 07/12 · Protótipo em alta definição

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Protótipo | Versão 1, anterior à marca | 18 telas com o design system, 7 fluxos navegáveis | Etapa 2 do protótipo, depois dos wireframes aprovados |
| Tela inicial | Igual em qualquer estado | Reflete o estado: chegou, hora marcada, falta um passo | Coerência entre telas |
| Plano B do empréstimo | Loja como botão | App e telefone como botões; loja como aviso | Regra única: o telefone desbloqueia |
| Senha | Aceitava qualquer sequência | Recusa as óbvias, como 1234 | Segurança |

### 07/12 · Simplificação para a terceira idade

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Campos de número | Campo largo | Quatro casas de um dígito | Pedido do dono do estudo; a pessoa vê quantos números faltam |
| Senha | Senha e repetição (8 números) | Digitada uma vez (4 números), com "Mostrar os números" | Mais direto para a terceira idade |
| Teclado | Do aparelho | De números, grande, na tela | Não cobre o botão nem muda de teclado |
| CPF no app | Pedido no passo 1 | Não pedido | O app já identifica o cliente. A regra única continua exigindo CPF no telefone |
| Telas com rolagem | Duas | Nenhuma | Achado da análise automática |
| Página de teste | Rodapé ilegível | Três colunas com aviso legível | Pedido do dono do estudo |

### 07/12 · Peças físicas e mensagens

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Estilo da carta | Correspondência pessoal, caligrafia e estampa botânica | Marca do Ágil, faixa na cor do cartão | A marca mudou depois da direção original |
| Frente do envelope | Sem definição | Discreta, sem citar o cartão | Segurança: não anunciar o conteúdo |
| Interior do envelope | Estampa botânica com a instrução | Padrão do raio com a instrução e o telefone | Mantém a ideia do dono do estudo, na marca nova |
| Passo do empréstimo na carta e no vídeo | Cartão e CPF | Só os 4 últimos números | Coerência com o app |
| Rascunhos antigos | `docs/img/pecas/*.svg` | Removidos | Substituídos pelas peças finais |

### 07/12 · Refino das peças e ícone das páginas

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Ícone da aba | O do navegador, ou de outro projeto | Raio do Ágil em todas as seis páginas | Pedido do dono do estudo |
| Carta | Só texto na saudação | Miniatura do cartão ao lado, na cor do tipo | A pessoa reconhece o cartão que tem na mão |
| Interior do envelope | Vazio | Carta aparecendo, com a faixa | Mostra a peça em uso |
| Quadros do vídeo | Ícone solto e frase | Número do passo, legenda em bloco e progresso | Leitura mais clara do roteiro |

### 07/12 · Organização do repositório

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Pastas de `docs/` | `etapas`, `pesquisa`, `solucao`, `marca`, `design-system`, `prototipo`, `pecas`, sem ordem | `1-descoberta` a `6-pecas`, na ordem do estudo | Pedido do dono do estudo; a árvore passa a contar a história |
| Entrada | Só o README | Só o README. Uma página inicial chegou a ser criada e foi removida | Não foi pedida; o dono do estudo considerou desnecessária |
| Ícone da aba | Só SVG | ICO, PNG e ícone de toque | O Safari não usa SVG como ícone de aba |
| Links | Conferidos à mão | `scripts/conferir_links.py` | Evitar link quebrado depois de mover arquivos |
| Servidor local | `python3 -m http.server` | `scripts/servir.py`, que redireciona os endereços antigos | As abas abertas caíram depois da renumeração |
| Padrão do envelope aberto | Dois desenhos, um na aba e outro no forro | Um padrão único, com a dobra entre duas linhas | As linhas não casavam na dobra |

### 07/12 · Proposta de uma página

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Formato | Documento no repositório | PDF de uma página, sem página web | Definição do dono do estudo |
| Meta do piloto | Em aberto | Continua em aberto, dita no rodapé | Depende do plano de experimento e de dados reais |

### 07/12 · Fechamento do estudo

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Teste com pessoas | Pendente, com roteiro | Descartado; usabilidade tratada por hipóteses com dados reais e limites declarados | Decisão do dono do estudo |
| Meta do piloto | Em aberto | Três cenários: +2, +4 e +6 pontos, cada um com referência pública | Escolha do dono do estudo |
| Especificação de regra, telefones, app e bastidores | Pendente | Não será feita; declarada como risco | Decisão do dono do estudo |
| Prazo do piloto | Três meses | Três meses, que detecta ganhos de 4 pontos ou mais; +2 pontos pede cerca de 2,5 meses de envio | Cálculo do tamanho da amostra |
| GitHub Pages | Previsto | Pendente de decisão | O dono do estudo não entendeu o que é nem se é obrigatório |

### 07/12 · Publicação

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| GitHub Pages | Pendente de decisão | Publicado, a partir de `docs/`, com `.nojekyll` | Pedido do dono do estudo |
| Página de entrada | Uma página inicial chegou a ser criada e removida | Nenhuma; endereço raiz sem página; links separados no README | Decisão do dono do estudo |

### 07/12 · Abertura animada

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Abertura | Clarão de tela cheia e o raio caindo | Luz que cresce, raio traçado e aceso, nome revelado e frase; cinco tempos | Pedido do dono do estudo: mais profissional, mantendo "luz e depois o raio" |
| Movimento reduzido | Sem tratamento completo | Mostra o estado final, sem animar | Acessibilidade |

### 07/12 · README

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Estrutura do README | Roteiro, tabela de etapas e lista de documentos | Narrativa em onze capítulos, do problema à prova, cada um com pergunta, achado, imagem e link | Pedido do dono do estudo: ordem de informações e storytelling até a resolução |
| Abertura do README | Descrição do estudo | Problema em uma frase e a resposta em uma imagem, com três tempos de leitura | Quem decide lê em dois minutos |

### 07/12 · Histórico e tags

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Histórico do Git | 50 commits, com correções e refeitos misturados | 28 commits, um por etapa do projeto, com as datas originais | Pedido do dono do estudo |
| Coautoria | Sem coautor nos commits | Sem coautor: conferido, sem mudança necessária | Pedido do dono do estudo |
| Tags | Nenhuma | `v0.1-descoberta` a `v0.6-proposta-e-experimento` e `v1.0` | Pedido do dono do estudo |
| Tópicos do repositório | Nenhum | 16 tópicos e descrição | Descoberta do repositório no GitHub |
| README | "Resposta em uma imagem" | Capa e resumo no topo; a resposta é uma referência ao PDF | Pedido do dono do estudo |
| Tags | Seis marcos e a v1.0 | Mais uma tag por commit: `etapa-01` a `etapa-30` | Pedido do dono do estudo: cada commit em uma tag |

### 07/12 · Estimativa financeira

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Valor do problema | Uma frase: cada ponto vale 911 cartões, de R$ 95 a 290 mil | Conta completa: 33.492 cartões parados por ano, teto de R$ 3,5 a 10,6 milhões, três cenários, mix de crédito e atendimento | Pedido do dono do estudo: números de impacto financeiro |
| Material | Nenhum documento só sobre o valor | `1-descoberta/07-estimativa-financeira.md`, com dois gráficos e a lista de dados que faltam | Pedido do dono do estudo |
| Cálculo | Conta feita à mão no plano e na priorização | `scripts/estimar_impacto.py` lê a base simulada e imprime as tabelas | Os números do material precisam ser reproduzíveis |
| Custo de atendimento | "Atendimento caro", sem número | Volume em contatos (60.576 por ano) e custo por R$ 1 de contato; sem valor em reais | O custo por contato é desconhecido e não foi inventado |
| README | Parágrafo curto de valor | Seção detalhada no capítulo 11 e linha "Valor" do resumo reescrita | Pedido do dono do estudo |
| Tags | `etapa-01` a `etapa-30` | Mais uma, `etapa-31-estimativa-financeira` | Cada commit é uma etapa com tag |

### 10/12 · README animado

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Formato das figuras do README | Mermaid e SVG estáticos, em azul e laranja | SVG animado, com a paleta e as fontes do livro de marca embutidas | Pedido do dono do estudo: leitura dinâmica. O GitHub não executa JavaScript, mas renderiza SVG animado |
| Capa | Imagem fixa | Capa animada; a imagem fixa fica só como prévia de compartilhamento | Pedido do dono do estudo |
| Navegação | Só a tabela "Como ler" | Faixa de progresso antes de cada capítulo, com os quatro atos da história | Orientar quem lê sobre onde está |
| Fluxogramas | Dois em Mermaid | Mapa de leitura e conta do impacto, animados; mais o antes e depois da regra única e o desenho do experimento | O Mermaid não anima |
| Repetição | Não se aplica | Figuras do corpo repetem em ciclo, com pausa no estado final; a capa toca uma vez | A figura só aparece depois da rolagem |
| Movimento reduzido | Não se aplica | Figuras paradas, no estado final | Acessibilidade |
| Tags | `etapa-01` a `etapa-30` | Mais uma, `etapa-32-readme-animado` | Cada commit é uma etapa com tag |

### 10/12 · Refino das animações

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Largura das figuras | 800, 900 e 1000 pixels | 840 pixels para todas, exceto a capa | Pedido do dono do estudo: alinhamento. O texto das figuras largas encolhia na página |
| Margens | De 12 a 28 pixels, conforme a figura | 32 pixels em todas | Alinhar o título, o conteúdo e o rodapé |
| Tamanho do texto | De 11 a 12 pixels | Corpo 14,5, apoio 12,5 e rodapé 11,5 | Legibilidade na escala real |
| Layout dos gráficos | Posições fixas | Posições calculadas pela largura do texto, para o conjunto ocupar a largura útil | Rótulos encostavam na borda e valores estouravam as caixas |
| Faixa de capítulo | Rótulo "capítulo N" sob o ponto atual | Numeração de 1 a 11 sob todos os pontos | O rótulo ficava espremido e cortava na borda |
| Marca | Só na capa e na faixa de capítulo | Raio discreto no canto de cada figura | Refino de design |
| Tags | `etapa-01` a `etapa-32` | Mais uma, `etapa-33-refino-das-animacoes` | Cada commit é uma etapa com tag |

### 10/12 · O que chega ao cliente

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Imagens da carta e do envelope no README | Duas capturas de tela, só do benefício, com fundo claro e o envelope aberto cortado | Recortes novos de alta resolução, com fundo transparente, nos dois cartões, mostrados em vitrines animadas sobre uma mesa clara | Pedido do dono do estudo: as imagens não estavam em boa visualização |
| Explicação das peças | Uma frase e uma tabela nos documentos | Um fluxograma animado para a carta e outro para o envelope | Pedido do dono do estudo: para que serve cada peça |
| Sombra das peças | Gravada na imagem, virava um halo ao reduzir as cores | Desenhada no SVG, suave | Defeito achado na conferência |
| Capítulo 10 | Parágrafo e duas imagens | Três partes: a carta, o envelope e o que mais chega | Ordem de leitura |
| Tags | `etapa-01` a `etapa-33` | Mais uma, `etapa-34-o-que-chega-ao-cliente` | Cada commit é uma etapa com tag |

### 10/12 · Verificador técnico das figuras

| Decisão | Antes | Depois | Motivo e fonte |
|---|---|---|---|
| Como se confere uma figura | A olho, em tamanho reduzido | Verificador automático que mede cada texto no navegador, com as fontes reais, e acusa texto que cruza, encosta, sai da margem ou se sobrepõe | O dono do estudo apontou letras saindo das caixas que a conferência visual deixou passar |
| Critério de "pronto" | A figura parecer boa | `conferir_figuras.py` sem nenhum problema, mais revisão visual em dobro de resolução | Pedido do dono do estudo: garantia do refino técnico antes da entrega |
| Fluxograma do envelope | Texto do bloco 2 e do bloco 4 passando da borda | Textos quebrados em linhas curtas e blocos redimensionados | Defeito apontado pelo dono do estudo |
| Botões das vitrines | Texto desenhado duas vezes, um sobre o outro | Um texto só visível por vez | Achado do verificador |
| Cartão de "teto" nos números | Etiqueta cruzando o número | Etiqueta como cabeçalho do cartão | Achado do verificador |
| Tags | `etapa-01` a `etapa-34` | Mais uma, `etapa-35-verificador-das-figuras` | Cada commit é uma etapa com tag |
