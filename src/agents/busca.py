# -*- coding: utf-8 -*-
# Busca literatura real com DOIs verificados via CrossRef API (stdlib only)
import urllib.request, urllib.parse, json, csv, time, sys

OUT = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_verificadas.csv"
HDR = {"User-Agent": "lit-search/1.0 (mailto:pesquisa@exemplo.com)"}

def api(url):
    req = urllib.request.Request(url, headers=HDR)
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            time.sleep(2)
    return None

def busca(query, rows=10, ano_min=1990):
    q = urllib.parse.quote(query)
    url = (f"https://api.crossref.org/works?query.bibliographic={q}"
           f"&rows={rows}&filter=type:journal-article,from-pub-date:{ano_min}-01-01"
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
                out.append({"doi": doi.lower(), "titulo": title, "revista": jrnl,
                            "ano": year, "citacoes": cit, "consulta": query})
        except Exception:
            pass
    return out

CONSULTAS = [
    ("fundamentos EO", "organic electro-optic chromophore hyperpolarizability design", 12),
    ("fundamentos EO", "electro-optic poled polymer r33 chromophore", 10),
    ("fundamentos EO", "donor pi acceptor chromophore nonlinear optical second order", 10),
    ("NLO natural", "norbixin nonlinear optical", 8),
    ("NLO natural", "bixin annatto nonlinear optical Z-scan", 8),
    ("NLO natural", "naphthoquinone nonlinear optical properties", 8),
    ("NLO natural", "lapachone lapachol optical properties DFT", 8),
    ("NLO natural", "anthraquinone nonlinear optical density functional", 8),
    ("NLO natural", "curcumin nonlinear optical third order", 8),
    ("NLO natural", "anthocyanin nonlinear optical", 8),
    ("NLO natural", "carotenoid third-order optical nonlinearity", 8),
    ("NLO natural", "makaluvamine nonlinear optical", 5),
    ("NLO natural", "natural dye nonlinear optical Z-scan thin film", 10),
    ("metodo", "hyperpolarizability density functional theory benchmark chromophore", 10),
    ("metodo", "time-dependent DFT first hyperpolarizability solvent effect", 8),
    ("metodo", "molecular dynamics poled polymer electro-optic aggregation", 8),
    ("aplicacao", "phthalocyanine optical limiter nonlinear absorption", 8),
    ("aplicacao", "polyaniline PEDOT electromagnetic interference shielding", 8),
    ("aplicacao", "solventochromic probe push-pull fluorophore", 6),
    ("benchmarks", "hyper-Rayleigh scattering EFISH hyperpolarizability measurement", 10),
]

todos, vistos = [], set()
for tema, q, n in CONSULTAS:
    print(f"[buscando] {q} ...", flush=True)
    for r in busca(q, n):
        if r["doi"] not in vistos:
            vistos.add(r["doi"])
            r["tema"] = tema
            todos.append(r)
    time.sleep(1)

todos.sort(key=lambda x: (-x["citacoes"]))
with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["tema","titulo","revista","ano","citacoes","doi","consulta"])
    w.writeheader(); w.writerows(todos)

print(f"\nTOTAL: {len(todos)} artigos únicos com DOI verificado -> {OUT}")
por_tema = {}
for t in todos: por_tema[t["tema"]] = por_tema.get(t["tema"],0)+1
for k,v in por_tema.items(): print(f"  {k}: {v}")
