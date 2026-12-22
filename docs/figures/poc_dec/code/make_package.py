"""Collect the match checks and aspect checks of the PoC figures into match_table.{md,csv}.
(Until 2026-12-22 it also zipped the folder; the user downloads the files one by one now, so there is no zip.)
Usage: python docs/figures/poc_dec/code/make_package.py"""
import csv, glob, json
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
rows, asp = [], []
for f in sorted(glob.glob(str(OUT / "checks" / "*.json"))):
    d = json.loads(Path(f).read_text())
    (asp.append(d) if f.endswith("_aspect.json") else rows.extend(d))
with open(OUT / "match_table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["figure", "item", "deck", "recomputed", "match"]); w.writeheader(); w.writerows(rows)
md = ["# Match table (spec 1.5): deck value vs value recomputed by the figure script", "",
      f"{len(rows)} checks, {sum(r['match'] != 'yes' for r in rows)} mismatches. Mismatches are reported, the figures are not bent to the deck.", "",
      "| figure | item | deck | recomputed | match |", "|---|---|---|---|---|"]
md += [f"| {r['figure']} | {r['item']} | {r['deck']} | {r['recomputed']} | {'**NO**' if r['match'] != 'yes' else 'yes'} |" for r in rows]
md += ["", "## Aspect vs slot (spec 1.1, ±3 %)", "", "| figure | PNG px | aspect | slot | deviation |", "|---|---|---|---|---|"]
md += [f"| {a['figure']} | {a['png_px'][0]}×{a['png_px'][1]} | {a['aspect']:.3f} | {a['slot_aspect']:.3f} | {a['deviation']:+.1%} |" for a in asp]
(OUT / "match_table.md").write_text("\n".join(md) + "\n")

print(f"match_table.md: checks {len(rows)}, mismatches {sum(r['match'] != 'yes' for r in rows)}")
