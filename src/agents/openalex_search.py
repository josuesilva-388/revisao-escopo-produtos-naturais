# -*- coding: utf-8 -*-
"""P6: repetition of the 19 queries on OpenAlex.
   Same search intent (search + type/year filter), same limits.
   Reports: unique records, overlap with the corpus and new records.
"""
import urllib.request, urllib.parse, json, csv, time

CSV = r"data/processed/corpus_164_decisions.csv"
OUT = r"data/results/openalex_new_131.csv"
HDR = {"User-Agent": "lit-search/1.0 (mailto:research@example.com)"}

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

def api(url):
    req = urllib.request.Request(url, headers=HDR)
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            time.sleep(2)
    return None

def search(query, n):
    q = urllib.parse.quote(query)
    url = ("https://api.openalex.org/works?search=" + q +
           "&filter=from_publication_date:1990-01-01,type:article"
           f"&per-page={n}&select=doi,title,publication_year,primary_location,cited_by_count")
    d = api(url)
    if not d: return []
    out = []
    for w in d.get("results", []):
        doi = (w.get("doi") or "").replace("https://doi.org/", "").lower()
        tit = w.get("title") or ""
        loc = w.get("primary_location") or {}
        rev = ((loc.get("source") or {}).get("display_name")) or ""
        if doi and tit:
            out.append({"doi": doi, "title": tit, "journal": rev,
                        "year": w.get("publication_year", ""), "query": query})
    return out

corpus = {r["doi"].strip().lower() for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))}
print(f"corpus: {len(corpus)} DOIs")

all_rows, seen, raw = [], set(), 0
for block, q, n in QUERIES:
    rs = search(q, n)
    raw += len(rs)
    for r in rs:
        if r["doi"] not in seen:
            seen.add(r["doi"]); r["block"] = block; all_rows.append(r)
    time.sleep(0.4)

new = [r for r in all_rows if r["doi"] not in corpus]
print(f"openalex: {raw} raw -> {len(all_rows)} unique | shared with corpus: {len(all_rows)-len(new)} | NEW: {len(new)}")

# relevance signal from title keywords (quick screening)
KW_NAT = ["bixin","norbixin","annatto","carotenoid","anthocyanin","curcumin",
          "naphthoquinone","anthraquinone","lapach","juglone","lawsone","henna",
          "makaluvamine","dermacozin","chalcone","natural dye","natural product",
          "phthalocyanine","porphyrin","ixora","acai","turmeric","bixa"]
KW_NLO = ["nonlinear optical","hyperpolarizability","second harmonic","z-scan",
          "optical limit","third-order","electro-optic","nlo"]
cand = []
for r in new:
    t = r["title"].lower()
    nat = any(k in t for k in KW_NAT); nlo = any(k in t for k in KW_NLO)
    if nat and nlo: cand.append(r)

with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["block","title","journal","year","doi","query"])
    w.writeheader(); w.writerows(new)

print(f"new potentially relevant records (natural+NLO signal in title): {len(cand)}")
for r in cand: print("   *", r["year"], "|", r["title"][:90], "|", r["doi"])
print("full list of new records:", OUT)
