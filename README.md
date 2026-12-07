# ativacao-cartao

Estudo de caso de produto sobre a ativação do cartão em um banco de porte médio que combina atendimento digital e presencial. O banco de referência é o Agibank, descrito só com informação pública.

Estudo independente, sem vínculo com o Agibank e sem acesso a dados internos. Os números que não têm fonte pública são sintéticos e estão marcados como ilustrativos.

## Problema

Clientes que recebem um cartão, principalmente pensionistas do INSS com o cartão do benefício, não chegam ao primeiro uso porque não sabem qual canal desbloqueia o cartão deles, e os caminhos até o desbloqueio (app, telefone, loja) falham ou se contradizem.

O problema mais amplo, que serve de contexto, são as tarefas comuns de cartão (fatura, segunda via, limite, contestação) que o app não resolve e que acabam no atendimento humano.

## Roteiro

```mermaid
flowchart LR
    E0["0. Enquadramento"]:::feito --> P["Pesquisas 1 a 4"]:::feito --> PE["Personas"]:::feito --> E1["1. Métricas e<br/>linha de base"]:::feito --> E2["2. Solução e<br/>priorização"]:::feito
    E2 --> A["3. Regra única, jornada,<br/>textos, especificação"]:::feito
    A --> M["Marca e<br/>design system"]:::feito
    M --> D1["4. Protótipo<br/>do app"]:::feito
    M --> D2["5. Peças físicas<br/>e mensagens"]:::feito
    D1 --> D3["6. Proposta de<br/>uma página"]:::feito
    D2 --> D3
    D3 --> X["7. Plano de<br/>experimento"]:::feito
    classDef feito fill:#d9f2e3,stroke:#2e7d4f,color:#1b4332
```

| Etapa | Situação |
|---|---|
| 0. Enquadramento do problema | Feita |
| Pesquisas 1 a 4: fontes públicas, relatos de usuários, dados de cartões, práticas do setor | Feitas |
| Personas | Feitas |
| 1. Métricas e linha de base simulada | Feita |
| 2. Solução e priorização (RICE revisado com referências externas) | Feita |
| 3. Regra única, jornada futura, textos ao cliente e especificação dos avisos, da carta e do vídeo | Feita. Não foram especificados: regra e telefones, app e bastidores |
| Marca do Ágil (banco fictício) e design system | Feitos |
| 4. Protótipo navegável do app, dois cartões (entregável) | Feito: wireframes, alta definição, análise automática e usabilidade por hipóteses. Sem teste com pessoas, por decisão |
| 5. Peças físicas e mensagens: carta, envelope, SMS, WhatsApp e push (entregável) | Feito. O vídeo existe como roteiro em quadros |
| 6. Proposta de uma página, em PDF (entregável) | Feita |
| 7. Plano de experimento | Feito: três cenários de meta, tamanho de amostra, proteções e regra de decisão |
| Publicação no GitHub Pages | Feita: seis páginas e o PDF, cada um com seu endereço, sem página de entrada |

## O estudo em números

| Evidência | Valor | Onde |
|---|---|---|
| Avaliações analisadas | 40.000 da Google Play e 524 da App Store | Pesquisa 3 |
| Reclamações lidas no Reclame Aqui | 38, com a resposta do banco | Pesquisa 3 |
| Negativas sobre cartão que tratam do caminho até o primeiro uso | 29% (165 de 570) | Pesquisa 3 |
| Instruções oficiais diferentes para o mesmo desbloqueio | 4 | Pesquisa 3 |
| Cartões de crédito emitidos no país que estão ativos | 41% (Banco Central, 3T26) | Etapa 1 |
| Primeiro uso em 30 dias na linha de base simulada | 63,2% (faixa de 57% a 69%) | Etapa 1 |

![Funil da Google Play até o desbloqueio](docs/img/funil-google-play.svg)

![Quatro instruções oficiais para o mesmo desbloqueio](docs/img/instrucoes-desbloqueio.svg)

