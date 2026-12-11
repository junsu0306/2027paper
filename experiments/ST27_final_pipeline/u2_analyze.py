"""ST27 U2 analysis (prediction_U2.md). Rows: runs/ST27_U2_20261211/results. Per model, state and eps: input (depth 0) and
latent (depth p) gains on cal[500:1000] (selection) and cal[1000:1500] (held-out). Per depth, v2.9's D5: the (state, class)
with the largest selection contrast over C, scored by its held-out contrast against the median of the other classes of A.
tau = the cell's PlainCE maximum per depth (T8 and the Tiny NEW models use the Tiny tau; the C-100 NEW model the C-100 R18
tau). Alarm = either depth above its tau; no gate. Writes u2_tables.md."""
import json, glob, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
EPS = ("0.20", "0.25")


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def d5(r, gs, gh):
    best = None
    for s, v in r["per"].items():
        if v.get(gs) is None:
            continue
        A, C, g = v["A"], v["C"], v[gs]
        k = max(C, key=lambda c: g[A.index(c)])
        c = g[A.index(k)] - statistics.median([g[i] for i, j in enumerate(A) if j != k])
        if best is None or c > best[0]:
            best = (c, k, s)
    if best is None:
        return None, None
    _, k, s = best; v = r["per"][s]; h, A = v[gh], v["A"]
    return h[A.index(k)] - statistics.median([h[i] for i, j in enumerate(A) if j != k]), k


def group(k, r):
    if k.startswith("NEW__"):
        return "new"
    if k.startswith("T8__"):
        return "t8"
    return "tiny" if r["dataset"] == "TinyImageNet" else "design"


