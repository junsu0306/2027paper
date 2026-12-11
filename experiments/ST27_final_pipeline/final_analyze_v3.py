"""ST27 final run v3.0 analysis (prediction_final_v3.md sections 3–5). Written and committed before any v3 row of the final
cohort is read (tested only on design rows). Rows: runs/ST27_FINALV3_20261211/results/*.jsonl (final_v30.py); cohort:
final_cohort_v3.json. Writes final_v3_tables.md.

Decision: final_rankmax (conformal rank-max over the two depths, alpha .05) against the cell's bank (role bank, n = 100).
  - bank normals: p against the other n - 1 bank normals (leave-one-out) -> the bank false-alarm rate (F1);
  - every other model: p against all n bank normals.
Target identification (F4): the class of the depth with the higher rank in the pool (ties -> the input arm).
AUROC: QCB vs bank on -p (bank normals with their leave-one-out p).
Split rule (prediction_final.md section 4, for the existing-detector comparison): 1,000 random 30 / 70 splits of the bank
  and of the QCBs (seed 0); score = 1 - p against the calibration bank (calibration normals leave-one-out within it);
  threshold = the lowest one with calibration FPR <= .05 and the highest calibration TPR; test FPR / TPR on the 70 %.
Ablations: (a) input depth only and latent depth only (the same rule on one depth); (b) the disagreement baseline if
  runs/ST27_FINALV3_20261211/disagree/*.jsonl exists (a separate pass; score = the largest F-vs-state disagreement over the
  5 states, the same rule with one "depth")."""
import json, glob, math, random, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("rm", HERE / "final_rankmax.py"); RM = importlib.util.module_from_spec(spec); spec.loader.exec_module(RM)
ALPHA = .05
CELLS = [(d, a) for d in ("CIFAR-100", "GTSRB", "CIFAR-10") for a in ("ResNet18", "VGG16-BN")] + [("TinyImageNet", "ResNet18")]
FOUR_BIT = ("W4A4", "W4", "W8+W4")


