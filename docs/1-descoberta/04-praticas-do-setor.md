# Pesquisa 4: como o setor atende quem não pode ir à loja

Levantamento de 06/12/2026, só com fontes públicas. **Pergunta:** os planos B da regra única (atendimento agendado, familiar ou procurador, visita a acamados) são prática do setor? Como bancos do Brasil e do mundo fazem? Há estatística de resultado?

## Resumo

| Prática | No Brasil | No mundo | Resultado medido sobre a ativação de cartão? |
|---|---|---|---|
| Atendimento agendado e preferencial | **Pouco comum.** Documentado só no Mercantil, para o primeiro atendimento do INSS | **Comum.** Espanha: protocolo dos bancos com caixa das 9h às 14h, atendimento preferencial e telefone dedicado | Não. A Espanha mede adesão (81% das agências), não resolução |
| Familiar, procurador ou representante legal | **Comum, por regra do INSS.** O banco segue o cadastro do INSS | **Comum e regulado.** Reino Unido, Canadá, Austrália, Japão | Não |
| Cartão próprio para o cuidador | Não encontrado | Reino Unido: Lloyds e Starling, com limite e sem uso online | Não |
| Visita em casa | **Rara em banco.** Quem visita é o INSS. A lei estadual do Rio que obrigava bancos foi derrubada pelo STF | **Rara.** Só a Índia obriga, para clientes com 70 anos ou mais | Não. Na Índia, o próprio banco central constatou baixa adesão |
| Biometria remota | Prova de vida do INSS por cruzamento de bases | Índia: 19 milhões de provas de vida digitais em 2025-26, 60% por reconhecimento facial | Não sobre cartão, mas mostra escala com aposentados |

**Conclusão:** procurador é prática comum; atendimento agendado é comum lá fora e pouco comum aqui; visita em casa é rara. Nenhuma fonte mede o efeito dessas práticas sobre a ativação de cartão. Elas sustentam **necessidade** e **prática do setor**, não impacto.

```mermaid
quadrantChart
    title Prática do setor e escala comprovada (estimativa do estudo)
    x-axis Rara no setor --> Comum no setor
    y-axis Sem escala comprovada --> Escala comprovada
    quadrant-1 Prática madura
    quadrant-2 Escala sem difusão
    quadrant-3 Experimental
    quadrant-4 Difundida sem medição
    Procurador: [0.85, 0.30]
    Atendimento agendado: [0.55, 0.70]
    Cartao do cuidador: [0.30, 0.15]
    Visita em casa: [0.12, 0.25]
    Biometria remota: [0.35, 0.90]
```

## 1. Brasil

| Quem | O que faz | Tipo de fonte |
|---|---|---|
| Mercantil | Agendamento do primeiro atendimento do INSS pelo app, WhatsApp e 0800; o agendamento gera uma senha para levar à agência. Usa "ter ou não representante legal" como uma das 9 variáveis do seu escore de vulnerabilidade | Empresa e Guia Febraban 2023 |
| Caixa | Quem não consegue ir ao banco faz a prova de vida por procurador cadastrado no INSS | Empresa |
| Bradesco | Se há procurador ou representante legal, a prova de vida é sempre na agência | Empresa |
| Agibank | Cartilha manda desbloquear pelo 0800 730 0003; o aviso de privacidade prevê tratar dados do procurador. Agendamento em loja não documentado | Empresa |
| INSS | Cadastra procurador e representante legal no Meu INSS. O procurador autorizado pode retirar o cartão do benefício no banco. Faz prova de vida em casa para acamados e hospitalizados | Oficial |
| Iprev-DF (servidores do DF, não INSS) | Visita para prova de vida: 155 visitas de janeiro a julho de 2024 | Oficial |
| Itaú, Santander, PAN, BMG, C6, Inter, Nubank, Banco do Brasil | Nada público sobre agendamento, procurador ou visita, além da prova de vida por biometria no app do BB | |

**Demanda por visita em casa no INSS (2021):** dos pedidos feitos, cerca de um terço virou visita concluída.

