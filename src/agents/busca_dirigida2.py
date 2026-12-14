# -*- coding: utf-8 -*-
import urllib.request, urllib.parse, json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

CONSULTAS = [
    ("Mater Adv 2021 vol2 p3155",
     "electro-optic organic chromophore review", "Materials Advances"),
    ("Acc Chem Res 2014 vol47 p2585",
     "hyperpolarizability density functional chromophore", "Accounts of Chemical Research"),
]

for nome, q, cont in CONSULTAS:
    url = ("https://api.crossref.org/works?query.bibliographic=" + urllib.parse.quote(q)
           + "&query.container-title=" + urllib.parse.quote(cont) + "&rows=6")
    print("=" * 15, nome, "=" * 15)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "refcheck/1.0 (mailto:usuario@exemplo.com)"})
        items = json.load(urllib.request.urlopen(req, timeout=20))["message"]["items"]
        for it in items:
            autores = ", ".join(a.get("family", "?") for a in it.get("author", [])[:4])
            data = it.get("issued") or {}
            ano = data.get("date-parts", [[None]])[0][0]
            titulo = it.get("title", ["?"])[0]
            revista = it.get("container-title", ["?"])[0] if it.get("container-title") else "?"
            print(f"- {autores} ({ano}) | {titulo[:85]}")
            print(f"  {revista} {it.get('volume','?')}, {it.get('page', it.get('article-number','?'))} | DOI {it['DOI']}")
    except Exception as e:
        print("ERRO:", e)
    print()
