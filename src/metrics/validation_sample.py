# -*- coding: utf-8 -*-
"""P4: sample for human validation of the screening.
   Sample stratified by decision (yes/no), n>=46, fixed seed 42.
   Generates: (1) blind spreadsheet for the 2 human evaluators
              (2) answer key with the AI decision (not sent to evaluators)
"""
import csv, random

SRC = r"data/processed/corpus_164_decisions.csv"
OUT_BLIND = r"data/processed/evaluator_sample.csv"
OUT_KEY   = r"data/processed/ai_answer_key.csv"
SEED = 42
N = 46  # >= 46 per pending item P4

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
yes = [r for r in rows if r["eligible"] == "yes"]
no = [r for r in rows if r["eligible"] == "no"]

# proportional stratification
n_yes = round(N * len(yes) / len(rows))
n_no = N - n_yes
random.seed(SEED)
sample = random.sample(yes, n_yes) + random.sample(no, n_no)
random.shuffle(sample)

with open(OUT_BLIND, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "title", "journal", "year",
                "eval1_include", "eval2_include", "note"])
    for i, r in enumerate(sample, 1):
        w.writerow([i, r["title"], r["journal"], r["year"], "", "", ""])

with open(OUT_KEY, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["id", "doi", "ai_eligible", "ai_exclusion_reason"])
    for i, r in enumerate(sample, 1):
        w.writerow([i, r["doi"], r["eligible"], r.get("exclusion_reason", "")])

print(f"sample: {n_yes} included + {n_no} excluded = {N} (seed {SEED})")
print(f"blind for evaluators: {OUT_BLIND}")
print(f"AI answer key (internal): {OUT_KEY}")
