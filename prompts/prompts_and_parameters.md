# Prompts and parameters of the AI-assisted screening

Pipeline executed with the assistant model Claude (Anthropic), operated
via command-line interface (CLI).
The screening does not depend on free-form model prompting: the criteria are
encoded explicitly and deterministically in `src/agents/screening.py`
(EXCLUDE and MOVE dictionaries, per-DOI decision and reason recorded per
record).

## Search (Agent 1) — `src/agents/search.py`
- Endpoint: `https://api.crossref.org/works`
- Parameters: `query.bibliographic=<expression>`, `rows=<n>`,
  `filter=type:journal-article,from-pub-date:1990-01-01`,
  `select=DOI,title,container-title,published,author,is-referenced-by-count`
- The 19 expressions, per-query limits and thematic block are in the
  QUERIES list inside the script and in Table 1 of the article.

## Screening (Agent 2) — `src/agents/screening.py`
- Decision per record: DOI present in the EXCLUDE dictionary → `eligible = no`
  + `exclusion_reason`; otherwise → `eligible = yes`.
- On-topic records assigned to the wrong block are remapped by the MOVE dictionary.
- Criteria documented in the script header: keeps natural products and
  molecules derived from natural raw materials; excludes synthetic materials,
  pharmacology, photovoltaics, devices and duplicates.
- 3x repetition: `src/agents/screening_3x.py` — 100% agreement across runs.

## Verification (Agent 3) — `src/agents/verification.py`
- Resolves each DOI at `https://api.crossref.org/works/<doi>` and checks title,
  journal and year against the corpus metadata; retracted records are
  flagged by the WITHDRAWN marker in the title.
- Report: `data/results/corpus_audit.txt`.

## Reproducibility parameters
- Seed: 42 (human-validation sampling and kappa bootstrap).
- Versions: Python 3.11.9; libraries urllib.request, json, csv, re (stdlib),
  pandas, numpy, matplotlib.
