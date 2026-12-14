# -*- coding: utf-8 -*-
# Re-runs the 19 corpus queries and counts raw items vs. unique DOIs (pending item P3)
import urllib.request, urllib.parse, json, time

QUERIES = [
    ("EO fundamentals", "organic electro-optic chromophore hyperpolarizability design", 12),
    ("EO fundamentals", "electro-optic poled polymer r33 chromophore", 10),
    ("EO fundamentals", "donor pi acceptor chromophore nonlinear optical second order", 10),
    ("natural NLO", "norbixin nonlinear optical", 8),
    ("natural NLO", "bixin annatto nonlinear optical Z-scan", 8),
    ("natural NLO", "naphthoquinone nonlinear optical properties", 8),
    ("natural NLO", "lapachone lapachol optical properties DFT", 8),
    ("natural NLO", "anthraquinone nonlinear optical density functional", 8),
    ("natural NLO", "curcumin nonlinear optical third order", 8),
    ("natural NLO", "anthocyanin nonlinear optical", 8),
    ("natural NLO", "carotenoid third-order optical nonlinearity", 8),
    ("natural NLO", "makaluvamine nonlinear optical", 5),
    ("natural NLO", "natural dye nonlinear optical Z-scan thin film", 10),
    ("methods", "hyperpolarizability density functional theory benchmark chromophore", 10),
    ("methods", "time-dependent DFT first hyperpolarizability solvent effect", 8),
    ("methods", "molecular dynamics poled polymer electro-optic aggregation", 8),
    ("applications", "phthalocyanine optical limiter nonlinear absorption", 8),
    ("applications", "polyaniline PEDOT electromagnetic interference shielding", 8),
    ("applications", "solventochromic probe push-pull fluorophore", 6),
    ("benchmarks", "hyper-Rayleigh scattering EFISH hyperpolarizability measurement", 10),
]

HDR = {"User-Agent": "lit-search/1.0 (mailto:research@example.com)"}
raw, unique = 0, set()
with_abstract, without_abstract = 0, 0
per_block = {}
for block, q, n in QUERIES:
    url = (f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(q)}"
           f"&rows={n}&filter=type:journal-article,from-pub-date:1990-01-01"
           f"&select=DOI,abstract")
    try:
        req = urllib.request.Request(url, headers=HDR)
        d = json.loads(urllib.request.urlopen(req, timeout=30).read())
        for w in d["message"]["items"]:
            raw += 1
            per_block[block] = per_block.get(block, 0) + 1
            doi = (w.get("DOI") or "").lower()
            if doi:
                unique.add(doi)
            if w.get("abstract"):
                with_abstract += 1
            else:
                without_abstract += 1
    except Exception as e:
        print("ERROR", q, e)
    time.sleep(0.7)

print("raw returned today:", raw)
print("unique with DOI:", len(unique))
print("duplicates removed:", raw - len(unique))
print("with abstract:", with_abstract, "| without abstract:", without_abstract,
      "| abstract fraction: %.2f" % (with_abstract / max(raw, 1)))
for k, v in per_block.items():
    print(" ", k, v)
