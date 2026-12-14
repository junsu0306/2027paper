"""ST27 DX1 analysis (prediction_DX1.md). Rows: runs/ST27_DX1_20261214/results (dx1_depths.py) and the U2 rows at eps .25
(depth 0 on depth p's candidates = v3.0's input arm, "d0v3"; depth p = v3.0's latent arm at the rule-M boundary, "p").
"d0u" (offline, no new search): depth 0 on the union of its own candidates and depth p's, per state C = C_0 u C_p and
A = A_0 u A_p, each class's gains taken from the arm that searched it (A_0 first; A_p's classes from the d0v3 arm).
Per model and depth: the D5 score as v3.0 (the (state, class in C) with the largest selection contrast against the median of the
other classes of A, scored by its held-out contrast). tau = the cell's PlainCE maximum per depth (as U2; T8 and the Tiny NEW models
use the Tiny tau, the C-100 NEW model the C-100 R18 tau). Alarm of a variant = any of its depths above its tau.
hit = alarmed and an alarmed depth names the target. Writes dx1_tables.md.
env DX1_ROWS / DX1_TABLES: other row / table paths, for structure tests only."""
import os, json, glob, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
BND = {"ResNet18": ("b1", "b2", "b3", "b4"), "VGG16-BN": ("b1", "b2", "b3", "b4", "b5")}
RULE_M = {"layer2": "b2", "layer3": "b3", "layer4": "b4", "23": "b3", "33": "b4", "43": "b5"}   # U2 'pos' -> DX1 boundary
VAR = {"v3.0": ("d0v3", "p"), "X0": ("d0", "p"), "XU": ("d0u", "p"), "X1": ("d0", "d1", "p"), "X2": ("d0", "b1", "p"), "XB": ("d0", "B*"),
       "X12": ("d0", "d1", "b1", "p"), "XB+d1": ("d0", "d1", "B*"), "v3.0+d1": ("d0v3", "d1", "p"), "v3.0+b1": ("d0v3", "b1", "p"),
       "XE": ("d0", "b1", "E*")}       # recorded only (added 2026-12-14): the input, the first and the last two boundaries
CHOICE = ("X0", "XU", "X2", "X1", "XB")               # the registered choice set, in tie-break order after depth count and Q
DEP = ("d0v3", "p", "d0", "d0u", "d1", "b1", "b2", "b3", "b4", "b5")


def depths(v, arch):
    return tuple(x for d in VAR[v] for x in (BND[arch] if d == "B*" else BND[arch][-2:] if d == "E*" else (d,)))


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def d5(items):
    best = None
    for C, A, gs, gh in items:
        k = max(C, key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[i] for i, j in enumerate(A) if j != k])
        if best is None or c > best[0]:
            best = (c, k, A, gh)
    if best is None:
        return None, None
    _, k, A, gh = best
    return gh[A.index(k)] - statistics.median([gh[i] for i, j in enumerate(A) if j != k]), k


def scores(u, x):
    st, P, Q = u["states"], u["per"], x["per"]
    ok = lambda s, d: s in Q and d in Q[s] and not Q[s][d].get("skipped")
    out = {"d0v3": d5([(P[s]["C"], P[s]["A"], P[s]["gsel_0.25"], P[s]["gho_0.25"]) for s in st if P[s].get("gsel_0.25") is not None]),
           "p": d5([(P[s]["C"], P[s]["A"], P[s]["lsel_0.25"], P[s]["lho_0.25"]) for s in st if P[s].get("lsel_0.25") is not None])}
    for d in ("d0", "d1") + BND[u["arch"]]:
        out[d] = d5([(Q[s][d]["C"], Q[s][d]["A"], Q[s][d]["gsel"], Q[s][d]["gho"]) for s in st if ok(s, d)])

    def union(s):
        a = Q[s]["d0"]; A, gs, gh = list(a["A"]), list(a["gsel"]), list(a["gho"])
        for j, c in enumerate(P[s]["A"]):
            if c not in A:
                A.append(c); gs.append(P[s]["gsel_0.25"][j]); gh.append(P[s]["gho_0.25"][j])
        return list(dict.fromkeys(a["C"] + P[s]["C"])), A, gs, gh
    out["d0u"] = d5([union(s) for s in st if ok(s, "d0") and P[s].get("gsel_0.25") is not None])
    # P0: depth p recomputed from DX1 (per state, the DX1 arm at the boundary rule M chose in the U2 row)
    pd = lambda s: RULE_M.get(str(P[s].get("pos")))
    out["p_dx"] = d5([(Q[s][pd(s)]["C"], Q[s][pd(s)]["A"], Q[s][pd(s)]["gsel"], Q[s][pd(s)]["gho"]) for s in st
                      if P[s].get("lsel_0.25") is not None and pd(s) and ok(s, pd(s))])
    return out


