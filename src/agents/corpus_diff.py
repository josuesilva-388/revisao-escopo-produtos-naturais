# -*- coding: utf-8 -*-
# Compares the set of unique DOIs returned today vs. the saved corpus
import urllib.request, urllib.parse, json, time, csv

QUERIES = [
    ("organic electro-optic chromophore hyperpolarizability design", 12),
    ("electro-optic poled polymer r33 chromophore", 10),
    ("donor pi acceptor chromophore nonlinear optical second order", 10),
    ("norbixin nonlinear optical", 8),
    ("bixin annatto nonlinear optical Z-scan", 8),
    ("naphthoquinone nonlinear optical properties", 8),
    ("lapachone lapachol optical properties DFT", 8),
    ("anthraquinone nonlinear optical density functional", 8),
    ("curcumin nonlinear optical third order", 8),
    ("anthocyanin nonlinear optical", 8),
    ("carotenoid third-order optical nonlinearity", 8),
    ("makaluvamine nonlinear optical", 5),
    ("natural dye nonlinear optical Z-scan thin film", 10),
    ("hyperpolarizability density functional theory benchmark chromophore", 10),
    ("time-dependent DFT first hyperpolarizability solvent effect", 8),
    ("molecular dynamics poled polymer electro-optic aggregation", 8),
    ("phthalocyanine optical limiter nonlinear absorption", 8),
    ("polyaniline PEDOT electromagnetic interference shielding", 8),
    ("solventochromic probe push-pull fluorophore", 6),
    ("hyper-Rayleigh scattering EFISH hyperpolarizability measurement", 10),
]
HDR = {"User-Agent": "lit-search/1.0 (mailto:research@example.com)"}
unique, raw = set(), 0
for q, n in QUERIES:
    url = (f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(q)}"
           f"&rows={n}&filter=type:journal-article,from-pub-date:1990-01-01&select=DOI")
    try:
        req = urllib.request.Request(url, headers=HDR)
        d = json.loads(urllib.request.urlopen(req, timeout=30).read())
        for w in d["message"]["items"]:
            raw += 1
            if w.get("DOI"):
                unique.add(w["DOI"].lower())
    except Exception as e:
        print("ERROR", q, e)
    time.sleep(0.6)

corpus = {r["doi"].lower() for r in csv.DictReader(
    open(r"data/processed/corpus_164_decisions.csv",
         encoding="utf-8-sig"))}
print("raw:", raw, "| unique today:", len(unique), "| corpus:", len(corpus))
print("identical sets:", unique == corpus)
only_today = unique - corpus
only_corpus = corpus - unique
print("only today (%d):" % len(only_today), sorted(only_today)[:15])
print("only in corpus (%d):" % len(only_corpus), sorted(only_corpus)[:15])
