# -*- coding: utf-8 -*-
"""P8: Figure 2 - corpus distributions (year x measurement technique/level of theory).
   Panel (b) reads the evidence table of the article docx (PT source)."""
import csv, collections
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from docx import Document

CSV = r"data/processed/corpus_164_decisions.csv"
DOC = r"article_v2_computation.docx"   # master docx (evidence table, tables[4])
OUT = r"figure2_distributions.png"
NAVY = "#1b2a4a"

# panel a: year (included corpus)
rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
years = collections.Counter(int(r["year"]) for r in rows
                            if r["eligible"] == "yes" and r["year"].isdigit())
rng = list(range(min(years), max(years) + 1))
vals = [years.get(a, 0) for a in rng]

# panel b: techniques (article table, analysis-methods column)
d = Document(DOC)
PAD = [("Z-scan", "z-scan"), ("DFT/TD-DFT", "dft"), ("MP2/PCM", "mp2"),
       ("UV-Vis", "uv-vis"), ("Optical limiting (OL)", "ol"),
       ("HRS/GTH", "hrs"), ("Raman/IR/FTIR", "raman"),
       ("Kerr gate", "kerr"), ("Thermal lens", "lente"),
       ("Solvatochromism", "solvatocrom"), ("Excited-state dyn.", "dinâmica")]
tec = collections.Counter()
for row in d.tables[4].rows[1:]:
    met = row.cells[4].text.lower()
    for name, pat in PAD:
        if pat in met: tec[name] += 1
    if "gth" in met: tec["HRS/GTH"] += 1
    if "ftir" in met and "raman" not in met: tec["Raman/IR/FTIR"] += 1
    if "espectroscopia" in met: tec["Spectroscopy"] = tec.get("Spectroscopy", 0) + 1
    if "síntese" in met or "sintese" in met: tec["Synthesis"] = tec.get("Synthesis", 0) + 1

tec = dict(sorted(tec.items(), key=lambda x: -x[1]))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11.5, 4.4), dpi=150)
a1.bar(rng, vals, color=NAVY, edgecolor="white", linewidth=0.4)
a1.set_xlabel("Publication year")
a1.set_ylabel("Included articles (n)")
a1.set_title("(a) Distribution by publication year", fontsize=11)
a1.set_xticks(range(1990, 2030, 5))
a1.tick_params(axis="x", labelsize=9)
a1.spines[["top", "right"]].set_visible(False)

a2.barh(list(tec.keys())[::-1], list(tec.values())[::-1], color=NAVY, edgecolor="white")
a2.set_xlabel("Evidence-table rows reporting the technique (n)")
a2.set_title("(b) Measurement technique / level of theory", fontsize=11)
a2.tick_params(axis="y", labelsize=9)
a2.spines[["top", "right"]].set_visible(False)
for i, v in enumerate(list(tec.values())[::-1]):
    a2.text(v + 0.08, i, str(v), va="center", fontsize=9)

plt.tight_layout()
plt.savefig(OUT, bbox_inches="tight", facecolor="white")
print("figure:", OUT)
print("years:", sum(vals), "articles | techniques:", dict(tec))
