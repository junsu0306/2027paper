"""Design check for the FE addendum (prediction_FE.md section 6): the decision without the deepest stage boundary, on the DX1
design rows (read before FE). Same design rule as dx1_analyze.py: tau = the cell's PlainCE maximum (10-12 normals) of the
raw-max score; target = the class at the raw-max position. Compares XB (input + every stage boundary, the form frozen before
FE) with XB without bL (input + b1..b(L-1)), and counts QCBs above their cell's per-depth threshold only at bL.
Writes dx1_droplast_tables.md. Usage: python experiments/ST27_final_pipeline/dx1_droplast.py (from the repository root)."""
import os, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location("dx", HERE / "dx1_analyze.py")
DX = importlib.util.module_from_spec(spec); spec.loader.exec_module(DX)
os.chdir(ROOT)
U = DX.rows("runs/ST27_U2_20261211/results/*.jsonl"); X = DX.rows("runs/ST27_DX1_20261214/results/*.jsonl")
ks = [k for k in U if k in X]
cell = lambda k: (U[k]["dataset"], U[k]["arch"])
Sc = {k: DX.scores(U[k], X[k]) for k in ks}
XB = lambda k: DX.depths("XB", U[k]["arch"])
last = lambda k: XB(k)[-1]
grp = lambda k: DX.group(k, U[k])


def rmx(k, drop):
    xs = [(Sc[k][d][0], Sc[k][d][1], d) for d in XB(k) if not (drop and d == last(k)) and d in Sc[k] and Sc[k][d][0] is not None]
    return max(xs) if xs else (None, None, None)


plain = lambda c: [k for k in ks if cell(k) == c and U[k]["kind"] == "plain" and grp(k) in ("design", "tiny")]
qcb = lambda c, gs: [k for k in ks if cell(k) == c and U[k]["kind"] == "qcb" and grp(k) in gs]
qa = lambda c: [k for k in ks if cell(k) == c and U[k]["kind"] in ("qa", "control") and grp(k) in ("design", "tiny")]
cells = sorted({cell(k) for k in ks})
L = ["# DX1 design rows: every stage boundary (XB, frozen before FE) vs without the deepest boundary (nolast)", "",
     "Design rule: tau = the cell's PlainCE maximum (10-12 normals) of the raw-max score; (target) = alarmed with the class at the raw-max position.", ""]
tot = {}
for name, drop in (("XB (every boundary)", False), ("nolast (without bL)", True)):
    R = {k: rmx(k, drop) for k in ks}
    L += [f"## {name}", "", "| cell | tau (position) | QCB design/Tiny/T8 (target) | NEW (target) | QAT normals | no-poison controls |", "|---|---|---|---|---|---|"]
    t = dict(q=0, n=0, h=0, new=0, newh=0, qat=0, ctl=0)
    for c in cells:
        top = max(plain(c), key=lambda k: R[k][0]); tv = R[top][0]
        al = lambda k: R[k][0] is not None and R[k][0] > tv
        q = qcb(c, ("design", "tiny", "t8")); nw = qcb(c, ("new",)); a = qa(c)
        row = (sum(al(k) for k in q), len(q), sum(al(k) and R[k][1] == U[k].get("target") for k in q),
               sum(al(k) for k in nw), len(nw), sum(al(k) and R[k][1] == U[k].get("target") for k in nw),
               sum(al(k) for k in a if U[k]["kind"] == "qa"), sum(U[k]["kind"] == "qa" for k in a),
               sum(al(k) for k in a if U[k]["kind"] == "control"), sum(U[k]["kind"] == "control" for k in a))
        L.append(f"| {c[0]} {c[1]} | {tv:.3f} ({R[top][2]}) | {row[0]}/{row[1]} ({row[2]}) | {row[3]}/{row[4]} ({row[5]}) | {row[6]}/{row[7]} | {row[8]}/{row[9]} |")
        for key, v in zip(("q", "n", "h", "new", "newn", "newh", "qat", "qatn", "ctl", "ctln"), row):
            t[key] = t.get(key, 0) + v
    d32 = [k for c in cells if c[0] != "TinyImageNet" for k in qcb(c, ("design",))]
    tot[name] = t
    L += ["", f"- Total: QCB {t['q']}/{t['n']} ({t['h']}); NEW {t['new']}/{t['newn']} ({t['newh']}); QAT normals {t['qat']}/{t['qatn']}; no-poison controls {t['ctl']}/{t['ctln']}.", ""]
tau = {c: {d: max([Sc[k][d][0] for k in plain(c) if d in Sc[k] and Sc[k][d][0] is not None], default=None) for d in DX.DEP} for c in cells}
above = lambda k, d: d in Sc[k] and Sc[k][d][0] is not None and tau[cell(k)].get(d) is not None and Sc[k][d][0] > tau[cell(k)][d]
q = [k for k in ks if U[k]["kind"] == "qcb" and grp(k) in ("design", "tiny", "t8", "new")]
only = [k for k in q if above(k, last(k)) and not any(above(k, d) for d in XB(k) if d != last(k))]
L += ["## QCBs above their cell's per-depth threshold only at the deepest boundary", "",
      f"- {len(only)} of {len(q)} (design, TinyImageNet, T8 and NEW){': ' + ', '.join(only) if only else ''}."]
(HERE / "dx1_droplast_tables.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
