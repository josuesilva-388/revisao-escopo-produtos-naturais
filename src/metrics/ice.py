# -*- coding: utf-8 -*-
"""Evidence Coverage Index (ICE) from the coverage matrix.
   Reads a CSV spreadsheet (class x 7 steps; values yes/partial/no) and computes
   ICE per class and per step. Sensitivity test: --weight 0.25|0.5|0.75.
"""
import csv, sys, collections

def ice(path, w=0.5):
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    steps = [c for c in rows[0] if c != rows[0].get("class") and c != "class"] or \
            [c for c in rows[0].keys()][1:]
    val = {"yes": 1.0, "sim": 1.0, "partial": w, "parcial": w,
           "no": 0.0, "não": 0.0, "nao": 0.0}
    per_class, per_step = {}, collections.defaultdict(list)
    for r in rows:
        c = r["class"]
        s = sum(val.get(r[e].strip().lower(), 0.0) for e in steps)
        per_class[c] = s / len(steps)
        for e in steps:
            per_step[e].append(val.get(r[e].strip().lower(), 0.0))
    print(f"partial weight = {w}")
    for c, v in sorted(per_class.items(), key=lambda x: -x[1]):
        print(f"  {c:45s} ICE = {v:.3f}")
    print("  per step:")
    for e in steps:
        print(f"    {e:40s} ICE = {sum(per_step[e])/len(per_step[e]):.3f}")

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "coverage_matrix.csv"
    w = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    ice(path, w)
