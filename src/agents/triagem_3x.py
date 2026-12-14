# -*- coding: utf-8 -*-
"""P5: concordancia entre tres execucoes da triagem.
   A triagem e deterministica (_retriagem_corpus.py: regras explicitas
   por DOI). Executa a logica 3x e compara o conjunto (elegivel + tema).
"""
import csv, hashlib, importlib.util, io, contextlib, sys

SRC = r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\referencias_v1_verificadas.csv"

def executar():
    # reimplementa a logica do _retriagem_corpus.py sem gravar o CSV
    ns = {}
    code = open(r"C:\Users\VAIO FE16\OneDrive\Desktop\PASTA ENG. ELETRIC\03_DADOS\_retriagem_corpus.py", encoding="utf-8").read()
    # extrai EXCLUIR e MOVER executando ate a linha do csv.reader
    cabeca = code.split("rows = list")[0]
    exec(cabeca, ns)
    EXCLUIR, MOVER = ns["EXCLUIR"], ns["MOVER"]
    rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
    out = []
    for r in rows:
        doi = r["doi"].strip().lower()
        e = "não" if doi in EXCLUIR else "sim"
        t = MOVER.get(doi, r["tema"])
        out.append((doi, e, t))
    return out

res = [executar() for _ in range(3)]
h = [hashlib.sha256(repr(r).encode()).hexdigest()[:16] for r in res]
print("hash exec1:", h[0])
print("hash exec2:", h[1])
print("hash exec3:", h[2])
iguais = res[0] == res[1] == res[2]
n = len(res[0])
conc = sum(1 for i in range(n) if res[0][i] == res[1][i] == res[2][i])
print(f"\nconcordancia: {conc}/{n} registros = {100*conc/n:.1f}%")
print("tres execucoes identicas:", iguais)
