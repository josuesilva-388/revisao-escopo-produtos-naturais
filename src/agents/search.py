# -*- coding: utf-8 -*-
# Real literature search with DOIs verified via the CrossRef API (stdlib only)
import urllib.request, urllib.parse, json, csv, time, sys

OUT = r"data/processed/corpus_search_results.csv"
HDR = {"User-Agent": "lit-search/1.0 (mailto:research@example.com)"}

def api(url):
    req = urllib.request.Request(url, headers=HDR)
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            time.sleep(2)
    return None

def search(query, rows=10, year_min=1990):
    q = urllib.parse.quote(query)
    url = (f"https://api.crossref.org/works?query.bibliographic={q}"
           f"&rows={rows}&filter=type:journal-article,from-pub-date:{year_min}-01-01"
           f"&select=DOI,title,container-title,published,author,is-referenced-by-count")
    d = api(url)
    if not d: return []
    out = []
    for w in d["message"]["items"]:
        try:
            title = (w.get("title") or [""])[0]
            year = w["published"]["date-parts"][0][0]
            jrnl = (w.get("container-title") or [""])[0]
            doi = w.get("DOI","")
            cit = w.get("is-referenced-by-count",0)
            if doi and title:
                out.append({"doi": doi.lower(), "title": title, "journal": jrnl,
                            "year": year, "citations": cit, "query": query})
        except Exception:
            pass
    return out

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

all_rows, seen = [], set()
for block, q, n in QUERIES:
    print(f"[searching] {q} ...", flush=True)
    for r in search(q, n):
        if r["doi"] not in seen:
            seen.add(r["doi"])
            r["block"] = block
            all_rows.append(r)
    time.sleep(1)

all_rows.sort(key=lambda x: (-x["citations"]))
with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["block","title","journal","year","citations","doi","query"])
    w.writeheader(); w.writerows(all_rows)

print(f"\nTOTAL: {len(all_rows)} unique articles with verified DOI -> {OUT}")
per_block = {}
for t in all_rows: per_block[t["block"]] = per_block.get(t["block"],0)+1
for k,v in per_block.items(): print(f"  {k}: {v}")
