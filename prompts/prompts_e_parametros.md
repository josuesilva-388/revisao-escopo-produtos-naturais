# Prompts e parâmetros da triagem assistida por IA

Pipeline executado com o assistente Claude Opus (Anthropic). A triagem não depende
de prompt livre do modelo: os critérios estão codificados de forma explícita e
determinística em `src/agents/triagem.py` (dicionários EXCLUIR e MOVER, decisão
por DOI e motivo registrado por registro).

## Busca (Agente 1) — `src/agents/busca.py`
- Endpoint: `https://api.crossref.org/works`
- Parâmetros: `query.bibliographic=<expressão>`, `rows=<n>`,
  `filter=type:journal-article,from-pub-date:1990-01-01`,
  `select=DOI,title,container-title,published,author,is-referenced-by-count`
- As 19 expressões, os limites por consulta e o bloco temático estão na lista
  CONSULTAS do próprio script e na Tabela 1 do artigo.

## Triagem (Agente 2) — `src/agents/triagem.py`
- Decisão por registro: DOI presente no dicionário EXCLUIR → `elegivel = não`
  + `motivo_exclusao`; caso contrário → `elegivel = sim`.
- Registros on-topic alocados no bloco errado são remapeados pelo dicionário MOVER.
- Critérios documentados no cabeçalho do script: mantém produtos naturais e
  moléculas derivadas de matéria-prima natural; exclui materiais sintéticos,
  farmacologia, fotovoltaica, dispositivos e duplicatas.
- Repetição 3x: `src/agents/triagem_3x.py` — concordância 152/152 (100%).

## Verificação (Agente 3) — `src/agents/verificacao.py`
- Resolve cada DOI em `https://api.crossref.org/works/<doi>` e confere título,
  revista e ano contra os metadados do corpus; registros retirados são
  sinalizados pelo marcador WITHDRAWN no título.
- Relatório: `data/results/auditoria_corpus.txt` (152/152 resolvidos,
  0 divergências, 1 retirado).

## Parâmetros de reprodutibilidade
- Semente: 42 (amostragem da validação humana e bootstrap do kappa).
- Versões: Python 3.11.9; bibliotecas urllib.request, json, csv, re (stdlib),
  pandas, numpy, matplotlib.
