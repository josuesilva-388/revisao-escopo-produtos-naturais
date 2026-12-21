# Natural products as raw material for electro-optic and absorber materials — scoping review

Data and code repository of the scoping review that maps the contribution of
natural products (carotenoids, anthocyanins, curcuminoids, quinones,
chalcones, porphyrins and marine natural products) as raw material for
electro-optic and absorber/optical-limiter materials, focusing on the
telecommunication windows (1310 and 1550 nm).

## Pipeline summary

AI-assisted search on the CrossRef API across five thematic blocks
(19 queries), DOI-based deduplication, screening by explicit rules with
recorded exclusion reason, record-by-record metadata verification, and
gap-matrix quantification through the Evidence Coverage Index (ICE).
An additional OpenAlex search incorporated 12 relevant records confirmed by
abstract reading. Final corpus: 164 unique verified records,
119 eligible.

## Structure

    protocol.md      review protocol (objective, criteria, search, screening)
    src/agents/      search.py, screening.py, verification.py (the three agents),
                     screening_3x.py (P5), openalex_search.py (P6),
                     targeted_search*.py, pre_dedup.py, corpus_diff.py
    src/metrics/     ice.py (ICE per class and per step),
                     validation_sample.py (seed-42 sample),
                     kappa_ci95.py (kappa, sensitivity, specificity, 95% CI)
    src/figures/     figure1_prisma.py, figure2_distributions.py
    data/raw/        raw API responses
    data/processed/  corpus_164_decisions.csv, evaluator_sample.csv,
                     ai_answer_key.csv
    data/results/    openalex_new_131.csv, references_outside_corpus.csv,
                     corpus_audit.txt
    prompts/         prompts_and_parameters.md

## How to reproduce

Run from the repository root (scripts use repo-relative paths):

    python src/agents/search.py              # CrossRef search (builds corpus)
    python src/agents/screening.py           # decision + reason per record
    python src/agents/verification.py        # resolves the corpus DOIs
    python src/agents/screening_3x.py        # agreement of the 3 runs
    python src/agents/openalex_search.py     # additional search (P6)
    python src/metrics/validation_sample.py  # sample for evaluators
    python src/metrics/kappa_ci95.py         # after filling the spreadsheet

## Authors

Josué Caleb Mendes da Silva de Assumpção (UFPA) · Delvek da Silva
Venceslau de Sousa (UFPA) · Maylson de Sousa Serrão (UFPA) · Carlos
Lucas Vieira Barbosa (UFPA) · Allan Douglas Bento da Costa (UFRA) ·
Davi do Socorro Barros Brasil (UFPA)

## How to cite

See `CITATION.cff` — GitHub displays "Cite this repository" with the six
authors; archived version under DOI 10.5281/zenodo.25203836.

## License / contact

Python 3.11 scripts (stdlib + pandas/numpy/matplotlib). No credentials or
API keys versioned. Questions: article authors.
