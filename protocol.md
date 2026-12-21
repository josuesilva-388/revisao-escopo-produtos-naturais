# Review protocol — Natural products as raw material for electro-optic and absorber materials (scoping review)

Protocol of the scoping review reported in the associated manuscript.
This document is archived together with the review data and code under
DOI 10.5281/zenodo.25203836 (concept DOI; resolves to the latest version).
The protocol was not registered in a prospective registry; it is publicly
archived here post hoc as part of the review's reproducibility package.

Searches executed: December 2026.

## 1. Objective

To map (i) what natural products have already delivered as raw material
for electro-optic and absorber/optical-limiter materials, (ii) what
molecular modeling has already produced about them, and (iii) the best
path for future studies, focusing on the telecommunication windows
(1310 and 1550 nm).

## 2. Design and reporting

Scoping review design, chosen to map dispersed evidence and identify
gaps, reported according to the PRISMA extension for Scoping Reviews
(PRISMA-ScR, Tricco et al. 2018).

## 3. Eligibility criteria

- Publication type: journal articles only (`type:journal-article` filter).
- Time window: published from 1990 onward (`from-pub-date:1990-01-01`).
- Inclusion: studies on natural products or natural scaffolds — including
  synthetic derivatives of natural scaffolds (e.g., synthetic chalcone or
  naphthoquinone) — reporting nonlinear-optical, electro-optic,
  absorber/limiter response, extraction of the raw material, or the
  methods (computational or experimental) to measure it.
- Exclusion: synthetic materials without a natural scaffold; pharmacology;
  photovoltaics; devices (fibers, logic devices); fluorescent probes and
  chemosensors; secondary/indexing records (ChemInform); conference
  proceedings duplicating a journal article; retracted articles.

## 4. Information sources

- CrossRef REST API (`https://api.crossref.org/works`), queried
  programmatically in Python.
- OpenAlex API, repeating the same query set (additional source arm).
- Complementary targeted searches for references outside the corpus.

## 5. Search strategy

Nineteen bibliographic queries distributed over five thematic blocks
(full list in `src/agents/search.py`, `QUERIES` list; the same list was
reused verbatim on OpenAlex in `src/agents/openalex_search.py`):

| Block | Queries | Per-query limit |
|---|---|---|
| Electro-optic fundamentals | 3 | 6–12 |
| Natural products with NLO response | 9 | 5–10 |
| Computational methods | 3 | 8–10 |
| Absorbers and limiters | 3 | 6–8 |
| Measurement benchmarks | 1 | 10 |

Each query used `query.bibliographic=<expression>` with field selection
`DOI,title,container-title,published,author,is-referenced-by-count`.

Identified records: 169 (CrossRef) + 147 (OpenAlex); 33 removed as
duplicates/overlap by DOI, yielding **283 unique records** (152 CrossRef
+ 131 OpenAlex).

## 6. Screening and selection

- Screening unit: title and, when available, abstract; citation count used
  only as an auxiliary impact marker.
- Decisions are encoded deterministically: each excluded DOI is recorded
  in the `EXCLUDE` dictionary of `src/agents/screening.py` with its
  exclusion reason; on-topic records assigned to the wrong block are
  remapped by the `MOVE` dictionary. Per-record decisions:
  `data/processed/corpus_164_decisions.csv`.
- Reproducibility check: the screening was repeated 3 times
  (`src/agents/screening_3x.py`) with 100% agreement across runs.
- Human validation: a seed-42 random sample (`src/metrics/validation_sample.py`)
  was set aside for evaluator review, with Cohen's kappa and 95% CI
  computed by `src/metrics/kappa_ci95.py`.
- OpenAlex arm: of the 131 new records, 12 were confirmed relevant by
  abstract reading and carried into the verified corpus.

Result: 164 records excluded (155 out of scope, 7 secondary records,
1 proceedings duplicate, 1 retracted article) → **119 eligible articles**
(natural products: 40; electro-optic fundamentals: 28; absorbers and
limiters: 22; computational methods: 20; measurement techniques: 9).
Targeted complementary searches contributed 31 additional verified
references outside the corpus (`data/results/references_outside_corpus.csv`).

## 7. Verification

Every corpus DOI was resolved against `https://api.crossref.org/works/<doi>`
and its title, journal and year checked against the recorded metadata;
retracted records were flagged (`src/agents/verification.py`,
report: `data/results/corpus_audit.txt` — 152/152 DOIs resolved,
0 resolution failures, 0 divergences).

## 8. Data charting and synthesis

- Experimental evidence charted by natural-product class (molecule,
  natural source, measurement technique, wavelength, response);
  modeling evidence charted by level of theory; extraction yield of the
  raw material annotated when reported.
- Narrative synthesis, since heterogeneous techniques, wavelengths and
  units preclude statistical pooling.
- Quantitative summary: distributions by year, thematic block, product
  class and technique/level of theory, computed by Python scripts and
  presented in tables; evidence gaps quantified with the Evidence
  Coverage Index (ICE, `src/metrics/ice.py`).

## 9. AI assistance

The pipeline was executed by the assistant model Claude (Anthropic),
operated via command-line interface (CLI): searches, deduplication,
screening, metadata verification and evidence organization. Screening
decisions do not depend on free-form prompting — they are encoded as
explicit rules (Section 6). Final selection, interpretation and writing
were validated by the authors, who take full responsibility for the
content. Parameters and prompts: `prompts/prompts_and_parameters.md`.

## 10. Limitations

Coverage restricted to CrossRef, OpenAlex and targeted searches;
title/abstract screening; no line-by-line quantitative extraction of
response values.
