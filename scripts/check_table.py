#!/usr/bin/env python3
"""Check that data/predictions_2027.csv repeats the table of the sealed record exactly (columns 1 to 3)."""
import csv, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
md = (root / "docs" / "BHD_2027_predictions_record.md").read_text(encoding="utf-8")
start = md.index("| Question | Method | Fixed guess (control) |")
table = []
for line in md[start:].splitlines()[2:]:
    if not line.startswith("|"):
        break
    cells = [c.strip() for c in line.strip("|").split("|")]
    table.append(cells)
rows = list(csv.reader(open(root / "data" / "predictions_2027.csv", encoding="utf-8")))[1:]
norm = lambda s: s.replace(",", "")
bad = 0
for t, r in zip(table, rows):
    ok = [norm(t[0]), norm(t[1]), norm(t[2])] == [norm(r[0]), norm(r[1]), norm(r[2])]
    bad += not ok
    print(("OK   " if ok else "FAIL ") + t[0])
if len(table) != len(rows):
    print(f"FAIL row count: record {len(table)}, csv {len(rows)}")
    bad += 1
sys.exit(1 if bad else 0)
