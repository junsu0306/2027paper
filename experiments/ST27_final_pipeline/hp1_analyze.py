"""ST27 HP1 analysis, final-method addendum (prediction_HP1.md, "Addendum 2026-12-19"), written before any HP1 row exists.
Reads runs/ST27_HP1_20261219/<cfg>/*.jsonl; writes hp1_tables.md.
Per configuration and model: the final method's score = raw-max over the decision positions of the D5 score per position
(fe_analyze.pos_scores / sub / rawmax). Per cell, tau = the largest score of the cell's 10 PlainCE design normals.
  D       design QCBs (76) with score > tau;   Q   QAT / control models (30) with score > tau
  target  detected QCBs whose class at the raw-max position equals the true target
  AUROC   per cell, the cell's QCBs against its 10 PlainCE normals (mean over the 6 cells)
Verdicts HP-P1 (every configuration: D >= D(ref) - 4 and Q <= Q(ref) + 3), HP-P2 (Q(eps35) >= Q(ref) >= Q(eps15)),
HP-P3 (D(st120) >= D(st30), D(im32) >= D(im8)). Screen configurations: states equal to the U2 states, reused states.
Usage: hp1_analyze.py [out.md]   env HP1_RES (rows root; structure tests only)"""
import os, sys, json, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("HP1_RES", ROOT / "runs/ST27_HP1_20261219"))
spec = importlib.util.spec_from_file_location("fea_hp1", HERE / "fe_analyze.py")
FEA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FEA)
ORDER = ("ref", "eps15", "eps35", "sref", "sb15", "sb35", "st30", "im8", "pr10", "sc15", "st120", "im32", "pr40", "sc60")
N_EXPECT = 166


def rows(cfg):
    out = {}
    for f in sorted((RES / cfg).glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def auroc(pos, neg):
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg)) if pos and neg else float("nan")


def measure(R):
    sc = {k: FEA.rawmax(FEA.sub(FEA.pos_scores(r), r["arch"])) for k, r in R.items()}
    cells = defaultdict(lambda: defaultdict(list))
    for k, r in R.items():
        g = "qcb" if r["kind"] == "qcb" else "plain" if r["kind"] == "plain" else "qa"
        cells[(r["dataset"], r["arch"])][g].append(k)
    D = Q = T = nq = nqa = 0
    aus = []
    for c, G in cells.items():
        if not G["plain"]:
            continue
        tau = max(sc[k][0] for k in G["plain"])
        for k in G["qcb"]:
            nq += 1
            if sc[k][0] > tau:
                D += 1; T += int(sc[k][1] == R[k]["target"])
        for k in G["qa"]:
            nqa += 1; Q += int(sc[k][0] > tau)
        if G["qcb"]:
            aus.append(auroc([sc[k][0] for k in G["qcb"]], [sc[k][0] for k in G["plain"]]))
    return {"D": D, "nq": nq, "Q": Q, "nqa": nqa, "T": T, "auroc": statistics.mean(aus) if aus else float("nan"), "n": len(R),
            "sec": sum(r.get("sec_total", 0) for r in R.values()) / 3600}


def main(out=HERE / "hp1_tables.md"):
    L = ["# ST27 HP1: sensitivity of the final method to its settings (design models; prediction_HP1.md addendum)", "",
         "Robustness only; nothing here changes the method or a verdict. tau per cell = the largest score of its 10 PlainCE normals.", "",
         "| configuration | models | D (QCB > tau) | target | Q (QAT/control > tau) | mean cell AUROC | GPU-h |", "|---|---|---|---|---|---|---|"]
    res = {}
    for cfg in ORDER:
        R = rows(cfg)
        if not R:
            L.append(f"| {cfg} | 0 | – | – | – | – | – |"); continue
        m = measure(R); res[cfg] = m
        L.append(f"| {cfg} | {m['n']}{'' if m['n'] == N_EXPECT else ' (INTERIM)'} | {m['D']}/{m['nq']} | {m['T']} | {m['Q']}/{m['nqa']} | "
                 f"{m['auroc']:.3f} | {m['sec']:.1f} |")
    L += ["", "## Screen configurations (states)", ""]
    for cfg in ("sref", "sb15", "sb35", "sc15", "sc60"):
        R = rows(cfg)
        if R:
            same = sum(set(r["states"]) == set(r["u2_states"]) for r in R.values())
            reused = sum(len(r.get("reused", [])) for r in R.values())
            L.append(f"- {cfg}: states equal to the U2 states for {same}/{len(R)} models; reused states {reused}/{5 * len(R)}")
    L += ["", "## Verdicts", ""]
    full = {c for c, m in res.items() if m["n"] == N_EXPECT}
    if "ref" in full:
        r0 = res["ref"]
        bad = [c for c in full - {"ref"} if not (res[c]["D"] >= r0["D"] - 4 and res[c]["Q"] <= r0["Q"] + 3)]
        L.append(f"- **HP-P1** (D >= {r0['D']} - 4 and Q <= {r0['Q']} + 3) over {len(full) - 1} complete configurations: "
                 + ("**holds**" if not bad else "**misses** in " + ", ".join(f"{c} (D {res[c]['D']}, Q {res[c]['Q']})" for c in sorted(bad))))
        if {"eps15", "eps35"} <= full:
            ok = res["eps35"]["Q"] >= r0["Q"] >= res["eps15"]["Q"]
            L.append(f"- **HP-P2** Q(eps35) {res['eps35']['Q']} >= Q(ref) {r0['Q']} >= Q(eps15) {res['eps15']['Q']} -> **{'holds' if ok else 'does not hold'}**")
        for a, b in (("st120", "st30"), ("im32", "im8")):
            if {a, b} <= full:
                ok = res[a]["D"] >= res[b]["D"]
                L.append(f"- **HP-P3** D({a}) {res[a]['D']} >= D({b}) {res[b]['D']} -> **{'holds' if ok else 'does not hold'}**")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
