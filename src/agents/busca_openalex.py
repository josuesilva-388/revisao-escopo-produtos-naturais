# -*- coding: utf-8 -*-
"""P6: repeticao das 19 consultas no OpenAlex.
   Mesma intencao de busca (search + filtro de tipo/ano), mesmos limites.
   Reporta: registros unicos, sobreposicao com o corpus de 152 e novos.
"""
import urllib.request, urllib.parse, json, csv, time

CSV = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_verificadas.csv"
OUT = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\openalex_novos.csv"
HDR = {"User-Agent": "lit-search/1.0 (mailto:pesquisa@exemplo.com)"}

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

def api(url):
    req = urllib.request.Request(url, headers=HDR)
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            time.sleep(2)
    return None

def busca(query, n):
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
            out.append({"doi": doi, "titulo": tit, "revista": rev,
                        "ano": w.get("publication_year", ""), "consulta": query})
    return out

corpus = {r["doi"].strip().lower() for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))}
print(f"corpus: {len(corpus)} DOIs")

todos, vistos, bruto = [], set(), 0
for tema, q, n in CONSULTAS:
    rs = busca(q, n)
    bruto += len(rs)
    for r in rs:
        if r["doi"] not in vistos:
            vistos.add(r["doi"]); r["tema"] = tema; todos.append(r)
    time.sleep(0.4)

novos = [r for r in todos if r["doi"] not in corpus]
print(f"openalex: {bruto} brutos -> {len(todos)} unicos | em comum c/ corpus: {len(todos)-len(novos)} | NOVOS: {len(novos)}")

# sinal de relevancia por palavras-chave no titulo (triagem rapida)
KW_NAT = ["bixin","norbixin","annatto","carotenoid","anthocyanin","curcumin",
          "naphthoquinone","anthraquinone","lapach","juglone","lawsone","henna",
          "makaluvamine","dermacozin","chalcone","natural dye","natural product",
          "phthalocyanine","porphyrin","ixora","acai","turmeric","bixa"]
KW_NLO = ["nonlinear optical","hyperpolarizability","second harmonic","z-scan",
          "optical limit","third-order","electro-optic","nlo"]
prov = []
for r in novos:
    t = r["titulo"].lower()
    nat = any(k in t for k in KW_NAT); nlo = any(k in t for k in KW_NLO)
    if nat and nlo: prov.append(r)

with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["tema","titulo","revista","ano","doi","consulta"])
    w.writeheader(); w.writerows(novos)

print(f"novos potencialmente pertinentes (sinal natural+NLO no titulo): {len(prov)}")
for r in prov: print("   *", r["ano"], "|", r["titulo"][:90], "|", r["doi"])
print("lista completa de novos:", OUT)