## Páginas publicadas

Cada página tem o seu próprio endereço, sem página de entrada. O GitHub Pages serve a pasta `docs/`.

| Página | Endereço |
|---|---|
| Protótipo do app | https://marcosvpantoja.github.io/ativacao-cartao/5-prototipo/index.html |
| Wireframes | https://marcosvpantoja.github.io/ativacao-cartao/5-prototipo/wireframes.html |
| Livro de marca | https://marcosvpantoja.github.io/ativacao-cartao/3-marca/index.html |
| Abertura animada | https://marcosvpantoja.github.io/ativacao-cartao/3-marca/abertura.html |
| Design system | https://marcosvpantoja.github.io/ativacao-cartao/4-design-system/index.html |
| Peças físicas e mensagens | https://marcosvpantoja.github.io/ativacao-cartao/6-pecas/index.html |
| Proposta de uma página (PDF) | https://marcosvpantoja.github.io/ativacao-cartao/7-proposta/proposta-de-uma-pagina.pdf |

O endereço raiz não tem página: é proposital.

## Estrutura do repositório

```
docs/
  1-descoberta/         enquadramento, evidências, relatos, dados, práticas do setor, personas e métricas
  2-solucao/            priorização, regra única, jornada futura, textos e especificação
  3-marca/              livro de marca do Ágil (26 lâminas), abertura, fontes e fotos
  4-design-system/      tokens e componentes (agil.css) e a página do design system
  5-prototipo/          protótipo navegável, wireframes e análise de usabilidade
  6-pecas/              carta, envelope, mensagens e roteiro do vídeo
  7-proposta/           proposta de uma página, em PDF
  img/                  gráficos, prints e imagens dos documentos
  linha-do-tempo.md     o raciocínio, passo a passo
  evolucao.md           as decisões, com antes e depois
scripts/                geradores das páginas e dos gráficos, e o conferidor de links
data/sintetico/         linha de base simulada
```

Para ver as páginas sem a internet: `python3 scripts/servir.py` e abrir, por exemplo, `http://localhost:8765/5-prototipo/index.html`. O servidor também redireciona os endereços antigos, de antes da renumeração das pastas.

## Como ler

Para seguir o raciocínio do início, comece pela [`docs/linha-do-tempo.md`](docs/linha-do-tempo.md).

