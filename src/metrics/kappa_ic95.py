# -*- coding: utf-8 -*-
"""P4: kappa de Cohen e metricas da validacao humana vs triagem IA.
   Uso: preencher aval1_inclui / aval2_inclui em amostra_avaliadores.csv
   com 'sim' ou 'não', depois rodar este script.
   Calcula: kappa (IA vs cada avaliador e vs consenso), sensibilidade,
   especificidade (IC 95% Wilson), kappa entre avaliadores,
   IC 95% do kappa por bootstrap (10000 reamostras).
"""
import csv, random, math

BLIND = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\amostra_avaliadores.csv"
KEY   = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\amostra_gabarito_ia.csv"

def norm(s):
    s = (s or "").strip().lower()
    return {"sim": "sim", "s": "sim", "yes": "sim", "1": "sim",
            "não": "não", "nao": "não", "n": "não", "no": "não", "0": "não"}.get(s)

def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    pa = sum(x == "sim" for x in a) / n; pb = sum(x == "sim" for x in b) / n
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
ia   = [key[i]["elegivel_ia"] for i in ids]
av1  = [norm(blind[i]["aval1_inclui"]) for i in ids]
av2  = [norm(blind[i]["aval2_inclui"]) for i in ids]

if any(v is None for v in av1) or any(v is None for v in av2):
    falt1 = sum(v is None for v in av1); falt2 = sum(v is None for v in av2)
    print(f"planilha incompleta: avaliador 1 faltam {falt1}, avaliador 2 faltam {falt2}")
    raise SystemExit

consenso = ["sim" if (x == "sim" and y == "sim") else
            "não" if (x == "não" and y == "não") else "div" for x, y in zip(av1, av2)]

print("== Kappa IA vs avaliadores ==")
for nome, av in [("avaliador 1", av1), ("avaliador 2", av2)]:
    lo, hi = boot_kappa(ia, av)
    print(f"  IA vs {nome}: kappa = {kappa(ia, av):.3f}  IC95% [{lo:.3f}, {hi:.3f}]")
ok = [i for i, c in zip(ids, consenso) if c != "div"]
iac = [key[i]["elegivel_ia"] for i in ok]; cc = [consenso[ids.index(i)] for i in ok]
lo, hi = boot_kappa(iac, cc)
print(f"  IA vs consenso ({len(ok)} sem divergência): kappa = {kappa(iac, cc):.3f}  IC95% [{lo:.3f}, {hi:.3f}]")
lo, hi = boot_kappa(av1, av2)
print(f"  avaliador 1 vs avaliador 2: kappa = {kappa(av1, av2):.3f}  IC95% [{lo:.3f}, {hi:.3f}]")

tp = sum(1 for x, y in zip(ia, consenso) if x == "sim" and y == "sim")
fp = sum(1 for x, y in zip(ia, consenso) if x == "sim" and y == "não")
fn = sum(1 for x, y in zip(ia, consenso) if x == "não" and y == "sim")
tn = sum(1 for x, y in zip(ia, consenso) if x == "não" and y == "não")
sens = tp / (tp + fn) if tp + fn else float("nan")
spec = tn / (tn + fp) if tn + fp else float("nan")
l1, h1 = wilson(tp, tp + fn); l2, h2 = wilson(tn, tn + fp)
print(f"\n== IA vs consenso humano (referência = humano) ==")
print(f"  VP={tp} FP={fp} FN={fn} VN={tn}")
print(f"  sensibilidade = {sens:.3f}  IC95% [{l1:.3f}, {h1:.3f}]")
print(f"  especificidade = {spec:.3f}  IC95% [{l2:.3f}, {h2:.3f}]")
