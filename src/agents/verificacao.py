# -*- coding: utf-8 -*-
"""Auditoria real dos 152 DOIs do corpus (pendencias P3, Tabela B):
- resolve cada DOI na API do CrossRef
- confere titulo/revista/ano contra o CSV
- conta presenca de resumo
- verifica retratacao (update-to / retracted)
Saida: _auditoria_corpus.txt com o relatorio e _auditoria_flag.csv com divergencias.
"""
import urllib.request, urllib.parse, json, csv, time, io, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
SRC = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_curado.csv"
HDR = {"User-Agent": "auditoria-corpus/1.0 (mailto:pesquisa@exemplo.com)"}

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
resolvidos = falhas = com_resumo = retract = diverg = 0
flags = []
for i, r in enumerate(rows):
    doi = r["doi"].strip().lower()
    try:
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
        req = urllib.request.Request(url, headers=HDR)
        w = json.loads(urllib.request.urlopen(req, timeout=25).read())["message"]
        resolvidos += 1
        if w.get("abstract"):
            com_resumo += 1
        rels = w.get("relation", {})
        if any("retract" in k.lower() for k in rels) or \
           any("retract" in (u.get("relation-type") or "").lower() for u in w.get("update-to", [])):
            retract += 1
            flags.append((doi, "RETRATADO", ""))
        tit_api = (w.get("title") or [""])[0].lower()
        tit_csv = r["titulo"].lower()
        if tit_api[:40] != tit_csv[:40]:
            diverg += 1
            flags.append((doi, "titulo difere", f"{tit_csv[:60]} <> {tit_api[:60]}"))
        rev_api = (w.get("container-title") or [""])[0].lower()
        if rev_api[:30] != r["revista"].lower()[:30]:
            diverg += 1
            flags.append((doi, "revista difere", f"{r['revista'][:50]} <> {rev_api[:50]}"))
        ano_api = str(w.get("published", {}).get("date-parts", [[None]])[0][0])
        if ano_api != str(r["ano"]):
            flags.append((doi, "ano difere", f"{r['ano']} <> {ano_api}"))
    except Exception as e:
        falhas += 1
        flags.append((doi, "FALHA", str(e)[:80]))
    if (i + 1) % 25 == 0:
        print(f"... {i+1}/152")
    time.sleep(0.35)

rep = f"""AUDITORIA DO CORPUS - 152 DOIs (executado 14/12/2026)
DOIs resolvidos no CrossRef: {resolvidos} de 152
Falhas de resolucao: {falhas}
Registros com resumo disponivel: {com_resumo} ({com_resumo/152*100:.0f}%)
Registros retratados detectados: {retract}
Divergencias titulo/revista: {diverg}
Flags totais: {len(flags)}
"""
print(rep)
with open(r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\_auditoria_corpus.txt", "w", encoding="utf-8") as f:
    f.write(rep + "\nDETALHE DAS FLAGS:\n")
    for d2, t, x in flags:
        f.write(f"  {d2} | {t} | {x}\n")
with open(r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\_auditoria_flag.csv", "w", newline="", encoding="utf-8-sig") as f:
    wcsv = csv.writer(f)
    wcsv.writerow(["doi", "tipo", "detalhe"])
    wcsv.writerows(flags)
