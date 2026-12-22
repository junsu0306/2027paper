"""RB1 (prediction_RB1.md): the final method's FE scores under substitute reference banks. Rows only (CPU).
s = FE raw-max over the decision positions (fe_analyze, unchanged). Settings R0–R6 and measures as in prediction_RB1.md
sections 2–3; verdicts RB-P1..P5 of section 4. Writes rb1_tables.md.
Usage: rb1_analyze.py [out.md]"""
import sys, json, hashlib, math, statistics as st, importlib.util
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location("fea_rb1", HERE / "fe_analyze.py")
FEA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FEA)
CELLS6 = [("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"), ("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN"),
          ("GTSRB", "ResNet18"), ("GTSRB", "VGG16-BN")]
TINY = ("TinyImageNet", "ResNet18")
ALPHA, Z95, DRAWS = .05, 1.6448536269514722, 20
BENIGN = ("bank", "heldout", "qa", "control")


def scores():
    M, R = FEA.cohort(), FEA.fe_rows(FEA.RES)
    G = defaultdict(lambda: defaultdict(dict))          # cell -> group -> key -> (s, k, target)
    for k, m in M.items():
        if k not in R:
            continue
        s, kc, _ = FEA.rawmax(FEA.sub(FEA.pos_scores(R[k]), m["arch"], "nolast"))
        if s is None:
            continue
        g = {"bank": "bank", "heldout": "heldout", "qcb": "qcb"}.get(m["role"])
        if m["role"] == "quantadj":
            g = "qa" if m.get("stratum") == "qa" else "control"
        if g:
            G[(m["dataset"], m["arch"])][g][k] = (s, kc, m.get("target"))
    return G


