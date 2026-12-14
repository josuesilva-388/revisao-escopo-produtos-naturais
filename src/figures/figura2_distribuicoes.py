# -*- coding: utf-8 -*-
"""P8: Figura 2 - distribuicoes do corpus (ano x tecnica de medida/nivel de teoria)."""
import csv, collections
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from docx import Document

CSV = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_verificadas.csv"
DOC = r"C:\Users\VAIO FE16\Downloads\Produtos naturais (revisão de escopo) - v2 revisão computação.docx"
OUT = r"C:\Users\VAIO FE16\Downloads\_figura2.png"
NAVY = "#1b2a4a"

# painel a: ano (corpus incluido)
rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
anos = collections.Counter(int(r["ano"]) for r in rows
                           if r["elegivel"] == "sim" and r["ano"].isdigit())
faixa = list(range(min(anos), max(anos) + 1))
vals = [anos.get(a, 0) for a in faixa]

# painel b: tecnicas (Tabela 2 do doc, coluna Metodos de analise)
d = Document(DOC)
PAD = [("Z-scan", "z-scan"), ("DFT/TD-DFT", "dft"), ("MP2/PCM", "mp2"),
       ("UV-Vis", "uv-vis"), ("Limitação óptica (OL)", "ol"),
       ("HRS/GTH", "hrs"), ("Raman/IR/FTIR", "raman"),
       ("Porta de Kerr", "kerr"), ("Lente térmica", "lente"),
       ("Solvatocromismo", "solvatocrom"), ("Din. estado excitado", "dinâmica")]
tec = collections.Counter()
for row in d.tables[4].rows[1:]:
    met = row.cells[4].text.lower()
    for nome, pat in PAD:
        if pat in met: tec[nome] += 1
    if "gth" in met: tec["HRS/GTH"] += 1
    if "ftir" in met and "raman" not in met: tec["Raman/IR/FTIR"] += 1
    if "espectroscopia" in met: tec["Espectroscopia"] = tec.get("Espectroscopia", 0) + 1
    if "síntese" in met or "sintese" in met: tec["Síntese"] = tec.get("Síntese", 0) + 1

tec = dict(sorted(tec.items(), key=lambda x: -x[1]))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=150)
a1.bar(faixa, vals, color=NAVY, edgecolor="white", linewidth=0.4)
a1.set_xlabel("Ano de publicação")
a1.set_ylabel("Artigos incluídos (n)")
a1.set_title("(a) Distribuição por ano de publicação", fontsize=11)
a1.set_xticks(range(1990, 2030, 5))
a1.tick_params(axis="x", labelsize=9)
a1.spines[["top", "right"]].set_visible(False)

a2.barh(list(tec.keys())[::-1], list(tec.values())[::-1], color=NAVY, edgecolor="white")
a2.set_xlabel("Linhas da Tabela 2 que reportam a técnica (n)")
a2.set_title("(b) Técnica de medida / nível de teoria", fontsize=11)
a2.tick_params(axis="y", labelsize=9)
a2.spines[["top", "right"]].set_visible(False)
for i, v in enumerate(list(tec.values())[::-1]):
    a2.text(v + 0.08, i, str(v), va="center", fontsize=9)

plt.tight_layout()
plt.savefig(OUT, bbox_inches="tight", facecolor="white")
print("figura:", OUT)
print("anos:", sum(vals), "artigos | tecnicas:", dict(tec))
