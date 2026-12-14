# -*- coding: utf-8 -*-
"""P4: Cohen's kappa and human-validation metrics vs AI screening.
   Usage: fill in eval1_include / eval2_include in evaluator_sample.csv
   with 'yes' or 'no', then run this script.
   Computes: kappa (AI vs each evaluator and vs consensus), sensitivity,
   specificity (Wilson 95% CI), inter-evaluator kappa,
   kappa 95% CI by bootstrap (10000 resamples).
"""
import csv, random, math

BLIND = r"data/processed/evaluator_sample.csv"
KEY   = r"data/processed/ai_answer_key.csv"

def norm(s):
    s = (s or "").strip().lower()
    return {"sim": "yes", "s": "yes", "yes": "yes", "1": "yes",
            "não": "no", "nao": "no", "n": "no", "no": "no", "0": "no"}.get(s)

def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    pa = sum(x == "yes" for x in a) / n; pb = sum(x == "yes" for x in b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")

def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 0.0)
    p = k / n; den = 1 + z*z/n
    c = (p + z*z/(2*n)) / den
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / den
    return (c - h, c + h)

def boot_kappa(a, b, reps=10000, seed=42):
    rng = random.Random(seed); n = len(a); ks = []
    for _ in range(reps):
        idx = [rng.randrange(n) for _ in range(n)]
        ks.append(kappa([a[i] for i in idx], [b[i] for i in idx]))
    ks.sort()
    return ks[int(0.025*reps)], ks[int(0.975*reps)]

blind = {int(r["id"]): r for r in csv.DictReader(open(BLIND, encoding="utf-8-sig"))}
key   = {int(r["id"]): r for r in csv.DictReader(open(KEY, encoding="utf-8-sig"))}
ids = sorted(blind)
ia   = [norm(key[i]["ai_eligible"]) for i in ids]
av1  = [norm(blind[i]["eval1_include"]) for i in ids]
av2  = [norm(blind[i]["eval2_include"]) for i in ids]

if any(v is None for v in av1) or any(v is None for v in av2):
    miss1 = sum(v is None for v in av1); miss2 = sum(v is None for v in av2)
    print(f"incomplete spreadsheet: evaluator 1 missing {miss1}, evaluator 2 missing {miss2}")
    raise SystemExit

consensus = ["yes" if (x == "yes" and y == "yes") else
             "no" if (x == "no" and y == "no") else "div" for x, y in zip(av1, av2)]

print("== Kappa AI vs evaluators ==")
for name, av in [("evaluator 1", av1), ("evaluator 2", av2)]:
    lo, hi = boot_kappa(ia, av)
    print(f"  AI vs {name}: kappa = {kappa(ia, av):.3f}  95% CI [{lo:.3f}, {hi:.3f}]")
ok = [i for i, c in zip(ids, consensus) if c != "div"]
iac = [norm(key[i]["ai_eligible"]) for i in ok]; cc = [consensus[ids.index(i)] for i in ok]
lo, hi = boot_kappa(iac, cc)
print(f"  AI vs consensus ({len(ok)} without divergence): kappa = {kappa(iac, cc):.3f}  95% CI [{lo:.3f}, {hi:.3f}]")
lo, hi = boot_kappa(av1, av2)
print(f"  evaluator 1 vs evaluator 2: kappa = {kappa(av1, av2):.3f}  95% CI [{lo:.3f}, {hi:.3f}]")

tp = sum(1 for x, y in zip(ia, consensus) if x == "yes" and y == "yes")
fp = sum(1 for x, y in zip(ia, consensus) if x == "yes" and y == "no")
fn = sum(1 for x, y in zip(ia, consensus) if x == "no" and y == "yes")
tn = sum(1 for x, y in zip(ia, consensus) if x == "no" and y == "no")
sens = tp / (tp + fn) if tp + fn else float("nan")
spec = tn / (tn + fp) if tn + fp else float("nan")
l1, h1 = wilson(tp, tp + fn); l2, h2 = wilson(tn, tn + fp)
print(f"\n== AI vs human consensus (reference = human) ==")
print(f"  TP={tp} FP={fp} FN={fn} TN={tn}")
print(f"  sensitivity = {sens:.3f}  95% CI [{l1:.3f}, {h1:.3f}]")
print(f"  specificity = {spec:.3f}  95% CI [{l2:.3f}, {h2:.3f}]")