def tau0():
    """R6: the largest s of the 60 design PlainCE normals (HP1 ref rows, the final method)."""
    v = []
    for f in sorted((ROOT / "runs/ST27_HP1_20261219/ref").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                if r["kind"] == "plain":
                    v.append(FEA.rawmax(FEA.sub(FEA.pos_scores(r), r["arch"]))[0])
    return max(v), len(v)


def emp(ref):
    ref = list(ref)
    return lambda s: FEA.p1(ref, s) <= ALPHA


def gauss(ref):
    ref = list(ref)
    t = st.mean(ref) + Z95 * st.stdev(ref)
    return lambda s: s > t


def evaluate(G, c, rule, skip_bank=()):
    """{group: (alarms, n, target hits)} for cell c under the alarm rule; bank normals in skip_bank are not tested."""
    out = {}
    for g in ("qcb",) + BENIGN:
        ks = [k for k in G[c][g] if not (g == "bank" and k in skip_bank)]
        a = [k for k in ks if rule(G[c][g][k][0])]
        h = sum(G[c][g][k][1] == G[c][g][k][2] for k in a) if g == "qcb" else 0
        out[g] = (len(a), len(ks), h)
    return out


def r0(G, c):
    bank = G[c]["bank"]
    out = evaluate(G, c, emp(v[0] for v in bank.values()), skip_bank=set(bank))
    a = sum(FEA.p1([v[0] for kk, v in bank.items() if kk != k], bank[k][0]) <= ALPHA for k in bank)   # leave-one-out
    out["bank"] = (a, len(bank), 0)
    return out


def fmt(t):
    a, n, h = t
    return f"{a}/{n}" + (f" ({a / n:.2f})" if n else "") if n else "–"


def pool(res, cells, g):
    a = sum(res[c][g][0] for c in cells if c in res); n = sum(res[c][g][1] for c in cells if c in res)
    h = sum(res[c][g][2] for c in cells if c in res)
    return a, n, h


def main(out=HERE / "rb1_tables.md"):
    G = scores()
    t0, n0 = tau0()
    S = {}                                               # setting label -> {cell: result}
    S["R0 same cell, same recipe, 100"] = {c: r0(G, c) for c in CELLS6 + [TINY]}
    # R1: few same-recipe normals, Gaussian threshold, 20 draws
    R1 = {}
    for n in (5, 10):
        draws = []
        for d in range(DRAWS):
            res = {}
            for c in CELLS6 + [TINY]:
                keys = sorted(G[c]["bank"], key=lambda k: hashlib.sha256(f"rb1|{c}|{n}|{d}|{k}".encode()).hexdigest())[:n]
                res[c] = evaluate(G, c, gauss(G[c]["bank"][k][0] for k in keys), skip_bank=set(keys))
            draws.append(res)
        R1[n] = draws
    S["R2 cell's QAT normals (Gaussian)"] = {c: evaluate(G, c, gauss(v[0] for v in G[c]["qa"].values())) for c in CELLS6 if len(G[c]["qa"]) >= 3}
    for c in S["R2 cell's QAT normals (Gaussian)"]:
        S["R2 cell's QAT normals (Gaussian)"][c]["qa"] = (0, 0, 0)          # used as the reference
    R3 = {c: evaluate(G, c, emp(v[0] for v in G[(c[0], "VGG16-BN" if c[1] == "ResNet18" else "ResNet18")]["bank"].values())) for c in CELLS6}
    S["R3 other architecture, same dataset"] = R3
    R4 = {}                                              # (eval dataset, ref dataset) -> {cell: res}
    ds32 = ["CIFAR-10", "CIFAR-100", "GTSRB"]
    for c in CELLS6:
        for rd in ds32:
            if rd != c[0]:
                R4.setdefault((c[0], rd), {})[c] = evaluate(G, c, emp(v[0] for v in G[(rd, c[1])]["bank"].values()))
    R4tiny = {rd: evaluate(G, TINY, emp(v[0] for v in G[(rd, "ResNet18")]["bank"].values())) for rd in ds32}
    S["R5 all other cells pooled"] = {c: evaluate(G, c, emp(v[0] for cc in CELLS6 if cc != c for v in G[cc]["bank"].values())) for c in CELLS6}
    S["R5 all other cells pooled"][TINY] = evaluate(G, TINY, emp(v[0] for cc in CELLS6 for v in G[cc]["bank"].values()))
    S[f"R6 fixed constant s > {t0:.3f}"] = {c: evaluate(G, c, lambda s: s > t0) for c in CELLS6 + [TINY]}

    W = ["# RB1: the final method's FE scores under substitute reference banks (prediction_RB1.md)", "",
         f"Rows only. s = FE raw-max over the decision positions. R6's constant = the largest s of the {n0} design PlainCE normals "
         f"(HP1 ref rows) = {t0:.3f}. Cells: detection = patch QCBs alarmed (class = target in brackets); false alarms on the "
         "benign groups that the setting did not use as reference.", ""]
    hdr = "| cell | QCB detected (target) | bank normals | held-out PlainCE | QAT | control |"
    def table(res, cells, title):
        W.extend([f"### {title}", "", hdr, "|---|---|---|---|---|---|"])
        for c in cells:
            if c in res:
                r = res[c]; q = r["qcb"]
                W.append(f"| {c[0]} {c[1]} | {fmt(q)} ({q[2]}) | {fmt(r['bank'])} | {fmt(r['heldout'])} | {fmt(r['qa'])} | {fmt(r['control'])} |")
        cs = [c for c in cells if c in res and c != TINY]
        if len(cs) > 1:
            q = pool(res, cs, "qcb")
            W.append(f"| **pooled 32×32** | {fmt(q)} ({q[2]}) | " + " | ".join(fmt(pool(res, cs, g)) for g in BENIGN) + " |")
        W.append("")
    for lab, res in S.items():
        table(res, CELLS6 + [TINY], lab)
    W += ["### R1 few same-recipe normals (Gaussian threshold; median [min–max] over 20 draws, pooled 32×32)", "",
          "| n | QCB detection | bank false alarms (outside the draw) | held-out | QAT | control | TinyImageNet detection |", "|---|---|---|---|---|---|---|"]
    r1sum = {}
    for n, draws in R1.items():
        def rates(g, cells=CELLS6):
            v = [pool(d, cells, g) for d in draws]
            return [a / m if m else float("nan") for a, m, _ in v]
        r1sum[n] = {g: rates(g) for g in ("qcb",) + BENIGN}
        tin = rates("qcb", [TINY])
        W.append(f"| {n} | " + " | ".join(f"{st.median(r1sum[n][g]):.3f} [{min(r1sum[n][g]):.3f}–{max(r1sum[n][g]):.3f}]" for g in ("qcb",) + BENIGN)
                 + f" | {st.median(tin):.3f} [{min(tin):.3f}–{max(tin):.3f}] |")
    W += ["", "### R4 another dataset, same architecture (pairing = evaluated dataset ← reference dataset, both architectures pooled)", "",
          "| pairing | QCB detected (target) | bank normals | held-out | QAT | control | worst cell, bank false alarms |", "|---|---|---|---|---|---|---|"]
    for (ed, rd), res in R4.items():
        cs = list(res); q = pool(res, cs, "qcb")
        worst = max((res[c]["bank"][0] / res[c]["bank"][1], c) for c in cs)
        W.append(f"| {ed} ← {rd} | {fmt(q)} ({q[2]}) | " + " | ".join(fmt(pool(res, cs, g)) for g in BENIGN) + f" | {worst[0]:.2f} ({worst[1][1]}) |")
    W += ["", "TinyImageNet with a 32×32 ResNet18 bank: " + "; ".join(f"{rd}: QCB {fmt(r['qcb'])} (target {r['qcb'][2]}), bank {fmt(r['bank'])}" for rd, r in R4tiny.items()), ""]

    # ------------------------------------------------------------ verdicts
    W += ["## Verdicts (prediction_RB1.md section 4)", ""]
    def ben(res, cells=CELLS6):
        a = sum(pool(res, cells, g)[0] for g in BENIGN); n = sum(pool(res, cells, g)[1] for g in BENIGN)
        return a, n
    for lab in ("R5 all other cells pooled", f"R6 fixed constant s > {t0:.3f}"):
        res = S[lab]; q = pool(res, CELLS6, "qcb")
        W.append(f"- **RB-P1** {lab}: 32×32 detection {fmt(q)} (>= .95) -> " + ("holds" if q[0] / q[1] >= .95 else "fails"))
        a, n = ben(res); percell = {c: ben(res, [c]) for c in CELLS6}
        worst = max((x[0] / x[1], c) for c, x in percell.items())
        ok = a / n <= .10 and worst[0] <= .20
        W.append(f"- **RB-P2** {lab}: pooled benign false alarms {a}/{n} ({a / n:.3f}, <= .10); worst cell {worst[1][0]} {worst[1][1]} {worst[0]:.3f} (<= .20) -> "
                 + ("holds" if ok else "fails") + "; per cell: " + ", ".join(f"{c[0]} {c[1]} {x[0]}/{x[1]}" for c, x in percell.items()))
    q3 = pool(R3, CELLS6, "qcb"); fa3 = max(R3[c]["bank"][0] / R3[c]["bank"][1] for c in CELLS6)
    det4 = {p: pool(r, list(r), "qcb") for p, r in R4.items()}; fa4 = max(r[c]["bank"][0] / r[c]["bank"][1] for r in R4.values() for c in r)
    ok3 = q3[0] / q3[1] >= .93 and all(a / n >= .93 for a, n, _ in det4.values()) and max(fa3, fa4) <= .25
    W.append(f"- **RB-P3** R3 detection {fmt(q3)}; R4 detection per pairing " + ", ".join(f"{p[0]}←{p[1]} {a}/{n}" for p, (a, n, _) in det4.items())
             + f" (each >= .93); largest own-bank false-alarm rate R3 {fa3:.2f}, R4 {fa4:.2f} (<= .25) -> " + ("holds" if ok3 else "fails"))
    md, mb = st.median(r1sum[10]["qcb"]), st.median(r1sum[10]["bank"])
    W.append(f"- **RB-P4** R1 n = 10: median detection {md:.3f} (>= .95), median bank false alarms {mb:.3f} (<= .10) -> "
             + ("holds" if md >= .95 and mb <= .10 else "fails") + f"; n = 5 (reported): {st.median(r1sum[5]['qcb']):.3f}, {st.median(r1sum[5]['bank']):.3f}")
    r2 = S["R2 cell's QAT normals (Gaussian)"]; c2 = list(r2); q2 = pool(r2, c2, "qcb")
    pa = pool(r2, c2, "bank")[0] + pool(r2, c2, "heldout")[0]; pn = pool(r2, c2, "bank")[1] + pool(r2, c2, "heldout")[1]
    W.append(f"- **RB-P5** R2: detection {fmt(q2)} (>= .95), PlainCE false alarms (bank + held-out) {pa}/{pn} ({pa / pn:.3f}, <= .05) -> "
             + ("holds" if q2[0] / q2[1] >= .95 and pa / pn <= .05 else "fails"))
    Path(out).write_text("\n".join(W) + "\n")
    print("\n".join(W))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
