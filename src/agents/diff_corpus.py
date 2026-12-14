# -*- coding: utf-8 -*-
# Compara o conjunto de DOIs unicos retornado hoje vs. o corpus salvo
import urllib.request, urllib.parse, json, time, csv

CONSULTAS = [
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
HDR = {"User-Agent": "lit-search/1.0 (mailto:pesquisa@exemplo.com)"}
unicos, bruto = set(), 0
for q, n in CONSULTAS:
    url = (f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(q)}"
           f"&rows={n}&filter=type:journal-article,from-pub-date:1990-01-01&select=DOI")
    try:
        req = urllib.request.Request(url, headers=HDR)
        d = json.loads(urllib.request.urlopen(req, timeout=30).read())
        for w in d["message"]["items"]:
            bruto += 1
            if w.get("DOI"):
                unicos.add(w["DOI"].lower())
    except Exception as e:
        print("ERRO", q, e)
    time.sleep(0.6)

corpus = {r["doi"].lower() for r in csv.DictReader(
    open(r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_curado.csv",
         encoding="utf-8-sig"))}
print("brutos:", bruto, "| unicos hoje:", len(unicos), "| corpus:", len(corpus))
print("conjuntos iguais:", unicos == corpus)
so_hoje = unicos - corpus
so_corpus = corpus - unicos
print("so hoje (%d):" % len(so_hoje), sorted(so_hoje)[:15])
print("so no corpus (%d):" % len(so_corpus), sorted(so_corpus)[:15])