```mermaid
xychart-beta
    title "INSS: prova de vida em casa, 2021"
    x-axis ["Pedidos", "Visitas concluídas"]
    y-axis "Quantidade" 0 --> 90000
    bar [82788, 28616]
```

Fonte: INSS, via Brasil61, 08/07/2021. É o único número público encontrado.

### Regras que valem

| Regra | O que diz | Obrigatória? |
|---|---|---|
| Portaria INSS 1.347, de 18/06/2026 | A biometria do procurador **não** comprova a identidade do beneficiário; vale a do titular ou a do representante legal (curador, tutor). Dispensa maiores de 80 anos e quem não pode se deslocar por mais de 30 dias, com atestado | Sim. Fonte: Forbes, 06/2026 |
| Resolução CMN 4.949/2021 | Tratamento justo considerando vulnerabilidades (art. 3º); proíbe dificultar o atendimento presencial (art. 5º); exige política de relacionamento (art. 6º). Não fala de procurador nem de visita | Sim |
| Autorregulação Febraban, normativo SARB 24/2021 | Identificar e proteger clientes vulneráveis, inclusive por idade | Voluntária, para os signatários |
| Lei 10.048/2000, Estatuto da Pessoa Idosa, Lei Brasileira de Inclusão | Atendimento prioritário. Nenhuma obriga agendamento, procurador ou visita | Sim. Citadas sem conferência nesta pesquisa |
| STF, ADI 7010 (decisão publicada em 01/2025) | Derrubou a lei do Rio de Janeiro que obrigava bancos a fazer prova de vida em casa, por ser competência federal | |

**Contexto:** as agências fizeram só 5% das transações bancárias em 2024, 3,6 bilhões de operações, com queda de 14% no ano (Pesquisa Febraban de Tecnologia Bancária 2025). O canal presencial encolhe enquanto o público mais vulnerável depende dele.

## 2. Mundo

| País | Prática | Obrigatória? | Resultado |
|---|---|---|---|
| Índia | Atendimento em casa para clientes com 70 anos ou mais e pessoas com deficiência (banco central, 2017) | Sim | Em 2020 o banco central teve de reforçar a regra porque quase não era cumprida; na prática, bancos atendem só num raio de 5 a 10 km |
| Índia | Prova de vida digital, em casa com o carteiro ou por reconhecimento facial | Programa público | 19 milhões de provas de vida em 2025-26, 60% por reconhecimento facial |
| Reino Unido | Acesso de terceiros e procuração: princípios assinados pelos grandes bancos (meta de 2018); guia de clientes vulneráveis da FCA | Princípios voluntários; guia da FCA obrigatória | A FCA concluiu em 2025 que a maioria das empresas não monitora o resultado dos vulneráveis |
| Reino Unido | Cartão do cuidador: segundo cartão com senha própria e limite (Lloyds, até £ 100 por semana; Starling, até £ 200) | Voluntária | Sem dados de uso |
| Reino Unido | Agências compartilhadas operadas pelos Correios | Lei de acesso a dinheiro e setor | 178 em agosto de 2025; meta de 350 |
| Espanha | Protocolo dos bancos (2022): caixa das 9h às 14h, atendimento preferencial e telefone dedicado a maiores de 65 | Voluntária, acompanhada pelo Banco de España | 81% das agências com horário ampliado; 6,3 milhões de idosos beneficiados; 2,4 milhões de ligações atendidas de forma preferencial |
| Canadá | Código de conduta para idosos, com um executivo responsável em cada banco | Voluntária, supervisionada | 6 em 10 idosos aceitariam que o banco acionasse alguém de confiança |
| Austrália | Código bancário de 2025: facilitar a nomeação de um representante; banco nos Correios (Bank@Post) | Voluntário, vinculante para quem adere | Mais de 80 instituições em cerca de 3.500 agências dos Correios |
| Japão | Cartão de procurador para cliente com demência, inclusive um que só passa a valer se o titular perder a capacidade | Diretriz da associação de bancos (2021) | Sem dados |
| Coreia | Regras para fechar agências e "modo idoso" em apps | Diretriz do regulador (2023) | 53,8% dos clientes com 70 anos ou mais usam agência |
| EUA | Contato de confiança (corretoras) e imunidade para quem comunica exploração de idoso | Obrigatória para corretoras | Sem dados |

