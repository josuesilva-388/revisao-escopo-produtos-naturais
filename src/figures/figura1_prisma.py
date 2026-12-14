# -*- coding: utf-8 -*-
"""Recria a Figura 1 (fluxo PRISMA) com os numeros verificados do corpus."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = r"C:\Users\VAIO FE16\Downloads\_figura1_v2.png"
NAVY = "#1b2a4a"

fig, ax = plt.subplots(figsize=(10.24, 8.0), dpi=125)
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")

def box(x, y, w, h, lines, fs=10):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                 fc="white", ec=NAVY, lw=1.8, mutation_scale=1))
    ax.text(x + w/2, y + h/2, lines, ha="center", va="center",
            fontsize=fs, color="#222", linespacing=1.5)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                 mutation_scale=18, color=NAVY, lw=1.6))

# rotulos de fase (verticais, esquerda)
for txt, y in [("Identificação", 8.55), ("Triagem", 5.0), ("Inclusão", 1.6)]:
    ax.text(0.35, y, txt, rotation=90, ha="center", va="center",
            fontsize=13, color=NAVY, fontweight="bold")

# ---- linha 1: Identificacao
box(0.9, 7.7, 4.4, 1.7,
    "Registros identificados na API do CrossRef\n"
    "(cinco blocos de consulta)\nn = 169", 10.5)
box(5.9, 7.7, 3.9, 1.7,
    "Duplicatas removidas por DOI\nn = 17", 10.5)

# ---- linha 2: Triagem
box(0.9, 4.2, 4.4, 1.7,
    "Registros únicos com DOI verificado,\n"
    "triados por título e resumo\nn = 152", 10.5)
box(5.9, 3.6, 3.9, 2.9,
    "Registros excluídos: n = 45\n"
    "fora do escopo: 36\n"
    "registros secundários: 7\n"
    "duplicata de anais: 1\n"
    "artigo retirado: 1", 10)

# ---- linha 3: Inclusao
box(0.9, 0.5, 4.4, 2.6,
    "Artigos incluídos no corpus: n = 107\n"
    "produtos naturais: 28\n"
    "fundamentos eletro-ópticos: 28\n"
    "absorvedores e limitadores: 22\n"
    "métodos computacionais: 20\n"
    "técnicas de medida: 9", 10)
box(5.9, 0.9, 3.9, 1.4,
    "Referências de buscas dirigidas\n(fora do corpus)\nn = 34", 10)

arrow(5.35, 8.55, 5.85, 8.55)
arrow(3.1, 7.55, 3.1, 6.05)
arrow(5.35, 5.05, 5.85, 5.05)
arrow(3.1, 4.05, 3.1, 3.25)

plt.tight_layout()
plt.savefig(OUT, bbox_inches="tight", facecolor="white")
print("figura salva:", OUT)