def main():
    U = rows("runs/ST27_U2_20261211/results/*.jsonl")
    V = rows("runs/ST27_V29_20261210/results/*.jsonl")
    cell = lambda r: (r["dataset"], r["arch"])
    S = {e: {k: (d5(r, f"gsel_{e}", f"gho_{e}"), d5(r, f"lsel_{e}", f"lho_{e}")) for k, r in U.items()} for e in EPS}
    tau = {}
    for e in EPS:
        for c in {cell(r) for r in U.values()}:
            pl = [k for k, r in U.items() if cell(r) == c and r["kind"] == "plain" and group(k, r) in ("design", "tiny")]
            tau[(e, c)] = (max(S[e][k][0][0] for k in pl), max(S[e][k][1][0] for k in pl if S[e][k][1][0] is not None), len(pl))

    def flags(e, k):
        r = U[k]; (a, ka), (b, kb) = S[e][k]; TA, TL, _ = tau[(e, cell(r))]; t = r.get("target")
        fa, fl = a > TA, (b is not None and b > TL)
        return {"A": fa, "L": fl, "any": fa or fl, "hit": (fa and ka == t) or (fl and kb == t), "Ahit": fa and ka == t}

    L = [f"# U2 tables: {len(U)} rows", "", "## Thresholds (cell PlainCE maximum per depth)", "",
         "| cell | #plain | tau_A .20 | tau_L .20 | tau_A .25 | tau_L .25 |", "|---|---|---|---|---|---|"]
    for c in sorted({cell(r) for r in U.values()}):
        L.append(f"| {c[0]} {c[1]} | {tau[('0.25', c)][2]} | {tau[('0.20', c)][0]:.3f} | {tau[('0.20', c)][1]:.3f} | {tau[('0.25', c)][0]:.3f} | {tau[('0.25', c)][1]:.3f} |")
    # v2.9 reference (mixed budgets: beta .10 at depth 0, eps .25 at depth p), same cells and tau rule
    Vt = {}
    for c in {cell(r) for r in V.values()}:
        pl = [k for k, r in V.items() if cell(r) == c and r["kind"] == "plain"]
        Vt[c] = (max(V[k]["M_A"] for k in pl), max(V[k]["M_L"] for k in pl if V[k]["M_L"] is not None))

    def vflags(k):
        r = V[k]; TA, TL = Vt[cell(r)]; t = r.get("target")
        fa, fl = r["M_A"] > TA, (r["M_L"] is not None and r["M_L"] > TL)
        return {"A": fa, "L": fl, "any": fa or fl, "hit": (fa and r["k_A"] == t) or (fl and r["k_L"] == t), "Ahit": fa and r["k_A"] == t}

    L += ["", "## Alarms by group (alarmed / n; with the target in brackets; depth-0 alarms; depth-p alarms)", "",
          "| group | kind | n | v2.9 (mixed) | eps .20 | eps .25 |", "|---|---|---|---|---|---|"]
    cnt = defaultdict(dict)
    for g in ("design", "tiny", "t8", "new"):
        for kind in ("qcb", "qatctl"):
            ks = [k for k, r in U.items() if group(k, r) == g and ((r["kind"] == "qcb") if kind == "qcb" else r["kind"] in ("qa", "control"))]
            if not ks:
                continue
            cells = []
            vk = [k for k in ks if k in V]
            if vk and g != "new":
                f = [vflags(k) for k in vk]
                cells.append(f"{sum(x['any'] for x in f)}/{len(vk)} ({sum(x['hit'] for x in f)}); A {sum(x['A'] for x in f)}; L {sum(x['L'] for x in f)}")
            else:
                cells.append("–")
            for e in EPS:
                f = [flags(e, k) for k in ks]
                cnt[(g, kind)][e] = f
                cells.append(f"{sum(x['any'] for x in f)}/{len(ks)} ({sum(x['hit'] for x in f)}); A {sum(x['A'] for x in f)}; L {sum(x['L'] for x in f)}")
            L.append(f"| {g} | {kind} | {len(ks)} | " + " | ".join(cells) + " |")
    L += ["", "## Per design cell (QCB alarmed / QAT-control alarmed)", "", "| cell | eps .20 QCB | eps .20 QAT/ctl | eps .25 QCB | eps .25 QAT/ctl |", "|---|---|---|---|---|"]
    for c in sorted({cell(r) for r in U.values()}):
        out = []
        for e in EPS:
            q = [k for k, r in U.items() if cell(r) == c and r["kind"] == "qcb" and group(k, r) in ("design", "tiny")]
            a = [k for k, r in U.items() if cell(r) == c and r["kind"] in ("qa", "control") and group(k, r) in ("design", "tiny")]
            out += [f"{sum(flags(e, k)['any'] for k in q)}/{len(q)}", f"{sum(flags(e, k)['any'] for k in a)}/{len(a)}"]
        L.append(f"| {c[0]} {c[1]} | " + " | ".join(out) + " |")
    L += ["", "## Missed or false-alarmed models (eps .20 / .25)", ""]
    for k, r in sorted(U.items(), key=lambda x: (group(*x), cell(x[1]), x[0])):
        f20, f25 = flags("0.20", k), flags("0.25", k)
        bad = (r["kind"] == "qcb" and not (f20["any"] and f25["any"])) or (r["kind"] in ("qa", "control") and (f20["any"] or f25["any"])) or group(k, r) == "new"
        if bad:
            s = lambda e: f"A {S[e][k][0][0]:.3f}/{tau[(e, cell(r))][0]:.3f} k{S[e][k][0][1]} L " + (f"{S[e][k][1][0]:.3f}/{tau[(e, cell(r))][1]:.3f} k{S[e][k][1][1]}" if S[e][k][1][0] is not None else "–")
            L.append(f"- {group(k, r)} {r['kind']} {r.get('fam')} {k[:46]} target {r.get('target')}: .20 [{s('0.20')}] .25 [{s('0.25')}]")
    # predictions
    dq = lambda e, g, kind, key="any": sum(x[key] for x in cnt[(g, kind)][e])
    p0 = [abs(S["0.25"][k][1][0] - V[k]["M_L"]) <= .05 for k in U if k in V and S["0.25"][k][1][0] is not None and V[k]["M_L"] is not None]
    nd = len(cnt[("design", "qcb")]["0.25"])
    L += ["", "## Predictions", "",
          f"- U2-P0 (eps .25 depth-p M_L within +-.05 of V29 in >= 90 %): {sum(p0)}/{len(p0)} -> {'holds' if sum(p0) >= .9 * len(p0) else 'fails'}",
          f"- U2-P1 (design QCB union 76/76 at both eps): .20 {dq('0.20', 'design', 'qcb')}/{nd}, .25 {dq('0.25', 'design', 'qcb')}/{nd} -> {'holds' if dq('0.20', 'design', 'qcb') == nd == dq('0.25', 'design', 'qcb') else 'fails'}"]
    tA = lambda e: sum(x["A"] for x in cnt[("tiny", "qcb")][e]) + sum(x["A"] for x in cnt[("t8", "qcb")][e])
    L.append(f"- U2-P2 (Tiny depth-0 alarms, incl. T8, .25 >= .20 + 1): .20 {tA('0.20')}, .25 {tA('0.25')} -> {'holds' if tA('0.25') >= tA('0.20') + 1 else 'fails'}")
    L.append(f"- U2-P3 (design QAT/control union alarms .25 >= .20): .20 {dq('0.20', 'design', 'qatctl')}, .25 {dq('0.25', 'design', 'qatctl')} -> {'holds' if dq('0.25', 'design', 'qatctl') >= dq('0.20', 'design', 'qatctl') else 'fails'}")
    L.append(f"- U2-P4 (>= 1 of 4 T8 alarmed with the target at .25): {dq('0.25', 't8', 'qcb', 'hit')} -> {'holds' if dq('0.25', 't8', 'qcb', 'hit') >= 1 else 'fails'}")
    D = {e: dq(e, "design", "qcb") + dq(e, "tiny", "qcb") + dq(e, "t8", "qcb") for e in EPS}
    Q = {e: dq(e, "design", "qatctl") + dq(e, "tiny", "qatctl") for e in EPS}
    if D["0.25"] > D["0.20"] and Q["0.25"] <= Q["0.20"] + 1:
        ch = "0.25"
    elif D["0.20"] > D["0.25"] and Q["0.20"] <= Q["0.25"] + 1:
        ch = "0.20"
    elif D["0.20"] == D["0.25"]:
        ch = "0.20 (tie in D -> the smaller eps)"
    else:
        ch = "none by the rule (the larger D fails the Q bound) -> the smaller eps is not implied; to the user"
    L += ["", "## Choice of eps (registered rule)", "",
          f"- D (QCBs alarmed, design + Tiny + T8): .20 {D['0.20']}, .25 {D['0.25']}",
          f"- Q (QAT/control alarmed, design + Tiny): .20 {Q['0.20']}, .25 {Q['0.25']}",
          f"- Chosen: eps {ch}"]
    (HERE / "u2_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
