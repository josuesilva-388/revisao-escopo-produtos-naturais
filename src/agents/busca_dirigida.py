# -*- coding: utf-8 -*-
"""Busca bibliografica no CrossRef para achar DOIs corretos."""
import urllib.request, urllib.parse, json, io, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

CONSULTAS = [
    ("Luo 2021 Mater Adv EO",
     "Luo organic electro-optic materials modulators Materials Advances 2021"),
    ("Suponitsky Acc Chem Res 2014 hyperpolarizability",
     "Suponitsky hyperpolarizability density functional theory Accounts of Chemical Research"),
    ("Zongo 2015 annatto PMMA",
     "Zongo nonlinear optical annatto PMMA Applied Surface Science"),
]

for nome, q in CONSULTAS:
    url = ("https://api.crossref.org/works?query.bibliographic="
           + urllib.parse.quote(q) + "&rows=5")
    print("=" * 15, nome, "=" * 15)
    try:
        req = urllib.request.Request(
            url, headers={"User-Agent": "refcheck/1.0 (mailto:usuario@exemplo.com)"})
        items = json.load(urllib.request.urlopen(req, timeout=20))["message"]["items"]
        for it in items:
            autores = ", ".join(a.get("family", "?") for a in it.get("author", [])[:4])
            data = it.get("published-print") or it.get("published-online") or it.get("issued") or {}
            ano = data.get("date-parts", [[None]])[0][0]
            titulo = it.get("title", ["?"])[0]
            revista = it.get("container-title", ["?"])[0] if it.get("container-title") else "?"
            print(f"- {autores} ({ano}) | {titulo[:90]}")
            print(f"  {revista} {it.get('volume','?')}, {it.get('page', it.get('article-number','?'))} | DOI {it['DOI']}")
    except Exception as e:
        print("ERRO:", e)
    print()