**O caso espanhol, na fonte:**

![Print do relatório de acompanhamento dos bancos espanhóis: 81% das agências com caixa das 9h às 14h e 6,3 milhões de clientes com mais de 65 anos beneficiados](../img/prints/espanha-horario-idosos.png)

*Print do relatório de acompanhamento das medidas para idosos, CECA, fevereiro de 2023, página 4 (PDF público).*

**Quem depende do atendimento presencial:**

```mermaid
xychart-beta
    title "Coreia: clientes que usam agência física (%)"
    x-axis ["70 anos ou mais", "Média dos clientes"]
    y-axis "%" 0 --> 60
    bar [53.8, 25.3]
```

No Reino Unido, só 14% das pessoas com 85 anos ou mais usam banco online, e 58% dependem do atendimento presencial (Age UK, 2023). No Brasil, 53,9% dos idosos já ficaram sem atendimento porque era só por app (Procon-SP, 2026; ver a revisão do RICE na etapa 2).

## 3. O que muda na solução

```mermaid
flowchart LR
    P1["Procurador é<br/>prática comum"] --> J1["Jornada da Márcia:<br/>separar procurador de<br/>representante legal"]
    P2["Portaria INSS 1.347/2026:<br/>biometria do procurador<br/>não identifica o titular"] --> J1
    P3["Agendamento: comum lá fora,<br/>raro aqui"] --> J2["Plano B do benefício<br/>vira diferencial,<br/>não cópia do mercado"]
    P4["Índia: biometria remota<br/>em escala"] --> J3["Próxima fase:<br/>desbloqueio sem ir à loja"]
    P5["Reino Unido:<br/>cartão do cuidador"] --> J3
    P6["Nenhuma fonte mede<br/>efeito na ativação"] --> J4["RICE sem mudança:<br/>confiança de 50%<br/>na preparação da ida à loja"]
```

| Achado | Consequência para o estudo |
|---|---|
| A biometria do procurador não identifica o titular para o INSS; a do representante legal sim (Portaria 1.347/2026) | A jornada da Márcia precisa separar dois casos: procurador (age em nome do titular, com cadastro no INSS) e representante legal (curador ou tutor, pode substituir a biometria). A regra do cartão no banco ainda precisa ser confirmada |
| O agendamento é raro no Brasil e comum na Espanha | O plano B do benefício é um diferencial no mercado brasileiro, com um modelo externo para se apoiar |
| A Índia faz prova de vida por reconhecimento facial em escala com aposentados | Registrado como **próxima fase**: desbloqueio do cartão do benefício sem ir à loja. Hoje fica fora do escopo, que não muda a biometria presencial |
| O Reino Unido tem cartão próprio para o cuidador, com limite | Registrado como próxima fase da frente de familiar e procurador |
| A visita em casa é rara e cara: o INSS concluiu cerca de um terço dos pedidos em 2021 | Fica fora da jornada enxuta |
| Nenhuma fonte mede o efeito sobre a ativação | As notas do RICE não mudam. A preparação da ida à loja segue com confiança de 50% |

## Fontes

