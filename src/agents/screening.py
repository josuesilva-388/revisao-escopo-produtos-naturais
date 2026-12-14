# -*- coding: utf-8 -*-
"""Corpus re-screening (12/12/2026).
   Marks each record of the corpus CSV as eligible=yes/no
   + exclusion_reason, and fixes the block of on-topic records
   assigned to the wrong block.
   Criteria: title (and journal) — keeps natural products and natural
   scaffolds (including derivatives of natural scaffolds such as
   synthetic chalcone/naphthoquinone); excludes synthetic materials,
   pharmacology, photovoltaics, devices, duplicates.
"""
import csv, collections

SRC = r"data/processed/corpus_164_decisions.csv"

# ---- exclusions: doi -> reason ----
EXCLUDE = {
    # natural NLO block — no natural product signal
    "10.1016/j.matchemphys.2017.01.087": "out of scope — synthetic material",
    "10.1007/s12596-022-00834-y":       "out of scope — synthetic dye",
    "10.1016/j.ijleo.2015.01.001":      "out of scope — synthetic dye",
    "10.1016/j.optmat.2018.03.030":     "out of scope — synthetic nanomaterial",
    "10.1016/j.optmat.2020.110714":     "out of scope — synthetic material",
    "10.1016/j.ijleo.2015.08.144":      "out of scope — synthetic dye",
    "10.1142/s0218863599000217":        "out of scope — liquid crystal",
    "10.1063/1.4818807":                "out of scope — NLO response in solids",
    "10.1016/j.tsf.2019.06.015":        "out of scope — synthetic nanomaterial",
    "10.1016/j.optmat.2022.112280":     "out of scope — synthetic material",
    "10.1016/j.cplett.2023.140769":     "out of scope — synthetic nanomaterial",
    "10.1007/s12034-024-03143-1":       "out of scope — synthetic dye",
    "10.1142/s0218863598000089":        "out of scope — device/fiber",
    "10.1142/s021886351650003x":        "out of scope — logic device",
    "10.1002/cptc.202300088":           "out of scope — synthetic dye",
    "10.1016/j.optmat.2018.03.046":     "out of scope — inorganic material",
    "10.1142/s0218863504001803":        "out of scope — optical device",
    "10.1142/s0218199194000250":        "out of scope — polymer interface",
    "10.1515/nleng-2022-0234":          "out of scope — off topic",
    "10.1016/j.optmat.2025.117824":     "out of scope — inorganic material",
    "10.3390/math13081354":             "out of scope — model without target molecule",
    "10.1007/s11082-023-04899-2":       "out of scope — inorganic material",
    "10.1142/s0218863513500033":        "out of scope — optical device",
    "10.1142/s021886350600327x":        "out of scope — synthetic dye in liquid crystal",
    "10.63680/ijsate1025015.016":       "out of scope — simple synthetic molecule",
    "10.17756/nwj.2023-s5-044":         "out of scope — liquid crystal",
    "10.1007/s11082-026-09196-2":       "out of scope — inorganic material",
    "10.3788/lpb.2026.s1004":           "out of scope — dielectric material",
    # natural NLO block — natural signal but off-topic
    "10.1002/cbdv.200590009":           "out of scope — pharmacology",
    "10.1055/s-2006-959504":            "out of scope — pharmacology",
    "10.1080/13543776.2017.1339792":    "out of scope — pharmacology/patents",
    "10.2174/1874848100902010042":      "out of scope — pharmacology",
    "10.1016/j.optmat.2016.07.041":     "out of scope — photovoltaic sensitizer",
    # ChemInform secondary records (indexed abstracts — duplicate the primary)
    "10.1002/chin.199943174":           "secondary record (ChemInform) — duplicate",
    "10.1002/chin.199537211":           "secondary record (ChemInform) — duplicate",
    "10.1002/chin.200126218":           "secondary record (ChemInform)",
    "10.1002/chin.199328041":           "secondary record (ChemInform) — duplicate",
    "10.1002/chin.199428276":           "secondary record (ChemInform) — duplicate",
    "10.1002/chin.201232214":           "secondary record (ChemInform)",
    # EO fundamentals block
    "10.1016/j.chemphys.2011.09.008":   "retracted article (WITHDRAWN)",
    "10.1002/chin.199346029":           "secondary record (ChemInform)",
    "10.1557/proc-708-bb4.1":           "proceedings — same work as the journal article (Dalton, 2003)",
    # applications block — fluorescent probes (not absorbers/limiters)
    "10.1021/acs.joc.7b00939":          "out of scope — fluorescent probe",
    "10.1016/j.microc.2023.108912":     "out of scope — fluorescent probe",
    "10.3390/s23010471":                "out of scope — chemosensor",
}

# ---- on-topic records assigned to the wrong block: doi -> correct block ----
MOVE = {
    "10.1016/0379-6779(94)02997-d": "methods",       # DFT of hyperpolarizabilities (method)
    "10.3788/col201311.041902":     "applications",  # organic optical limiter
    "10.1142/s0218863523500352":    "applications",  # phthalocyanine (limiter)
    "10.3724/sp.j.1105.2009.01175": "applications",  # phthalocyanine (limiter)
}

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
for r in rows:
    doi = r["doi"].strip().lower()
    if doi in EXCLUDE:
        r["eligible"] = "no"
        r["exclusion_reason"] = EXCLUDE[doi]
    else:
        r["eligible"] = "yes"
        r["exclusion_reason"] = ""
    if doi in MOVE:
        r["block"] = MOVE[doi]

fields = list(rows[0].keys())
with open(SRC, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader(); w.writerows(rows)

el = [r for r in rows if r["eligible"] == "yes"]
ex = [r for r in rows if r["eligible"] == "no"]
print(f"eligible: {len(el)} | excluded: {len(ex)} | total: {len(rows)}\n")
print("eligible by block:")
for k, v in collections.Counter(r["block"] for r in el).most_common():
    print(f"  {k}: {v}")
print("\nexcluded by reason:")
for k, v in collections.Counter(r["exclusion_reason"].split(" — ")[0] for r in ex).most_common():
    print(f"  {k}: {v}")
rec = sum(1 for r in el if r["year"].isdigit() and int(r["year"]) >= 2020)
rec_nat = sum(1 for r in el if r["block"] == "natural NLO" and r["year"].isdigit() and int(r["year"]) >= 2020)
print(f"\neligible >= 2020: {rec} | natural NLO >= 2020: {rec_nat}")
