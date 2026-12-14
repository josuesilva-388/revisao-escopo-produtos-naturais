# -*- coding: utf-8 -*-
"""P5: agreement between three runs of the screening.
   Screening is deterministic (screening.py: explicit per-DOI rules).
   Runs the logic 3x and compares the resulting (eligible + block) set.
"""
import csv, hashlib, importlib.util, io, contextlib, sys

SRC = r"data/processed/corpus_164_decisions.csv"
SCREENING = r"src/agents/screening.py"

def run():
    # reimplements the screening.py logic without writing the CSV
    ns = {}
    code = open(SCREENING, encoding="utf-8").read()
    # extracts EXCLUDE and MOVE by executing up to the csv.reader line
    head = code.split("rows = list")[0]
    exec(head, ns)
    EXCLUDE, MOVE = ns["EXCLUDE"], ns["MOVE"]
    rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
    out = []
    for r in rows:
        doi = r["doi"].strip().lower()
        e = "no" if doi in EXCLUDE else "yes"
        t = MOVE.get(doi, r["block"])
        out.append((doi, e, t))
    return out

res = [run() for _ in range(3)]
h = [hashlib.sha256(repr(r).encode()).hexdigest()[:16] for r in res]
print("hash run1:", h[0])
print("hash run2:", h[1])
print("hash run3:", h[2])
identical = res[0] == res[1] == res[2]
n = len(res[0])
agr = sum(1 for i in range(n) if res[0][i] == res[1][i] == res[2][i])
print(f"\nagreement: {agr}/{n} records = {100*agr/n:.1f}%")
print("three identical runs:", identical)