1. [`docs/1-descoberta/00-enquadramento.md`](docs/1-descoberta/00-enquadramento.md): contexto, problema e recorte.
2. [`docs/1-descoberta/01-evidencias-publicas.md`](docs/1-descoberta/01-evidencias-publicas.md): o que as fontes públicas mostram sobre o desbloqueio, a base de clientes e o app.
3. [`docs/1-descoberta/02-relatos-de-usuarios.md`](docs/1-descoberta/02-relatos-de-usuarios.md): 500 avaliações do app, reclamações e vídeos sobre desbloqueio.
4. [`docs/1-descoberta/03-dados-de-cartoes.md`](docs/1-descoberta/03-dados-de-cartoes.md): números e gráficos das avaliações sobre cartão nas lojas de apps.
5. [`docs/1-descoberta/04-praticas-do-setor.md`](docs/1-descoberta/04-praticas-do-setor.md): como bancos do Brasil e do mundo atendem quem não pode ir à loja.
6. [`docs/1-descoberta/05-persona.md`](docs/1-descoberta/05-persona.md): quem passa pelo problema, com a fonte de cada característica.
7. [`docs/1-descoberta/06-metricas.md`](docs/1-descoberta/06-metricas.md): métrica principal, árvore de métricas e linha de base simulada.
8. [`docs/2-solucao/00-priorizacao.md`](docs/2-solucao/00-priorizacao.md): nove soluções candidatas e a priorização RICE por tipo de cartão.
9. [`docs/2-solucao/01-regra-unica.md`](docs/2-solucao/01-regra-unica.md): a regra única de desbloqueio por tipo de cartão, base de todas as peças.
10. [`docs/2-solucao/02-jornada-futura.md`](docs/2-solucao/02-jornada-futura.md): a jornada com a solução aplicada, por persona, com mapas de serviço.
11. [`docs/2-solucao/03-textos-ao-cliente.md`](docs/2-solucao/03-textos-ao-cliente.md): SMS, WhatsApp, push, carta do envelope, vídeo e áudio das telas, no Banco Ágil (fictício).
12. [`docs/2-solucao/04-especificacao-avisos-carta-video.md`](docs/2-solucao/04-especificacao-avisos-carta-video.md): histórias e critérios de aceite dos avisos, da carta e do vídeo.
13. [`docs/3-marca/livro-de-marca.md`](docs/3-marca/livro-de-marca.md): livro de marca do Ágil, o banco fictício do estudo, em 26 lâminas (`docs/3-marca/index.html`), com abertura animada, fotos creditadas e o protótipo do app em `docs/5-prototipo/index.html`.
14. [`docs/5-prototipo/01-wireframes.md`](docs/5-prototipo/01-wireframes.md): wireframes do app, 18 telas em 7 fluxos (`docs/5-prototipo/wireframes.html`).
15. [`docs/4-design-system/design-system.md`](docs/4-design-system/design-system.md): design system do Ágil, com tokens e 13 componentes (`docs/4-design-system/index.html`).
16. [`docs/5-prototipo/02-alta-definicao.md`](docs/5-prototipo/02-alta-definicao.md): protótipo navegável do app em alta definição (`docs/5-prototipo/index.html`).
17. [`docs/5-prototipo/03-usabilidade.md`](docs/5-prototipo/03-usabilidade.md): simplificação para a terceira idade, análise automática das telas, mapas de alcance e roteiro dos testes com pessoas.
18. [`docs/6-pecas/pecas-e-mensagens.md`](docs/6-pecas/pecas-e-mensagens.md): carta, envelope, mensagens e roteiro do vídeo (`docs/6-pecas/index.html`).
19. [`docs/7-proposta/proposta-de-uma-pagina.pdf`](docs/7-proposta/proposta-de-uma-pagina.pdf): a proposta para quem decide, em um PDF de uma página.
20. [`docs/7-proposta/plano-de-experimento.md`](docs/7-proposta/plano-de-experimento.md): como o piloto seria feito, com três cenários de meta, tamanho de amostra e regra de decisão.
21. [`docs/5-prototipo/04-usabilidade-por-hipoteses.md`](docs/5-prototipo/04-usabilidade-por-hipoteses.md): onde a pessoa pode travar, por tela, com dados reais, e o que o protótipo não cobre.
22. [`docs/evolucao.md`](docs/evolucao.md): todas as decisões, com antes, depois, motivo e fonte.

## Limites do estudo

- **Sem dados internos.** O volume de contatos, a taxa real de ativação e o custo por atendimento são desconhecidos.
- **Linha de base simulada.** Os números de métricas vêm de `scripts/simular_baseline.py`, com parâmetros marcados como evidência ou suposição.
- **Fontes de imprensa.** Os números públicos vêm de imprensa e agregadores, não de relatórios oficiais.
- **Nenhum teste com pessoas.** O protótipo e as peças não foram testados com clientes, e não serão neste estudo. A usabilidade é tratada por medição de tela, modelo de alcance e hipóteses com dados reais, em `docs/5-prototipo/04-usabilidade-por-hipoteses.md`. Não se afirma que o app é fácil para a terceira idade, só que foi desenhado para isso e que os riscos conhecidos estão listados.
- **Metas são hipóteses.** Os três cenários do plano de experimento vêm de referências públicas de fornecedores e de uma rede de cartões, que não mediram este pacote.
- **Não foi especificado:** regra e telefones, bastidores (atendente, agenda das lojas) e procurador. Os dados reais indicam que o telefone é a maior barreira de hoje (38% das avaliações de desbloqueio), então este é o ponto mais frágil do desenho.
