"""ST27 AB analysis (prediction_AB.md), written before any AB row exists. Reads runs/ST27_AB_20261218/{b,c}/*.jsonl,
the FE rows and ab_subset.json; writes ab_tables.md.
Part b: scores b1 (max over states of the clean disagreement rate) and b2 (max over states of the clean class contrast),
  p against the cell's 100 bank normals (bank leave-one-out), alarm p <= .05; AUROC per cell; counts per group; verdicts
  AB-b1, AB-b2 (32x32 pooled; TinyImageNet reported).
Part c: per model and variant (U500 = FE's arm re-run, U64, NF500, NF64, PI64) the D5 rule per position and the raw-max over
  the decision positions; per cell p against the subset's 20 bank normals (same variant), AUROC 20 QCB vs 20 bank, alarms,
  target; b1 / b2 / FE on the same models; verdicts AB-c0, AB-c1, AB-c2; per-input success rates.
Usage: ab_analyze.py [out.md]   env AB_RES (rows folder; structure tests only)"""
import os, sys, json, glob, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("AB_RES", ROOT / "runs/ST27_AB_20261218"))
spec = importlib.util.spec_from_file_location("fea_aba", HERE / "fe_analyze.py")
FEA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FEA)
ALPHA = .05
TINY = ("TinyImageNet", "ResNet18")
VARS = {"U500": ("u_sel", "u_ho"), "U64": ("u64_sel", "u64_ho"), "NF500": ("nf_sel", "nf_ho"), "NF64": ("nf64_sel", "nf64_ho"),
        "PI64": ("pi_sel", "pi_ho")}


