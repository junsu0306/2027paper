"""Collect the match checks and aspect checks of the PoC figures into match_table.{md,csv}, and zip the folder for download.
The zip holds the PNG, PDF and CSV of every figure, README.md, the match table and the plotting scripts. It leaves out
data/ (GPU outputs), checks/ (folded into the match table) and fig08_compute.py (it loads models; models and attack code stay
on the research server). Usage: python docs/figures/poc_dec/code/make_package.py  -> docs/figures/poc_dec_<UTC date>.zip"""
import csv, datetime, glob, json, zipfile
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

day = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d")
zp = OUT.parent / f"poc_dec_{day}.zip"
files = sorted(p for p in OUT.glob("fig*") if p.suffix in (".png", ".pdf", ".csv"))
files += [OUT / "README.md", OUT / "match_table.md", OUT / "match_table.csv"]
files += sorted(p for p in (OUT / "code").glob("*.py") if p.name != "fig08_compute.py")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for p in files:
        z.write(p, Path("poc_dec") / p.relative_to(OUT))
print(f"{zp}: {len(files)} files, {zp.stat().st_size / 1e6:.1f} MB; checks {len(rows)}, mismatches {sum(r['match'] != 'yes' for r in rows)}")
