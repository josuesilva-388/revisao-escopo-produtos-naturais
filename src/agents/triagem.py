# -*- coding: utf-8 -*-
"""Re-triagem do corpus V1 (12/12/2026).
   Marca cada registro de referencias_v1_verificadas.csv como elegivel=sim/nao
   + motivo_exclusao, e corrige tema de registros on-topic mal alocados.
   Critérios: título (e revista) — mantém produtos naturais e scaffolds naturais
   (inclui derivados de scaffold natural como chalcona/naftoquinona sintética);
   exclui materiais sintéticos, fármaco, fotovoltaico, dispositivo, duplicata.
"""
import csv, collections

SRC = r"03_DADOS\referencias_v1_verificadas.csv"

# ---- exclusões: doi -> motivo ----
EXCLUIR = {
    # bloco NLO natural — sem sinal de produto natural
    "10.1016/j.matchemphys.2017.01.087": "fora de escopo — material sintético",
    "10.1007/s12596-022-00834-y":       "fora de escopo — corante sintético",
    "10.1016/j.ijleo.2015.01.001":      "fora de escopo — corante sintético",
    "10.1016/j.optmat.2018.03.030":     "fora de escopo — nanomaterial sintético",
    "10.1016/j.optmat.2020.110714":     "fora de escopo — material sintético",
    "10.1016/j.ijleo.2015.08.144":      "fora de escopo — corante sintético",
    "10.1142/s0218863599000217":        "fora de escopo — cristal líquido",
    "10.1063/1.4818807":                "fora de escopo — resposta NLO em sólidos",
    "10.1016/j.tsf.2019.06.015":        "fora de escopo — nanomaterial sintético",
    "10.1016/j.optmat.2022.112280":     "fora de escopo — material sintético",
    "10.1016/j.cplett.2023.140769":     "fora de escopo — nanomaterial sintético",
    "10.1007/s12034-024-03143-1":       "fora de escopo — corante sintético",
    "10.1142/s0218863598000089":        "fora de escopo — dispositivo/fibra",
    "10.1142/s021886351650003x":        "fora de escopo — dispositivo lógico",
    "10.1002/cptc.202300088":           "fora de escopo — corante sintético",
    "10.1016/j.optmat.2018.03.046":     "fora de escopo — material inorgânico",
    "10.1142/s0218863504001803":        "fora de escopo — dispositivo óptico",
    "10.1142/s0218199194000250":        "fora de escopo — interface de polímero",
    "10.1515/nleng-2022-0234":          "fora de escopo — fora do tema",
    "10.1016/j.optmat.2025.117824":     "fora de escopo — material inorgânico",
    "10.3390/math13081354":             "fora de escopo — modelo sem molécula-alvo",
    "10.1007/s11082-023-04899-2":       "fora de escopo — material inorgânico",
    "10.1142/s0218863513500033":        "fora de escopo — dispositivo óptico",
    "10.1142/s021886350600327x":        "fora de escopo — corante sintético em cristal líquido",
    "10.63680/ijsate1025015.016":       "fora de escopo — molécula sintética simples",
    "10.17756/nwj.2023-s5-044":         "fora de escopo — cristal líquido",
    "10.1007/s11082-026-09196-2":       "fora de escopo — material inorgânico",
    "10.3788/lpb.2026.s1004":           "fora de escopo — material/dielétrico",
    # bloco NLO natural — sinal natural mas off-topic
    "10.1002/cbdv.200590009":           "fora de escopo — farmacologia",
    "10.1055/s-2006-959504":            "fora de escopo — farmacologia",
    "10.1080/13543776.2017.1339792":    "fora de escopo — farmacologia/patentes",
    "10.2174/1874848100902010042":      "fora de escopo — farmacologia",
    "10.1016/j.optmat.2016.07.041":     "fora de escopo — sensibilizante fotovoltaico",
    # registros secundários ChemInform (resumos indexados — duplicam o primário)
    "10.1002/chin.199943174":           "registro secundário (ChemInform) — duplicata",
    "10.1002/chin.199537211":           "registro secundário (ChemInform) — duplicata",
    "10.1002/chin.200126218":           "registro secundário (ChemInform)",
    "10.1002/chin.199328041":           "registro secundário (ChemInform) — duplicata",
    "10.1002/chin.199428276":           "registro secundário (ChemInform) — duplicata",
    "10.1002/chin.201232214":           "registro secundário (ChemInform)",
    # bloco fundamentos EO
    "10.1016/j.chemphys.2011.09.008":   "artigo retirado (WITHDRAWN)",
    "10.1002/chin.199346029":           "registro secundário (ChemInform)",
    "10.1557/proc-708-bb4.1":           "anais — mesmo trabalho do artigo de periódico (Dalton, 2003)",
    # bloco aplicacao — sondas fluorescentes (não são absorvedores/limitadores)
    "10.1021/acs.joc.7b00939":          "fora de escopo — sonda fluorescente",
    "10.1016/j.microc.2023.108912":     "fora de escopo — sonda fluorescente",
    "10.3390/s23010471":                "fora de escopo — quimiossensor",
}

# ---- registros on-topic alocados no bloco errado: doi -> tema correto ----
MOVER = {
    "10.1016/0379-6779(94)02997-d": "metodo",     # DFT de hiperpolarizabilidades (método)
    "10.3788/col201311.041902":     "aplicacao",  # limitador óptico orgânico
    "10.1142/s0218863523500352":    "aplicacao",  # ftalocianina (limitador)
    "10.3724/sp.j.1105.2009.01175": "aplicacao",  # ftalocianina (limitador)
}

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
for r in rows:
    doi = r["doi"].strip().lower()
    if doi in EXCLUIR:
        r["elegivel"] = "não"
        r["motivo_exclusao"] = EXCLUIR[doi]
    else:
        r["elegivel"] = "sim"
        r["motivo_exclusao"] = ""
    if doi in MOVER:
        r["tema"] = MOVER[doi]

campos = list(rows[0].keys())
with open(SRC, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=campos)
    w.writeheader(); w.writerows(rows)

el = [r for r in rows if r["elegivel"] == "sim"]
ex = [r for r in rows if r["elegivel"] == "não"]
print(f"elegíveis: {len(el)} | excluídos: {len(ex)} | total: {len(rows)}\n")
print("elegíveis por bloco:")
for k, v in collections.Counter(r["tema"] for r in el).most_common():
    print(f"  {k}: {v}")
print("\nexcluídos por motivo:")
for k, v in collections.Counter(r["motivo_exclusao"].split(" — ")[0] for r in ex).most_common():
    print(f"  {k}: {v}")
rec = sum(1 for r in el if r["ano"].isdigit() and int(r["ano"]) >= 2020)
rec_nat = sum(1 for r in el if r["tema"] == "NLO natural" and r["ano"].isdigit() and int(r["ano"]) >= 2020)
print(f"\nelegíveis >= 2020: {rec} | NLO natural >= 2020: {rec_nat}")
