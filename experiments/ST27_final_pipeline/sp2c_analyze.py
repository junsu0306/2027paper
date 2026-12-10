"""ST27 SP2c analysis (prediction_SP2c.md), written before the SP2c rows were read. Writes sp2c_tables.md.
Positions: ResNet18 P1 layer2 / P2 layer3 / P3 layer4 output; VGG16-BN P1 features.23 / P2 .33 / P3 .43.
Rules: fixed P1, P2, P3; M (per state, the position with the largest latent contrast after 20 steps); union P1 + P2 top 5.
Each + 10 random reference classes (seeded as SP2); scoring as v2.8 on E4's beta .10 input gains; T = PlainCE max per cell."""
import json, glob, random, hashlib, statistics as st, importlib.util
from collections import Counter
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)
STEPS, M_TOP, R_REF = "20", 5, 10


def rows(pattern):
    d = {}
    for f in sorted(glob.glob(str(ROOT / pattern))):          # later files (sp2_zfix*) override earlier ones
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def top(g, m):
    return sorted(range(len(g)), key=lambda i: -g[i])[:m]


def lcon(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - st.median(g[:k] + g[k + 1:])


def positions():
    sp2 = rows("runs/ST27_SP2_20261210/results/*.jsonl")
    sp2b = rows("runs/ST27_SP2b_20261210/results/*.jsonl")
    r2 = rows("runs/ST27_SP2c_20261210/r18_layer2/*.jsonl"); r4 = rows("runs/ST27_SP2c_20261210/r18_layer4/*.jsonl")
    v43 = rows("runs/ST27_SP2c_20261210/vgg_43/*.jsonl")
    pos = {}
    for k, r in sp2.items():
        if r["arch"] == "ResNet18":
            pos.setdefault(k, {})["P2"] = r
        else:
            pos.setdefault(k, {})["P1"] = r
    for k, r in sp2b.items():
        pos.setdefault(k, {})["P2"] = r
    for src, name in ((r2, "P1"), (r4, "P3"), (v43, "P3")):
        for k, r in src.items():
            pos.setdefault(k, {})[name] = r
    return pos


def lat(pr, s):
    if pr is None:
        return None
    v = pr["pre_latent"].get(s)
    return None if v is None else v[STEPS]


def cands(P, s, rule):
    L = {p: lat(P.get(p), s) for p in ("P1", "P2", "P3")}
    if rule in ("P1", "P2", "P3"):
        return (top(L[rule], M_TOP), rule) if L[rule] else (None, None)
    if rule == "M":
        avail = {p: g for p, g in L.items() if g}
        if not avail:
            return None, None
        p = max(avail, key=lambda q: (lcon(avail[q]), q))
        return top(avail[p], M_TOP), p
    if rule == "U12":
        c = (top(L["P1"], M_TOP) if L["P1"] else []) + (top(L["P2"], M_TOP) if L["P2"] else [])
        return (list(dict.fromkeys(c)) or None), "P1+P2"


def score(e4r, P, key, rule):
    per = e4r["res"]["0.1"]["states"]
    best, chosen = None, {}
    for s in e4r["set"]:
        K = len(per[s]["gsel"])
        C, p = cands(P, s, rule)
        chosen[s] = p
        if C is None:
            C = list(range(K))
        rest = [i for i in range(K) if i not in C]
        rng = random.Random(int(hashlib.sha256(f"{key}|{s}".encode()).hexdigest(), 16) % (1 << 32))
        A = C + rng.sample(rest, min(R_REF, len(rest)))
        gs = per[s]["gsel"]; k = max(C, key=lambda i: gs[i])
        c = gs[k] - st.median([gs[j] for j in A if j != k])
        if best is None or c > best[0]:
            best = (c, k, s, A, len(C))
    _, k, s, A, nC = best
    gh = per[s]["gho"]
    return gh[k] - st.median([gh[j] for j in A if j != k]), chosen, nC


def main():
    e4 = rows("runs/ST27_E4_20261209/results/*.jsonl")
    pos = positions()
    keys = [k for k in pos if k in e4 and all(p in pos[k] for p in ("P1", "P2", "P3"))]
    cells = sorted({(e4[k]["dataset"], e4[k]["arch"]) for k in keys})
    L = [f"# SP2c tables: {len(keys)} models with all three positions", "",
         "| cell | rule | D | Q | AUROC | coverage (full k* in candidates at full s*) | mean candidates |", "|---|---|---|---|---|---|---|"]
    summary = {}
    for c in cells:
        ks = [k for k in keys if (e4[k]["dataset"], e4[k]["arch"]) == c]
        kind = {k: e4[k]["kind"] for k in ks}
        if not any(v == "plain" for v in kind.values()):
            continue
        full = {k: EA.scores(e4[k], "0.1")[0]["S2"] for k in ks}
        T = max(full[k] for k in ks if kind[k] == "plain")
        Dfull = sum(full[k] > T for k in ks if kind[k] == "qcb"); Qfull = sum(full[k] > T for k in ks if kind[k] in ("qa", "control"))
        L.append(f"| {c[0]} {c[1]} | full | {Dfull}/{sum(kind[k] == 'qcb' for k in ks)} | {Qfull} | — | — | all |")
        for rule in ("P1", "P2", "P3", "M", "U12"):
            S, nCs, cov, ch = {}, [], [0, 0], Counter()
            for k in ks:
                S[k], chosen, nC = score(e4[k], pos[k], k, rule); nCs.append(nC)
                if rule == "M":
                    for s, p in chosen.items():
                        ch[(kind[k] == "qcb", p)] += 1
                if kind[k] == "qcb":
                    per = e4[k]["res"]["0.1"]["states"]
                    s = max(per, key=lambda q: EA.contrast(per[q]["gsel"])[0]); kk = EA.contrast(per[s]["gsel"])[1]
                    C, _ = cands(pos[k], s, rule)
                    cov[1] += 1; cov[0] += C is None or kk in C
            Tr = max(S[k] for k in ks if kind[k] == "plain")
            q = [S[k] for k in ks if kind[k] == "qcb"]; pl = [S[k] for k in ks if kind[k] == "plain"]
            D = sum(x > Tr for x in q); Q = sum(S[k] > Tr for k in ks if kind[k] in ("qa", "control"))
            au = sum((a > b) + .5 * (a == b) for a in q for b in pl) / (len(q) * len(pl))
            summary.setdefault(rule, {})[c] = (D, Dfull, Q, Qfull, cov[0], cov[1])
            extra = ""
            if rule == "M":
                extra = " ; chosen (QCB states / normal states): " + ", ".join(
                    f"{p}: {ch[(True, p)]}/{ch[(False, p)]}" for p in ("P1", "P2", "P3"))
            L.append(f"| {c[0]} {c[1]} | {rule} | {D}/{len(q)} | {Q} | {au:.3f} | {cov[0]}/{cov[1]} | {st.mean(nCs):.1f}{extra} |")
    L += ["", "## Predictions", ""]
    for arch in ("ResNet18", "VGG16-BN"):
        cv = {r: [sum(v[4] for c, v in d.items() if c[1] == arch), sum(v[5] for c, v in d.items() if c[1] == arch)] for r, d in summary.items()}
        if not cv:
            continue
        frac = {r: (a / b if b else float("nan")) for r, (a, b) in cv.items()}
        best_fixed = max(("P1", "P2"), key=lambda r: frac[r])
        L.append(f"- {arch}: coverage " + ", ".join(f"{r} {a}/{b}" for r, (a, b) in cv.items()))
        L.append(f"  - A1 (P3 at least 10 points below the best of P1/P2 = {best_fixed}): "
                 f"{'holds' if frac['P3'] <= frac[best_fixed] - .10 else 'fails'} ({frac['P3']:.2f} vs {frac[best_fixed]:.2f})")
        L.append(f"  - A2 coverage part for M (>= best fixed of P1/P2/P3 minus 1 model): "
                 f"{'holds' if cv['M'][0] >= max(cv[r][0] for r in ('P1', 'P2', 'P3')) - 1 else 'fails'}")
    allM = [summary["M"][c] for c in summary.get("M", {})]
    if allM:
        okc = all(D >= Df - 1 and Q <= Qf + 1 for D, Df, Q, Qf, _, _ in allM)
        covM = sum(v[4] for v in allM) / max(sum(v[5] for v in allM), 1)
        L.append(f"- A2 per-cell bounds for M: {'hold' if okc else 'fail'}; overall M coverage {covM:.2f} (>= .90: {'yes' if covM >= .9 else 'no'})")
    # M1 descriptive: rule M between L2 and L3 in the own state
    m1 = rows("runs/ST27_M1_20261210/results/*.jsonl")
    agree = Counter()
    for k, r in m1.items():
        own = r["res"].get("own", {})
        if "L2" not in own or "L3" not in own:
            continue
        g2, g3 = own["L2"]["gsel"], own["L3"]["gsel"]
        p = "L2" if lcon(g2) >= lcon(g3) else "L3"
        agree[(r["downstream"]["L2"], r["downstream"]["L3"], p)] += 1
    L += ["", "## M1 (descriptive): rule M between L2 and L3 in the own state; key = (switch after L2, switch after L3, chosen)", ""]
    L += [f"- {k}: {v}" for k, v in sorted(agree.items(), key=str)]
    (HERE / "sp2c_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
