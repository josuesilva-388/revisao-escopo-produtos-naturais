# -*- coding: utf-8 -*-
"""Recreates Figure 1 (PRISMA flow) with the verified corpus numbers,
   including the OpenAlex arm (P6): 147 identified, 16 overlap,
   131 new screened, 12 included after abstract reading."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = r"figure1_prisma.png"
NAVY = "#1b2a4a"

fig, ax = plt.subplots(figsize=(10.24, 8.4), dpi=125)
ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")

def box(x, y, w, h, lines, fs=10):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12",
                 fc="white", ec=NAVY, lw=1.8, mutation_scale=1))
    ax.text(x + w/2, y + h/2, lines, ha="center", va="center",
            fontsize=fs, color="#222", linespacing=1.5)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                 mutation_scale=18, color=NAVY, lw=1.6))

# phase labels (vertical, left)
for txt, y in [("Identification", 8.6), ("Screening", 5.1), ("Included", 1.55)]:
    ax.text(0.32, y, txt, rotation=90, ha="center", va="center",
            fontsize=13, color=NAVY, fontweight="bold")

# ---- row 1: Identification — two sources
box(0.9, 7.85, 3.1, 1.55,
    "CrossRef (5 blocks)\nn = 169", 10.5)
box(4.45, 7.85, 3.1, 1.55,
    "OpenAlex (same queries)\nn = 147", 10.5)
box(8.0, 7.4, 1.85, 2.0,
    "Duplicates and overlap by DOI\nn = 33", 9.5)

# ---- row 2: Screening
box(0.9, 4.35, 4.6, 1.55,
    "Unique records with verified DOI,\n"
    "screened by title and abstract\nn = 283 (152 + 131)", 10.5)
box(6.15, 3.75, 3.7, 3.0,
    "Records excluded: n = 164\n"
    "out of scope: 155\n"
    "secondary records: 7\n"
    "proceedings duplicate: 1\n"
    "retracted article: 1", 10)

# ---- row 3: Included
box(0.9, 0.45, 4.6, 2.55,
    "Articles included in the corpus: n = 119\n"
    "natural products: 40\n"
    "electro-optic fundamentals: 28\n"
    "absorbers and limiters: 22\n"
    "computational methods: 20\n"
    "measurement techniques: 9", 10)
box(6.15, 0.85, 3.7, 1.45,
    "References from targeted searches\n(outside the corpus)\nn = 31", 10)

arrow(7.6, 8.6, 7.95, 8.4)
arrow(3.2, 7.7, 3.2, 6.05)
arrow(5.55, 5.1, 6.1, 5.1)
arrow(3.2, 4.2, 3.2, 3.15)

plt.tight_layout()
plt.savefig(OUT, bbox_inches="tight", facecolor="white")
print("figure saved:", OUT)