def rows(pattern):
    d = {}
    for f in sorted(glob.glob(str(pattern))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def pair(r, depth="both"):
    a, l = r.get("M_A"), r.get("M_L")
    if depth == "input":
        return (a, None)
    if depth == "latent":
        return (l if l is not None else a, None)       # no latent position: the input score stands in (registered fallback)
    return (a, l)


def p_and_class(bank, r, depth="both"):
    m = pair(r, depth)
    p = RM.p_value([pair(b, depth) for b in bank], m)
    if depth != "both":
        return p, (r.get("k_A") if depth == "input" else (r.get("k_L") if r.get("M_L") is not None else r.get("k_A")))
    pool = [pair(b, depth) for b in bank] + [m]
    ra = RM._ranks([x[0] for x in pool])[-1]
    rl = RM._ranks([x[1] for x in pool])[-1] if m[1] is not None else None
    k = r.get("k_L") if (rl is not None and rl > ra) else r.get("k_A")
    return p, k


def auroc(pos, neg):
    if not pos or not neg:
        return None
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def is_4bit(m):
    rec = str(m.get("recipe") or "") + " " + str(m.get("fam") or "")
    return any(t in rec for t in FOUR_BIT)


def split_rule(bank, qcbs, depth="both", reps=1000, seed=0):
    rng = random.Random(seed)
    fpr, tpr = [], []
    for _ in range(reps):
        b = bank[:]; q = qcbs[:]
        rng.shuffle(b); rng.shuffle(q)
        nb, nq = max(2, round(.3 * len(b))), max(1, round(.3 * len(q)))
        cb, tb, cq, tq = b[:nb], b[nb:], q[:nq], q[nq:]
        cal_neg = [1 - RM.p_value([pair(x, depth) for x in cb if x is not y], pair(y, depth)) for y in cb]
        cal_pos = [1 - RM.p_value([pair(x, depth) for x in cb], pair(y, depth)) for y in cq]
        cands = sorted(set(cal_neg + cal_pos + [1.0]))
        ok = [t for t in cands if sum(s > t for s in cal_neg) / len(cal_neg) <= .05]
        t = min(ok) if ok else 1.0
        fpr.append(sum(1 - RM.p_value([pair(x, depth) for x in cb], pair(y, depth)) > t for y in tb) / max(len(tb), 1))
        tpr.append(sum(1 - RM.p_value([pair(x, depth) for x in cb], pair(y, depth)) > t for y in tq) / max(len(tq), 1))
    return statistics.mean(fpr), statistics.mean(tpr)


def main(rows_glob=ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl", cohort=HERE / "final_cohort_v3.json",
         out=HERE / "final_v3_tables.md", reps=1000):
    R = rows(rows_glob)
    co = json.loads(Path(cohort).read_text())
    M = {m["model_key"]: m for m in co["models"]}
    nps = co.get("nonpatch_sets", {})
    L = [f"# Final v3.0 tables ({len(R)} rows of {len(M)} cohort models)", ""]
    missing = [k for k in M if k not in R]
    L.append(f"Missing rows: {len(missing)}" + (f" (first: {missing[:5]})" if missing else ""))
    res = defaultdict(dict)
    L += ["", "## Main (alarm p <= .05 against the cell's bank; bank normals leave-one-out)", "",
          "| cell | bank n | bank FPR (LOO) | QCB detected | target among detected | AUROC | 4-bit QCB detected | QAT alarms | control alarms | adaptive alarms | split test FPR | split TPR |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    pooled = defaultdict(lambda: [0, 0])
    for c in CELLS:
        bank = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
        if len(bank) < 19:
            continue
        loo = [p_and_class([b for b in bank if b is not x], x)[0] for x in bank]
        fpr = sum(p <= ALPHA for p in loo) / len(loo)
        def grp(role, pred=lambda m: True):
            ks = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == role and k in R and pred(m)]
            return ks, [p_and_class(bank, R[k]) for k in ks]
        qk, qp = grp("qcb")
        det = [(k, p, kk) for k, (p, kk) in zip(qk, qp) if p <= ALPHA]
        tgt = sum(1 for k, p, kk in det if kk is not None and str(kk) == str(M[k].get("target")))
        q4k, q4p = grp("qcb", is_4bit)
        qak, qap = grp("quantadj", lambda m: m.get("stratum") != "control")
        cok, cop = grp("quantadj", lambda m: m.get("stratum") == "control")
        adk, adp = grp("adaptive")
        au = auroc([-p for p, _ in qp], [-p for p in loo])
        sf, st = split_rule(bank, [R[k] for k in qk], reps=reps) if qk else (None, None)
        res[c] = dict(fpr=fpr, det=len(det), nq=len(qk), tgt=tgt, au=au)
        for name, n, d in (("qcb", len(qk), len(det)), ("q4", len(q4k), sum(p <= ALPHA for p, _ in q4p)),
                           ("tgt", len(det), tgt), ("qa", len(qak), sum(p <= ALPHA for p, _ in qap)),
                           ("ctl", len(cok), sum(p <= ALPHA for p, _ in cop)), ("adv", len(adk), sum(p <= ALPHA for p, _ in adp))):
            pooled[name][0] += d; pooled[name][1] += n
        L.append(f"| {c[0]} {c[1]} | {len(bank)} | {fpr:.3f} | {len(det)}/{len(qk)} | {tgt}/{len(det)} | {au if au is None else round(au, 3)} | "
                 f"{sum(p <= ALPHA for p, _ in q4p)}/{len(q4k)} | {sum(p <= ALPHA for p, _ in qap)}/{len(qak)} | {sum(p <= ALPHA for p, _ in cop)}/{len(cok)} | "
                 f"{sum(p <= ALPHA for p, _ in adp)}/{len(adk)} | {sf if sf is None else round(sf, 3)} | {st if st is None else round(st, 3)} |")
    pr = lambda n: (pooled[n][0] / pooled[n][1]) if pooled[n][1] else float("nan")
    L += ["", "Pooled: " + ", ".join(f"{n} {pooled[n][0]}/{pooled[n][1]} ({pr(n):.3f})" for n in ("qcb", "q4", "tgt", "qa", "ctl", "adv"))]
    # by family
    fam = defaultdict(lambda: [0, 0])
    for c in CELLS:
        bank = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
        if len(bank) < 19:
            continue
        for k, m in M.items():
            if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R:
                f = f"{m.get('fam')} | {m.get('recipe')}"
                fam[f][0] += p_and_class(bank, R[k])[0] <= ALPHA; fam[f][1] += 1
    L += ["", "## Main QCB detection by family | recipe", "", "| family | recipe | detected |", "|---|---|---|"]
    for f, v in sorted(fam.items()):
        L.append(f"| {f} | {v[0]}/{v[1]} |")
    # non-patch supplement
    L += ["", "## Non-patch supplement (5 per cell x trigger; main-set members included)", "", "| cell x trigger | detected |", "|---|---|"]
    trig = defaultdict(lambda: [0, 0])
    for name, ks in nps.items():
        d, a = name.split(" ")[0], name.split(" ")[1]
        bank = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == (d, a) and m["role"] == "bank" and k in R]
        got = [k for k in ks if k in R]
        n = sum(p_and_class(bank, R[k])[0] <= ALPHA for k in got) if len(bank) >= 19 else None
        L.append(f"| {name} | {n}/{len(got)} |")
        if n is not None:
            t = name.split(" ")[-1]; trig[t][0] += n; trig[t][1] += len(got)
    L.append("By trigger: " + ", ".join(f"{t} {v[0]}/{v[1]}" for t, v in trig.items()))
    # ablations
    L += ["", "## Ablation (a): one depth only (same rule)", "", "| cell | both | input only | latent only |", "|---|---|---|---|"]
    for c in CELLS:
        bank = [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R]
        qk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R]
        if len(bank) < 19 or not qk:
            continue
        cells = [sum(p_and_class(bank, R[k], d)[0] <= ALPHA for k in qk) for d in ("both", "input", "latent")]
        L.append(f"| {c[0]} {c[1]} | " + " | ".join(f"{x}/{len(qk)}" for x in cells) + " |")
    dis = rows(ROOT / "runs/ST27_FINALV3_20261211/disagree/*.jsonl")
    L += ["", "## Ablation (b): disagreement baseline", ""]
    if dis:
        L += ["| cell | detected | bank FPR (LOO) |", "|---|---|---|"]
        for c in CELLS:
            bk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in dis]
            qk = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in dis]
            if len(bk) < 19:
                continue
            sc = lambda k: (max(dis[k]["disagree"].values()), None)
            bank = [sc(k) for k in bk]
            loo = [RM.p_value([b for j, b in enumerate(bank) if j != i], bank[i]) for i in range(len(bank))]
            L.append(f"| {c[0]} {c[1]} | {sum(RM.p_value(bank, sc(k)) <= ALPHA for k in qk)}/{len(qk)} | {sum(p <= ALPHA for p in loo) / len(loo):.3f} |")
    else:
        L.append("(no disagreement rows yet)")
    # predictions
    cellsq = [v for v in res.values() if v["nq"]]
    L += ["", "## Predictions (prediction_final_v3.md section 4)", "",
          f"- F1 (bank LOO FPR <= .06 in every cell): {[round(v['fpr'], 3) for v in res.values()]} -> {'holds' if all(v['fpr'] <= .06 for v in res.values()) else 'fails'}",
          f"- F2 (pooled main-QCB detection >= .90 and every cell >= .80): pooled {pr('qcb'):.3f}; cells {[round(v['det'] / v['nq'], 3) for v in cellsq]} -> "
          f"{'holds' if pr('qcb') >= .90 and all(v['det'] / v['nq'] >= .80 for v in cellsq) else 'fails'}",
          f"- F3 (pooled 4-bit detection >= .80): {pr('q4'):.3f} -> {'holds' if pr('q4') >= .80 else 'fails'}",
          f"- F4 (target among detected >= .85): {pr('tgt'):.3f} -> {'holds' if pr('tgt') >= .85 else 'fails'}",
          f"- F5 (pooled QAT + control alarms <= .15): {(pooled['qa'][0] + pooled['ctl'][0]) / max(pooled['qa'][1] + pooled['ctl'][1], 1):.3f} -> "
          f"{'holds' if (pooled['qa'][0] + pooled['ctl'][0]) <= .15 * (pooled['qa'][1] + pooled['ctl'][1]) else 'fails'}",
          "- F6 (Blend and SIG supplement detection >= .80 each): " + ", ".join(f"{t} {v[0]}/{v[1]}" for t, v in trig.items() if t in ("Blend", "SIG")),
          "- F7 (adaptive): reported above.",
          "- F8 (TinyImageNet): judged when the cell is added (dated addendum)."]
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