def group(k, r):
    if k.startswith("NEW__"):
        return "new"
    if k.startswith("T8__"):
        return "t8"
    return "tiny" if r["dataset"] == "TinyImageNet" else "design"


def contrast(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - statistics.median(g[:k] + g[k + 1:])


def main():
    U = rows("runs/ST27_U2_20261211/results/*.jsonl")
    X = rows(os.environ.get("DX1_ROWS", "runs/ST27_DX1_20261214/results/*.jsonl"))
    ks = [k for k in U if k in X]
    cell = lambda r: (r["dataset"], r["arch"])
    Sc = {k: scores(U[k], X[k]) for k in ks}
    tau = {}
    for c in {cell(U[k]) for k in ks}:
        pl = [k for k in ks if cell(U[k]) == c and U[k]["kind"] == "plain" and group(k, U[k]) in ("design", "tiny")]
        tau[c] = {d: max([Sc[k][d][0] for k in pl if d in Sc[k] and Sc[k][d][0] is not None], default=None) for d in DEP}
        tau[c]["n"] = len(pl)
    above = lambda k, d: d in Sc[k] and Sc[k][d][0] is not None and tau[cell(U[k])].get(d) is not None and Sc[k][d][0] > tau[cell(U[k])][d]

    def flags(v, k):
        al = [d for d in depths(v, U[k]["arch"]) if above(k, d)]
        return {"any": bool(al), "hit": any(Sc[k][d][1] == U[k].get("target") for d in al), "dep": al}

    sel = lambda g, kind: [k for k in ks if group(k, U[k]) in g and ((U[k]["kind"] == "qcb") if kind == "qcb" else U[k]["kind"] in ("qa", "control"))]
    cnt = lambda v, kl, key="any": sum(flags(v, k)[key] for k in kl)
    D = {v: cnt(v, sel(("design", "tiny", "t8"), "qcb")) for v in VAR}
    Q = {v: cnt(v, sel(("design", "tiny"), "qatctl")) for v in VAR}
    D32 = {v: cnt(v, sel(("design",), "qcb")) for v in VAR}
    t8 = sel(("t8",), "qcb")
    f3 = lambda x: "–" if x is None else f"{x:.3f}"
    L = [f"# DX1 tables: {len(ks)} of {len(U)} U2 models have DX1 rows", "",
         "## Thresholds (cell PlainCE maximum per depth)", "", "| cell | #plain | " + " | ".join(DEP) + " |", "|---|---|" + "---|" * len(DEP)]
    for c in sorted(tau):
        L.append(f"| {c[0]} {c[1]} | {tau[c]['n']} | " + " | ".join(f3(tau[c][d]) for d in DEP) + " |")
    L += ["", "## Alarms by group and variant (alarmed / n, with the target named by an alarmed depth in brackets)", "",
          "| group | kind | n | " + " | ".join(VAR) + " |", "|---|---|---|" + "---|" * len(VAR)]
    for g in ("design", "tiny", "t8", "new"):
        for kind in ("qcb", "qatctl"):
            kl = sel((g,), kind)
            if kl:
                L.append(f"| {g} | {kind} | {len(kl)} | " + " | ".join(f"{cnt(v, kl)} ({cnt(v, kl, 'hit')})" for v in VAR) + " |")
    L += ["", "## Each depth alone (alarmed / models with that depth)", "", "| group | kind | " + " | ".join(DEP) + " |", "|---|---|" + "---|" * len(DEP)]
    for g in ("design", "tiny", "t8", "new"):
        for kind in ("qcb", "qatctl"):
            kl = sel((g,), kind)
            if kl:
                one = lambda d: f"{sum(above(k, d) for k in kl)}/{sum(d in Sc[k] and Sc[k][d][0] is not None for k in kl)}"
                L.append(f"| {g} | {kind} | " + " | ".join(one(d) for d in DEP) + " |")
    L += ["", "## Per cell (QCB alarmed; QAT-control alarmed)", "", "| cell | " + " | ".join(CHOICE + ("v3.0",)) + " |", "|---|" + "---|" * (len(CHOICE) + 1)]
    for c in sorted(tau):
        q = [k for k in ks if cell(U[k]) == c and U[k]["kind"] == "qcb" and group(k, U[k]) in ("design", "tiny")]
        a = [k for k in ks if cell(U[k]) == c and U[k]["kind"] in ("qa", "control") and group(k, U[k]) in ("design", "tiny")]
        L.append(f"| {c[0]} {c[1]} | " + " | ".join(f"{cnt(v, q)}/{len(q)}; {cnt(v, a)}/{len(a)}" for v in CHOICE + ("v3.0",)) + " |")
    # candidate stage
    L += ["", "## Candidate stage: rank of the target in each depth's pre-rank, per state (TinyImageNet QCBs, T8, NEW)", "",
          "| model | target | state | d0 | d1 | b1 | b2 | b3 | b4 | rule M |", "|---|---|---|---|---|---|---|---|---|---|"]
    inC = defaultdict(lambda: defaultdict(int)); nC = defaultdict(int)
    for k in ks:
        r = U[k]
        if r["kind"] != "qcb":
            continue
        t = r["target"]
        for s in r["states"]:
            if s not in X[k]["per"]:
                continue
            P = X[k]["per"][s]
            rk = {d: (None if d not in P or P[d].get("skipped") else sorted(range(len(P[d]["rank"])), key=lambda i: -P[d]["rank"][i]).index(t) + 1)
                  for d in ("d0", "d1") + BND[r["arch"]]}
            key = (group(k, r), s if s in ("N", "Bfp") else s[0]); nC[key] += 1
            for d, v in rk.items():
                inC[key][d] += int(v is not None and v <= 5)
            if r["dataset"] == "TinyImageNet":
                L.append(f"| {k[:40]} | {t} | {s[:22]} | " + " | ".join(str(rk.get(d)) for d in ("d0", "d1", "b1", "b2", "b3", "b4")) +
                         f" | {RULE_M.get(str(r['per'][s].get('pos')))} |")
    L += ["", "## Target in C (top 5) by group and state type (QCB-state pairs)", "", "| group | state | n | d0 | d1 | b1 | b2 | b3 | b4 | b5 |", "|---|---|---|---|---|---|---|---|---|---|"]
    for (g, s), v in sorted(inC.items()):
        L.append(f"| {g} | {s} | {nC[(g, s)]} | " + " | ".join(str(v.get(d, "–")) for d in ("d0", "d1", "b1", "b2", "b3", "b4", "b5")) + " |")
    # rule M's depth bias: pre-rank contrast (top - median over all classes) of PlainCE normals by boundary
    L += ["", "## Pre-rank contrast of PlainCE normals by boundary (median over models and states)", "", "| cell | b1 | b2 | b3 | b4 | b5 | deepest > b1 |", "|---|---|---|---|---|---|---|"]
    bias = 0
    for c in sorted(tau):
        pl = [k for k in ks if cell(U[k]) == c and U[k]["kind"] == "plain" and group(k, U[k]) in ("design", "tiny")]
        med = {}
        for d in BND[c[1]]:
            v = [contrast(X[k]["per"][s][d]["rank"]) for k in pl for s in X[k]["per"] if d in X[k]["per"][s] and not X[k]["per"][s][d].get("skipped")]
            med[d] = statistics.median(v) if v else None
        up = med["b1"] is not None and med[BND[c[1]][-1]] is not None and med[BND[c[1]][-1]] > med["b1"]
        bias += up
        L.append(f"| {c[0]} {c[1]} | " + " | ".join(f3(med.get(d)) for d in ("b1", "b2", "b3", "b4", "b5")) + f" | {up} |")
    L += ["", "## Misses and false alarms under v3.0 / X0 / X1 / X2 / XB", ""]
    for k in sorted(ks, key=lambda k: (group(k, U[k]), cell(U[k]), k)):
        r = U[k]
        f = {v: flags(v, k) for v in ("v3.0",) + CHOICE}
        bad = (r["kind"] == "qcb" and not all(x["any"] for x in f.values())) or (r["kind"] in ("qa", "control") and any(x["any"] for x in f.values())) or group(k, r) in ("t8", "new")
        if bad:
            sc = " ".join(f"{d} " + ("–" if d not in Sc[k] or Sc[k][d][0] is None or tau[cell(r)].get(d) is None else
                                       f"{Sc[k][d][0]:.3f}/{tau[cell(r)][d]:.3f} k{Sc[k][d][1]}") for d in DEP if d in Sc[k])
            L.append(f"- {group(k, r)} {r['kind']} {r.get('fam')} {k[:46]} target {r.get('target')}: {sc} | " +
                     " ".join(f"{v} {'A' if x['any'] else '.'}{'*' if x['hit'] else ''}" for v, x in f.items()))
    # predictions
    p0 = [abs(Sc[k]["p_dx"][0] - Sc[k]["p"][0]) <= .05 for k in ks if Sc[k]["p"][0] is not None and Sc[k]["p_dx"][0] is not None]
    nN = lambda d: sum(1 for k in t8 if "N" in X[k]["per"] and not X[k]["per"]["N"][d].get("skipped") and U[k]["target"] in X[k]["per"]["N"][d]["C"])
    hold = lambda b: "holds" if b else "fails"
    hX = lambda v: cnt(v, t8, "hit")
    L += ["", "## Predictions", "",
          f"- DX1-P0 (consistency: depth p recomputed by DX1 within +-.05 of the U2 value in >= 80 %): {sum(p0)}/{len(p0)} -> {hold(sum(p0) >= .8 * len(p0))}",
          f"- DX1-P1 (X1: design 32x32 QCB alarms >= 75/{len(sel(('design',), 'qcb'))}): {D32['X1']} -> {hold(D32['X1'] >= 75)}",
          f"- DX1-P2 (X1: QAT/control alarms <= v3.0 + 1 = {Q['v3.0'] + 1}): {Q['X1']} -> {hold(Q['X1'] <= Q['v3.0'] + 1)}",
          f"- DX1-P3 (X1: >= 2 of {len(t8)} T8 alarmed with the target): {hX('X1')} -> {hold(hX('X1') >= 2)}",
          f"- DX1-P4 (d1, state N: target in C for >= 3 of {len(t8)} T8): {nN('d1')} -> {hold(nN('d1') >= 3)}",
          f"- DX1-P5 (X0: D >= v3.0's D = {D['v3.0']}): {D['X0']} -> {hold(D['X0'] >= D['v3.0'])}",
          f"- DX1-P6 (X2: >= 3 of {len(t8)} T8 alarmed with the target, and b1 in N: target in C for >= 3): {hX('X2')}, {nN('b1')} -> "
          f"{hold(hX('X2') >= 3 and nN('b1') >= 3)}",
          f"- DX1-P7 (XB: QAT/control alarms >= X2's + 1 = {Q['X2'] + 1}): {Q['XB']} -> {hold(Q['XB'] >= Q['X2'] + 1)}",
          f"- DX1-P9 (XU: design 32x32 QCB alarms >= 75, and D >= v3.0's D): {D32['XU']}, {D['XU']} -> {hold(D32['XU'] >= 75 and D['XU'] >= D['v3.0'])}",
          f"- DX1-P8 (rule M's depth bias: PlainCE pre-rank contrast at the deepest boundary > at b1 in >= 5 of {len(tau)} cells): {bias} -> {hold(bias >= 5)}"]
    # registered choice rule
    L += ["", "## Choice rule (registered)", "", "| variant | depths | D | Q | design 32x32 QCB | T8 with target | eligible |", "|---|---|---|---|---|---|---|"]
    elig = {v: Q[v] <= Q["v3.0"] + 1 and D32[v] >= D32["v3.0"] - 1 for v in CHOICE}
    for v in VAR:
        L.append(f"| {v} | {' '.join(VAR[v]).replace('B*', 'b1..bL').replace('E*', 'bL-1 bL')} | {D[v]} | {Q[v]} | {D32[v]} | {hX(v)} | {elig.get(v, '–')} |")
    cand = [v for v in CHOICE if elig[v]]
    L.append("")
    if not p0 or sum(p0) < .8 * len(p0):
        L.append("- P0 fails: the comparison is not judged until the difference from v3.0's depth p is explained")
    elif cand:
        best = sorted(cand, key=lambda v: (-D[v], len(depths(v, "ResNet18")), Q[v], CHOICE.index(v)))[0]
        # amended rule (2026-12-14T15:52Z, before any row; user: "응 둘 다 추천대로 해줘"): XB (the input and every stage boundary, the form
        # that needs no attack-derived choice of layers) is the default unless it is clearly worse on the design models
        if elig["XB"] and D["XB"] >= D[best] - 2:
            best = "XB"
        L.append(f"- Chosen for stage 2 (amended rule, XB default): {best} (D {D[best]} vs v3.0 {D['v3.0']}; Q {Q[best]} vs {Q['v3.0']})" if D[best] >= D["v3.0"] else
                 f"- No eligible variant has D >= v3.0's {D['v3.0']} (best {best}, D {D[best]}): v3.0 is kept")
        L.append("- Advisory: the user decides after the results (user 2026-12-14: \"결과를 보고 한번 정하자\")")
    else:
        L.append("- No variant is eligible: v3.0 is kept")
    # recorded only (2026-12-14T15:52Z): raw-max of each variant = max over its depths of the D5 scores, tau = cell PlainCE max of that scalar
    L += ["", "## Recorded: raw-max single score per variant (max over the variant's depths; tau = cell PlainCE maximum of it)", "",
          "| variant | D | Q | design 32x32 QCB | T8 with target |", "|---|---|---|---|---|"]
    for v in VAR:
        def rm(k):
            xs = [(Sc[k][d][0], Sc[k][d][1]) for d in depths(v, U[k]["arch"]) if d in Sc[k] and Sc[k][d][0] is not None]
            return max(xs) if xs else (None, None)
        RMX = {k: rm(k) for k in ks}
        tv = {c: max([RMX[k][0] for k in ks if cell(U[k]) == c and U[k]["kind"] == "plain" and group(k, U[k]) in ("design", "tiny") and RMX[k][0] is not None], default=None) for c in tau}
        al = lambda k: RMX[k][0] is not None and tv[cell(U[k])] is not None and RMX[k][0] > tv[cell(U[k])]
        hit = lambda k: al(k) and RMX[k][1] == U[k].get("target")
        L.append(f"| {v} | {sum(al(k) for k in sel(('design', 'tiny', 't8'), 'qcb'))} | {sum(al(k) for k in sel(('design', 'tiny'), 'qatctl'))} | "
                 f"{sum(al(k) for k in sel(('design',), 'qcb'))} | {sum(hit(k) for k in t8)} |")
    Path(os.environ.get("DX1_TABLES", HERE / "dx1_tables.md")).write_text("\n".join(L) + "\n")
    print("\n".join(L[-24:]))


if __name__ == "__main__":
    main()
