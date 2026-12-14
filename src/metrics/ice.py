# -*- coding: utf-8 -*-
"""Indice de Cobertura de Evidencia (ICE) a partir da matriz de cobertura.
   Le uma planilha CSV (classe x 7 etapas; valores sim/parcial/nao) e calcula
   ICE por classe e por etapa. Teste de sensibilidade: --peso 0.25|0.5|0.75.
"""
import csv, sys, collections

def ice(path, w=0.5):
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    etapas = [c for c in rows[0] if c != rows[0].get("classe") and c != "classe"] or \
             [c for c in rows[0].keys()][1:]
    val = {"sim": 1.0, "parcial": w, "não": 0.0, "nao": 0.0}
    por_classe, por_etapa = {}, collections.defaultdict(list)
    for r in rows:
        c = r["classe"]
        s = sum(val.get(r[e].strip().lower(), 0.0) for e in etapas)
        por_classe[c] = s / len(etapas)
        for e in etapas:
            por_etapa[e].append(val.get(r[e].strip().lower(), 0.0))
    print(f"peso parcial = {w}")
    for c, v in sorted(por_classe.items(), key=lambda x: -x[1]):
        print(f"  {c:45s} ICE = {v:.3f}")
    print("  por etapa:")
    for e in etapas:
        print(f"    {e:40s} ICE = {sum(por_etapa[e])/len(por_etapa[e]):.3f}")

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "matriz_cobertura.csv"
    w = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
    ice(path, w)
