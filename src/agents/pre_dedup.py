# -*- coding: utf-8 -*-
# Reexecuta as 19 consultas do corpus e conta itens brutos vs. DOIs unicos (pendencia P3)
import urllib.request, urllib.parse, json, time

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

HDR = {"User-Agent": "lit-search/1.0 (mailto:pesquisa@exemplo.com)"}
bruto, unicos = 0, set()
com_resumo, sem_resumo = 0, 0
por_tema = {}
for tema, q, n in CONSULTAS:
    url = (f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(q)}"
           f"&rows={n}&filter=type:journal-article,from-pub-date:1990-01-01"
           f"&select=DOI,abstract")
    try:
        req = urllib.request.Request(url, headers=HDR)
        d = json.loads(urllib.request.urlopen(req, timeout=30).read())
        for w in d["message"]["items"]:
            bruto += 1
            por_tema[tema] = por_tema.get(tema, 0) + 1
            doi = (w.get("DOI") or "").lower()
            if doi:
                unicos.add(doi)
            if w.get("abstract"):
                com_resumo += 1
            else:
                sem_resumo += 1
    except Exception as e:
        print("ERRO", q, e)
    time.sleep(0.7)

print("brutos retornados hoje:", bruto)
print("unicos com DOI:", len(unicos))
print("duplicatas removidas:", bruto - len(unicos))
print("com resumo:", com_resumo, "| sem resumo:", sem_resumo,
      "| fracao resumo: %.2f" % (com_resumo / max(bruto, 1)))
for k, v in por_tema.items():
    print(" ", k, v)