- [Mercantil: agendar primeiro atendimento INSS](https://bancomercantil.com.br/servicos-inss/agendar-primeiro-atendimento)
- [Caixa: prova de vida INSS](https://www.caixa.gov.br/beneficios-trabalhador/inss/prova-de-vida-inss/Paginas/default.aspx)
- [Bradesco: beneficiários do INSS](https://banco.bradesco/html/classic/produtos-servicos/tipos-de-conta/beneficiarios-do-inss.shtm)
- [INSS: procurador, como cadastrar ou renovar](https://www.gov.br/inss/pt-br/noticias/procurador-no-inss-como-cadastrar-ou-renovar-o-documento)
- [Forbes, 06/2026: Portaria INSS 1.347/2026](https://forbes.com.br/forbes-money/2026/06/biometria-inss-beneficios-cadastro-obrigatorio/)
- [Brasil61, 08/07/2021: prova de vida em casa](https://brasil61.com/n/inss-idosos-acima-de-80-anos-e-pessoas-com-dificuldade-de-locomocao-podem-agendar-prova-de-vida-em-casa-bras215708)
- [Agência Brasília, 07/08/2024: visitas do Iprev-DF](https://agenciabrasilia.df.gov.br/w/visitas-domiciliares-para-prova-de-vida-ajudam-aposentados-com-problemas-de-saude)
- [Seu Crédito Digital: STF e a prova de vida domiciliar](https://seucreditodigital.com.br/stf-prova-de-vida-domiciliar-inss/)
- [Resolução CMN 4.949/2021](https://www.legisweb.com.br/legislacao/?id=421170)
- [Febraban: Guia de Boas Práticas com Vulneráveis 2023](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/BoasPraticas_2023.pdf)
- [SBT News: Pesquisa Febraban de Tecnologia Bancária 2025](https://sbtnews.sbt.com.br/noticia/economia/celular-domina-82-das-transacoes-e-pix-dispara-41-diz-febraban)
- [RBI, 2017: doorstep banking](https://website.rbi.org.in/web/rbi/-/notifications/doorstep-banking-services-for-senior-citizens-and-differently-abled-persons-11852) e [RBI, 2020: reforço](https://website.rbi.org.in/documents/87730/39710850/203CDBc69575209af64c93ab73b3e65a86adf1.pdf)
- [Governo da Índia: Jeevan Pramaan 2025-26](https://www.deccanchronicle.com/nation/government-reports-19-crore-digital-life-certificates-generated-by-pensioners-in-202526-1947805)
- [FCA: tratamento de clientes vulneráveis, 2025](https://www.fca.org.uk/publications/multi-firm-reviews/firms-treatment-vulnerable-customers)
- [UK Finance: acesso de terceiros](https://www.ukfinance.org.uk/blogs/little-help-friends-and-family)
- [Lloyds: tipos de acesso de terceiros](https://www.lloydsbank.com/help-guidance/support-and-wellbeing/someone-to-manage-your-affairs/types-of-access.html)
- [Age UK, 2023: idosos e banco online](https://www.ageuk.org.uk/latest-press/articles/2023/as-bank-branches-continue-to-close-a-new-age-uk-report-reveals-that-4-in-10-over-65s-with-a-bank-account-do-not-manage-their-money-online/)
- [CECA, 02/2023: acompanhamento das medidas para idosos](https://www.ceca.es/wp-content/uploads/2023/03/Informe_seguimiento_medidas_mayores_febrero_2023_resumen.pdf)
- [FCAC, 2019: código de conduta para idosos](https://www.canada.ca/en/financial-consumer-agency/news/2019/07/fcac-to-monitor-banks-compliance-with-new-voluntary-code-of-conduct-to-protect-seniors.html)
- [ASIC, 2024: código bancário](https://asic.gov.au/about-asic/news-centre/find-a-media-release/2024-releases/24-136mr-asic-approves-enhanced-banking-code-of-practice/)
- [Jiji, 2021: Japão e procurador para demência](https://sp.m.jiji.com/english/show/10493)
- [FSC, 2023: Coreia e fechamento de agências](https://fsc.go.kr/eng/pr010101/79816)

## Limites

- Parte das fontes é material de empresa ou de associação de bancos, que mede adesão, não resultado.
- Bancos brasileiros sem informação pública não foram contatados.
- O número de benefícios pagos a procurador ou representante legal não é público; exigiria pedido pela Lei de Acesso à Informação.
- As leis de prioridade foram citadas sem conferência do texto nesta pesquisa.
