# post-hoc diagnostics for analysis_AB (not registered; nothing changes a verdict)
import sys, json, statistics, importlib.util
from collections import Counter, defaultdict
spec = importlib.util.spec_from_file_location("aba", "experiments/ST27_final_pipeline/ab_analyze.py")
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
FEA = A.FEA; med = statistics.median
FER, M = FEA.fe_rows(FEA.RES), FEA.cohort()
Cr, _ = A.rows("c"); B, _ = A.rows("b")
sub = json.loads((A.HERE / "ab_subset.json").read_text())["cells"]

def parts(r, var):
    """D5 per position as in the method; at the raw-max position return (score, gain at k* on ho, median other gains on ho, pos)."""
    sk, hk = A.VARS[var]; best = None
    for d in r["positions"]:
        bs = None
        for s, v in r["per"].items():
            x = v.get(d)
            if not x or x.get("skipped") or x.get(sk) is None: continue
            C, Aa, gs, gh = x["C"], x["A"], x[sk], x[hk]
            k = max(C, key=lambda c: gs[Aa.index(c)])
            c = gs[Aa.index(k)] - med([gs[i] for i, j in enumerate(Aa) if j != k])
            if bs is None or c > bs[0]:
                g = gh[Aa.index(k)]; o = med([gh[i] for i, j in enumerate(Aa) if j != k])
                bs = (c, g - o, g, o, d)
        if bs and (best is None or bs[1] > best[0]):
            best = (bs[1], bs[2], bs[3], bs[4])
    return best

for cname, cs in sub.items():
    print("==", cname)
    for var in ("PI64", "U64", "NF500", "U500"):
        for grp in ("qcb", "bank"):
            P = [parts(Cr[k], var) for k in cs[grp]]
            print(f"  {var:5s} {grp:4s} score med {med(p[0] for p in P):.3f}  gain(k*) med {med(p[1] for p in P):.3f}  "
                  f"other-median med {med(p[2] for p in P):.3f}  winning pos {dict(Counter(p[3] for p in P))}")
    # QCB family table for PI64 / U64 / NF500 alarm
    fam = defaultdict(list)
    for var in ("PI64", "NF500", "U500"):
        bank = [A.scores_c(Cr[k], var)[0] for k in cs["bank"]]
        for k in cs["qcb"]:
            fam[(A.fam_base(M[k]), var)].append(A.p1(bank, A.scores_c(Cr[k], var)[0]) <= .05)
    print("  alarms by family:", {f"{f}/{v}": f"{sum(x)}/{len(x)}" for (f, v), x in sorted(fam.items())})

# controls: b1 alarm vs ours alarm (32x32, per cell bank 100)
cells = defaultdict(lambda: defaultdict(list))
for k, r in B.items():
    m = M[k]; cells[(m["dataset"], m["arch"])][FEA.group(m)].append(k)
both = Counter()
for c, G in cells.items():
    ours = {k: FEA.rawmax(FEA.sub(FEA.pos_scores(FER[k]), c[1]))[0] for g in G for k in G[g] if k in FER}
    bo = [ours[k] for k in G["bank"]]; b1b = [B[k]["b1"] for k in G["bank"]]
    for g in ("control", "qcb", "qat", "heldout"):
        for k in G[g]:
            a_o = A.p1(bo, ours.get(k)) <= .05; a_b = A.p1(b1b, B[k]["b1"]) <= .05
            both[(g, a_o, a_b)] += 1
for g in ("control", "qat", "heldout", "qcb"):
    print(g, {f"ours{int(o)}_b1{int(b)}": both[(g, o, b)] for o in (True, False) for b in (True, False)})
