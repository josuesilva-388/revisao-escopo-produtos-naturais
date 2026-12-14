# -*- coding: utf-8 -*-
"""Real audit of the corpus DOIs (pending item P3):
- resolves each DOI on the CrossRef API
- checks title/journal/year against the CSV
- counts presence of abstract
- detects retraction (update-to / retracted)
Output: corpus_audit.txt report and audit_flag.csv with divergences.
"""
import urllib.request, urllib.parse, json, csv, time, io, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
SRC = r"data/processed/corpus_164_decisions.csv"
HDR = {"User-Agent": "corpus-audit/1.0 (mailto:research@example.com)"}

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
resolved = failures = with_abstract = retract = diverg = 0
flags = []
for i, r in enumerate(rows):
    doi = r["doi"].strip().lower()
    try:
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
        req = urllib.request.Request(url, headers=HDR)
        w = json.loads(urllib.request.urlopen(req, timeout=25).read())["message"]
        resolved += 1
        if w.get("abstract"):
            with_abstract += 1
        rels = w.get("relation", {})
        if any("retract" in k.lower() for k in rels) or \
           any("retract" in (u.get("relation-type") or "").lower() for u in w.get("update-to", [])):
            retract += 1
            flags.append((doi, "RETRACTED", ""))
        tit_api = (w.get("title") or [""])[0].lower()
        tit_csv = r["title"].lower()
        if tit_api[:40] != tit_csv[:40]:
            diverg += 1
            flags.append((doi, "title differs", f"{tit_csv[:60]} <> {tit_api[:60]}"))
        rev_api = (w.get("container-title") or [""])[0].lower()
        if rev_api[:30] != r["journal"].lower()[:30]:
            diverg += 1
            flags.append((doi, "journal differs", f"{r['journal'][:50]} <> {rev_api[:50]}"))
        yr_api = str(w.get("published", {}).get("date-parts", [[None]])[0][0])
        if yr_api != str(r["year"]):
            flags.append((doi, "year differs", f"{r['year']} <> {yr_api}"))
    except Exception as e:
        failures += 1
        flags.append((doi, "FAILURE", str(e)[:80]))
    if (i + 1) % 25 == 0:
        print(f"... {i+1}/{len(rows)}")
    time.sleep(0.35)

rep = f"""CORPUS AUDIT - {len(rows)} DOIs (run 14/12/2026)
DOIs resolved on CrossRef: {resolved} of {len(rows)}
Resolution failures: {failures}
Records with abstract available: {with_abstract} ({with_abstract/len(rows)*100:.0f}%)
Retracted records detected: {retract}
Title/journal divergences: {diverg}
Total flags: {len(flags)}
"""
print(rep)
with open(r"data/results/corpus_audit.txt", "w", encoding="utf-8") as f:
    f.write(rep + "\nFLAG DETAILS:\n")
    for d2, t, x in flags:
        f.write(f"  {d2} | {t} | {x}\n")
with open(r"data/results/audit_flag.csv", "w", newline="", encoding="utf-8-sig") as f:
    wcsv = csv.writer(f)
    wcsv.writerow(["doi", "type", "detail"])
    wcsv.writerows(flags)