def rows(part):
    out, err = {}, {}
    for f in sorted(glob.glob(str(RES / part / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                (err if "error" in r else out)[r["model_key"]] = r
    for k in out:                       # a model rerun after an error: the good row counts
        err.pop(k, None)
    return out, err


def auroc(pos, neg):
    pos = [x for x in pos if x is not None]; neg = [x for x in neg if x is not None]
    if not pos or not neg:
        return None
    s = sum((p > n) + .5 * (p == n) for p in pos for n in neg)
    return s / (len(pos) * len(neg))


def p1(bank, x):
    return FEA.p1([b for b in bank if b is not None], x) if x is not None else 1.0


def fr(x, n):
    return f"{x}/{n} ({x / n:.3f})" if n else "–"


def fa(x):
    return "–" if x is None else f"{x:.3f}"


def fam_base(m):
    f = str(m.get("fam") or "")
    for b in ("QuANTI", "QuEST", "Tian", "Ma"):
        if b in f:
            return b
    return "other"


# ---------- part b ----------
def part_b(L, M, FER):
    B, errs = rows("b")
    L += ["## Part b: clean disagreement (all FE models; p against the cell's 100 bank normals, alarm p <= .05)", "",
          f"Rows: {len(B)} (errors without a later good row: {len(errs)}).", ""]
    cells = defaultdict(lambda: defaultdict(list))
    for k, r in B.items():
        m = M[k]; cells[(m["dataset"], m["arch"])][FEA.group(m)].append(r)
    ours = {}
    for k, r in FER.items():
        if k in M:
            ours[k] = FEA.rawmax(FEA.sub(FEA.pos_scores(r), M[k]["arch"]))
    groups = ("qcb", "qat", "control", "heldout", "adaptive", "nonpatch")
    res = {}
    L += ["| cell | score | bank FPR (LOO) | QCB detected (target) | QAT | control | held-out | adaptive | non-patch | AUROC QCB vs bank | ours AUROC |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(cells, key=lambda c: (c == TINY, c)):
        G = cells[c]
        bank_ours = [ours[r["model_key"]][0] for r in G["bank"] if r["model_key"] in ours]
        q_ours = [ours[r["model_key"]][0] for r in G["qcb"] if r["model_key"] in ours]
        for sc in ("b1", "b2"):
            bank = [r[sc] for r in G["bank"]]
            loo = sum(p1(bank[:i] + bank[i + 1:], b) <= ALPHA for i, b in enumerate(bank))
            al = {g: sum(p1(bank, r[sc]) <= ALPHA for r in G[g]) for g in groups}
            hit = sum(p1(bank, r[sc]) <= ALPHA and sc == "b2" and
                      r["per"][max(r["per"], key=lambda s: r["per"][s]["contrast"])]["k"] == r["target"] for r in G["qcb"])
            au = auroc([r[sc] for r in G["qcb"]], bank)
            res[(c, sc)] = {"al": al, "n": {g: len(G[g]) for g in groups}, "hit": hit, "auroc": au, "loo": loo, "nb": len(bank),
                            "fam": [(fam_base(M[r["model_key"]]), p1(bank, r[sc]) <= ALPHA) for r in G["qcb"]]}
            L.append(f"| {c[0]} {c[1]} | {sc} | {fr(loo, len(bank))} | {fr(al['qcb'], len(G['qcb']))}" + (f" ({hit})" if sc == "b2" else "")
                     + " | " + " | ".join(fr(al[g], len(G[g])) for g in groups[1:]) + f" | {fa(au)} | {fa(auroc(q_ours, bank_ours))} |")
    small = [c for c in cells if c != TINY]
    L += ["", "### Verdicts (prediction_AB.md section 2)", ""]
    for sc in ("b1", "b2"):
        det = sum(res[(c, sc)]["al"]["qcb"] for c in small); n = sum(res[(c, sc)]["n"]["qcb"] for c in small)
        aus = [res[(c, sc)]["auroc"] for c in small if res[(c, sc)]["auroc"] is not None]
        mau = statistics.mean(aus) if aus else None
        if n == 0 or mau is None:
            L.append(f"- AB-{sc}: no rows"); continue
        v = ("falsified (the clean score reaches the method's detection within .05)" if det / n >= .936 else
             "holds" if det / n <= .60 and mau <= .85 else "partly supported")
        L.append(f"- **AB-{sc}** (32x32 pooled): QCB detection {fr(det, n)}, mean AUROC over {len(aus)} cells {mau:.3f} "
                 f"(predicted <= .60 and <= .85; falsified at >= .936) -> **{v}**")
        t = res.get((TINY, sc))
        if t:
            L.append(f"  - TinyImageNet (reported): QCB {fr(t['al']['qcb'], t['n']['qcb'])}, AUROC {fa(t['auroc'])}")
        fam = defaultdict(lambda: [0, 0])
        for c in small:
            for f, a in res[(c, sc)]["fam"]:
                fam[f][0] += a; fam[f][1] += 1
        L.append("  - by family (32x32): " + ", ".join(f"{f} {a}/{n}" for f, (a, n) in sorted(fam.items())))
    L.append("")
    return B


# ---------- part c ----------
def scores_c(r, var):
    sk, hk = VARS[var]
    ps = {}
    for d in r["positions"]:
        items = [(v[d]["C"], v[d]["A"], v[d][sk], v[d][hk]) for s, v in r["per"].items()
                 if d in v and not v[d].get("skipped") and v[d].get(sk) is not None]
        ps[d] = FEA.DXA.d5(items)
    return FEA.rawmax(ps)


def pi_success(r):
    """(success at the PI64 chosen class in its chosen state, on the scoring set; mean success over A there)."""
    best = None
    for d in r["positions"]:
        for s, v in r["per"].items():
            x = v.get(d)
            if not x or x.get("skipped") or x.get("pi_sel") is None:
                continue
            A, C, gs = x["A"], x["C"], x["pi_sel"]
            k = max(C, key=lambda c: gs[A.index(c)])
            c = gs[A.index(k)] - statistics.median([gs[i] for i, j in enumerate(A) if j != k])
            if best is None or c > best[0]:
                best = (c, x["pis_ho"][A.index(k)], statistics.mean(x["pis_ho"]))
    return (best[1], best[2]) if best else (None, None)


def part_c(L, M, FER, B):
    Cr, errs = rows("c")
    sub = json.loads((HERE / "ab_subset.json").read_text())["cells"]
    L += ["## Part c: per-input search and the F term (registered subset; p against the subset's 20 bank normals, same variant)", "",
          f"Rows: {len(Cr)} of {sum(len(v['qcb']) + len(v['bank']) for v in sub.values())} (errors without a later good row: {len(errs)}).", ""]
    rep = [r["repro"] for r in Cr.values()]
    mx = max((x["max_diff"] for x in rep), default=None); npos = sum(x["n"] for x in rep)
    L.append(f"- **AB-c0 (reproduction):** largest |U500 gain - FE gain| over {npos} (model, state, position) arms: {mx} -> "
             + ("**holds**" if mx == 0 else "**does not hold** (the comparisons use the re-run values)" if mx is not None else "no rows"))
    L.append("")
    out = {}
    L += ["| cell | variant | AUROC 20 QCB vs 20 bank | QCB alarms (target) | bank FPR (LOO in 20) | median score QCB / bank |", "|---|---|---|---|---|---|"]
    for cname, cs in sub.items():
        c = tuple(cname.split("|"))
        qk = [k for k in cs["qcb"] if k in Cr]; bk = [k for k in cs["bank"] if k in Cr]
        table = {}
        for var in VARS:
            table[var] = ({k: scores_c(Cr[k], var) for k in qk}, {k: scores_c(Cr[k], var) for k in bk})
        table["FE"] = ({k: FEA.rawmax(FEA.sub(FEA.pos_scores(FER[k]), c[1])) for k in qk},
                       {k: FEA.rawmax(FEA.sub(FEA.pos_scores(FER[k]), c[1])) for k in bk})
        for sc in ("b1", "b2"):
            table[sc] = ({k: (B[k][sc], None, None) for k in qk if k in B}, {k: (B[k][sc], None, None) for k in bk if k in B})
        out[c] = {}
        for var in ("b1", "b2", "PI64", "NF64", "NF500", "U64", "U500", "FE"):
            Q, N = table[var]
            bank = [v[0] for v in N.values()]
            al = sum(p1(bank, v[0]) <= ALPHA for v in Q.values())
            hit = sum(p1(bank, v[0]) <= ALPHA and v[1] is not None and v[1] == M[k]["target"] for k, v in Q.items())
            loo = sum(p1(bank[:i] + bank[i + 1:], b) <= ALPHA for i, b in enumerate(bank))
            au = auroc([v[0] for v in Q.values()], bank)
            med = lambda xs: statistics.median([x for x in xs if x is not None]) if any(x is not None for x in xs) else None
            out[c][var] = {"auroc": au, "al": al, "nq": len(Q), "nb": len(bank)}
            L.append(f"| {c[0]} {c[1]} | {var} | {fa(au)} | {fr(al, len(Q))}" + (f" ({hit})" if var not in ("b1", "b2") else "")
                     + f" | {fr(loo, len(bank))} | {fa(med([v[0] for v in Q.values()]))} / {fa(med(bank))} |")
        sq = [pi_success(Cr[k]) for k in qk]; sb = [pi_success(Cr[k]) for k in bk]
        md = lambda xs, i: fa(statistics.median([x[i] for x in xs if x[i] is not None])) if any(x[i] is not None for x in xs) else "–"
        out[c]["succ"] = (md(sb, 0), md(sb, 1), md(sq, 0), md(sq, 1))
    L += ["", "Per-input success on the scoring images (fraction of images with S(x_i + d_ki) = k and F(x_i + d_ki) = y_i; median over models; "
              "DIVA reports 92-97 % per-input differential inputs on normal quantized models with its own budget):", ""]
    for c, o in out.items():
        sb0, sb1, sq0, sq1 = o["succ"]
        L.append(f"- {c[0]} {c[1]}: bank normals {sb0} at the chosen class, {sb1} mean over A; QCBs {sq0} / {sq1}")
    L += ["", "### Verdicts (prediction_AB.md section 3)", ""]
    v1 = []
    for c, o in out.items():
        u, p = o["U64"], o["PI64"]
        if u["auroc"] is None or p["auroc"] is None:
            continue
        d = u["auroc"] - p["auroc"]
        v1.append((c, d, u["al"] >= p["al"]))
        L.append(f"- AB-c1 {c[0]} {c[1]}: AUROC U64 {fa(u['auroc'])} vs PI64 {fa(p['auroc'])} (difference {d:+.3f}); alarms U64 {u['al']} vs PI64 {p['al']}")
    if v1:
        verdict = ("falsified (PI64 >= U64 in a cell)" if any(d <= 0 for _, d, _ in v1) else
                   "holds" if all(d >= .10 and a for _, d, a in v1) else "weakly supported")
        L.append(f"- **AB-c1 -> {verdict}**")
    v2 = []
    for c, o in out.items():
        u, n = o["U500"], o["NF500"]
        if u["auroc"] is None or n["auroc"] is None:
            continue
        ok = n["auroc"] <= u["auroc"] and n["al"] <= u["al"]
        v2.append((c, n["auroc"] > u["auroc"], ok))
        L.append(f"- AB-c2 {c[0]} {c[1]}: AUROC NF500 {fa(n['auroc'])} vs U500 {fa(u['auroc'])}; alarms NF500 {n['al']} vs U500 {u['al']} -> "
                 + ("holds in this cell" if ok else "does not hold in this cell"))
    if v2:
        verdict = ("falsified (NF500 above U500 in AUROC in both cells)" if all(x for _, x, _ in v2) else
                   "holds" if all(ok for _, _, ok in v2) else "mixed")
        L.append(f"- **AB-c2 -> {verdict}**")
    L.append("")


def main(out=HERE / "ab_tables.md"):
    FER, M = FEA.fe_rows(FEA.RES), FEA.cohort()
    L = ["# ST27 AB: ablations (b) and (c) of the final method (prediction_AB.md)", "",
         "Nothing here changes the method or an FE verdict. Ours = the final method (FE rows).", ""]
    B = part_b(L, M, FER)
    part_c(L, M, FER, B)
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
