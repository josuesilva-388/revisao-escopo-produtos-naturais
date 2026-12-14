# -*- coding: utf-8 -*-
"""P4: amostra para validacao humana da triagem.
   Amostra estratificada por decisao (sim/nao), n>=46, semente fixa 42.
   Gera: (1) planilha cega para os 2 avaliadores humanos
         (2) gabarito com a decisao da IA (nao vai para avaliador)
"""
import csv, random

SRC = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_verificadas.csv"
OUT_BLIND = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\amostra_avaliadores.csv"
OUT_KEY   = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\amostra_gabarito_ia.csv"
SEED = 42
N = 46  # >= 46 conforme pendencia P4

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
sim = [r for r in rows if r["elegivel"] == "sim"]
nao = [r for r in rows if r["elegivel"] == "não"]

# estratificacao proporcional: 46 de 152 (~30,3%)
n_sim = round(N * len(sim) / len(rows))   # 32
n_nao = N - n_sim                          # 14
random.seed(SEED)
amostra = random.sample(sim, n_sim) + random.sample(nao, n_nao)
random.shuffle(amostra)

with open(OUT_BLIND, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "titulo", "revista", "ano",
                "aval1_inclui", "aval2_inclui", "observacao"])
    for i, r in enumerate(amostra, 1):
        w.writerow([i, r["titulo"], r["revista"], r["ano"], "", "", ""])

with open(OUT_KEY, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "doi", "elegivel_ia", "motivo_exclusao_ia"])
    for i, r in enumerate(amostra, 1):
        w.writerow([i, r["doi"], r["elegivel"], r.get("motivo_exclusao", "")])

print(f"amostra: {n_sim} incluidos + {n_nao} excluidos = {N} (semente {SEED})")
print(f"cega p/ avaliadores: {OUT_BLIND}")
print(f"gabarito IA (interno): {OUT_KEY}")
