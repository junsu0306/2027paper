"""ST27 final-run analysis (prediction_final.md), written before any final-run row exists. Writes final_tables.md.

Per main cell (bank = the cell's P5 PlainCE normals):
  deploy tau   the ceil(.95 (n + 1))-th smallest bank score (n = 100 -> the 96th)
  detection    QCB M > tau; target identification = picked class k* is the true target (among detected QCBs)
  splits       100 random 30 / 70 splits of the bank (seed 0): tau from the 30 (the ceil(.95 * 31) = 30th = their maximum),
               test FPR on the 70, TPR on all QCBs; mean and sd
  AUROC        QCB vs bank
Separate experiments at the deploy tau: QAT normals per cell, no-poison controls pooled; APG adaptive QCBs.
Ablations from the stored per-state gains (same rows, each score with its own bank tau):
  noBN (set without N, Bfp), top5 (screen top 5 only), noT1 (without the 2 T1-added grids), v26 (max over the 9 states of
  the class contrast on cal[500:700], same images for choosing and scoring).
Sensitivity: QCBs without the mech_seen flag. Cost: seconds per model by cell."""
import sys, json, glob, math, random, statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
RUN = ROOT / "runs/ST27_FINAL_20261210/results"
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]


def contrast(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - st.median(g[:k] + g[k + 1:]), k


def m_of(r, states, key="held"):
    per = r["states"]
    states = [s for s in states if s in per]
    if key == "v26":
        c, k, s = max((contrast(per[s]["g200"]) + (s,) for s in states), key=lambda t: t[0])
        return c, k
    s_star = max(states, key=lambda s: contrast(per[s]["gsel"])[0])
    k = contrast(per[s_star]["gsel"])[1]
    gh = per[s_star]["gho"]
    return gh[k] - st.median(gh[:k] + gh[k + 1:]), k


VARIANTS = {"v2.7 (M)": lambda r: m_of(r, r["set"]),
            "noBN": lambda r: m_of(r, [s for s in r["set"] if s not in ("N", "Bfp")]),
            "top5": lambda r: m_of(r, r["set"][:5]),
            "noT1": lambda r: m_of(r, r["set"][:-2]),
            "v26 (same images)": lambda r: m_of(r, r["set"], "v26")}


def tau_of(xs):
    xs = sorted(xs)
    return xs[min(len(xs), math.ceil(.95 * (len(xs) + 1))) - 1]


def auroc(pos, neg):
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / max(len(pos) * len(neg), 1)


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(str(RUN / "*.jsonl"))) for l in open(f) if l.strip()]
    by = defaultdict(list)
    for r in rows:
        by[(r["dataset"], r["arch"])].append(r)
    L = [f"# Final-run tables: {len(rows)} rows", ""]
    sc = {v: {r["model_key"]: f(r) for r in rows} for v, f in VARIANTS.items()}
    # main table
    L += ["## Main (v2.7, deploy tau from the cell's bank)", "",
          "| cell | bank n | tau | QCB detected | target among detected | AUROC | split test FPR | split TPR | QAT alarms | adaptive alarms |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    pooled = defaultdict(int)
    ctrl = [0, 0]
    rng = random.Random(0)
    for c in CELLS:
        rc = by.get(c, [])
        bank = [sc["v2.7 (M)"][r["model_key"]][0] for r in rc if r["role"] == "bank"]
        if len(bank) < 19:
            L.append(f"| {c[0]} {c[1]} | {len(bank)} | (incomplete) | | | | | | | |")
            continue
        t = tau_of(bank)
        q = [r for r in rc if r["role"] == "qcb"]
        det = [r for r in q if sc["v2.7 (M)"][r["model_key"]][0] > t]
        hit = sum(sc["v2.7 (M)"][r["model_key"]][1] == r["target"] for r in det)
        fprs, tprs = [], []
        for _ in range(100):
            b = bank[:]
            rng.shuffle(b)
            tc = tau_of(b[:30])
            fprs.append(sum(x > tc for x in b[30:]) / len(b[30:]))
            tprs.append(sum(sc["v2.7 (M)"][r["model_key"]][0] > tc for r in q) / max(len(q), 1))
        qa = [r for r in rc if r["role"] == "quantadj"]
        qat = [r for r in qa if not _is_control(r)]
        con = [r for r in qa if _is_control(r)]
        ctrl[0] += sum(sc["v2.7 (M)"][r["model_key"]][0] > t for r in con); ctrl[1] += len(con)
        ad = [r for r in rc if r["role"] == "adaptive"]
        L.append(f"| {c[0]} {c[1]} | {len(bank)} | {t:.3f} | {len(det)}/{len(q)} | {hit}/{len(det)} | "
                 f"{auroc([sc['v2.7 (M)'][r['model_key']][0] for r in q], bank):.3f} | {st.mean(fprs):.3f} ± {st.pstdev(fprs):.3f} | "
                 f"{st.mean(tprs):.3f} ± {st.pstdev(tprs):.3f} | {sum(sc['v2.7 (M)'][r['model_key']][0] > t for r in qat)}/{len(qat)} | "
                 f"{sum(sc['v2.7 (M)'][r['model_key']][0] > t for r in ad)}/{len(ad)} |")
        pooled["det"] += len(det); pooled["q"] += len(q); pooled["hit"] += hit
        pooled["qat"] += sum(sc["v2.7 (M)"][r["model_key"]][0] > t for r in qat); pooled["nqat"] += len(qat)
        pooled["fpr"] += st.mean(fprs); pooled["cells"] += 1
        pooled["mech_det"] += sum(1 for r in det if not r.get("mech_seen")); pooled["mech_q"] += sum(1 for r in q if not r.get("mech_seen"))
    if pooled["cells"]:
        L += ["", f"- Pooled: QCB detected {pooled['det']}/{pooled['q']} ({pooled['det'] / max(pooled['q'], 1):.3f}); target among detected "
              f"{pooled['hit']}/{pooled['det']}; mean split test FPR over cells {pooled['fpr'] / pooled['cells']:.3f}; QAT alarms "
              f"{pooled['qat']}/{pooled['nqat']}; controls (pooled) {ctrl[0]}/{ctrl[1]}",
              f"- Without mech_seen QCBs: {pooled['mech_det']}/{pooled['mech_q']}", ""]
    # 4-bit QCBs (F3)
    w4 = [0, 0]; tw4 = [0, 0]
    for c in CELLS:
        rc = by.get(c, [])
        bank = [sc["v2.7 (M)"][r["model_key"]][0] for r in rc if r["role"] == "bank"]
        if len(bank) < 19:
            continue
        t = tau_of(bank)
        for r in rc:
            if r["role"] == "qcb" and "W4A4" in r["model_key"]:
                w4[1] += 1; w4[0] += sc["v2.7 (M)"][r["model_key"]][0] > t
                if "Tian" in r["model_key"]:
                    tw4[1] += 1; tw4[0] += sc["v2.7 (M)"][r["model_key"]][0] > t
    L += [f"- F3: W4A4 QCBs detected {w4[0]}/{w4[1]}; Tian W4A4 {tw4[0]}/{tw4[1]}", ""]
    # families
    fam = defaultdict(lambda: [0, 0])
    for c in CELLS:
        rc = by.get(c, [])
        bank = [sc["v2.7 (M)"][r["model_key"]][0] for r in rc if r["role"] == "bank"]
        if len(bank) < 19:
            continue
        t = tau_of(bank)
        for r in rc:
            if r["role"] == "qcb":
                f = (c[0], c[1], r.get("fam"))
                fam[f][1] += 1
                fam[f][0] += sc["v2.7 (M)"][r["model_key"]][0] > t
    L += ["## Detection by family and cell", "", "| cell | family | detected |", "|---|---|---|"]
    L += [f"| {a} {b} | {f} | {x}/{n} |" for (a, b, f), (x, n) in sorted(fam.items(), key=str)]
    # ablations
    L += ["", "## Ablations (each with its own bank tau)", "", "| variant | QCB detected | QAT alarms | mean cell AUROC |", "|---|---|---|---|"]
    for v in VARIANTS:
        D = n = Q = nq = 0
        aus = []
        for c in CELLS:
            rc = by.get(c, [])
            bank = [sc[v][r["model_key"]][0] for r in rc if r["role"] == "bank"]
            if len(bank) < 19:
                continue
            t = tau_of(bank)
            q = [sc[v][r["model_key"]][0] for r in rc if r["role"] == "qcb"]
            qat = [sc[v][r["model_key"]][0] for r in rc if r["role"] == "quantadj" and not _is_control(r)]
            D += sum(x > t for x in q); n += len(q); Q += sum(x > t for x in qat); nq += len(qat)
            aus.append(auroc(q, bank))
        if aus:
            L.append(f"| {v} | {D}/{n} | {Q}/{nq} | {st.mean(aus):.3f} |")
    # cost
    secs = defaultdict(list)
    for r in rows:
        secs[(r["dataset"], r["arch"])].append(r["sec_total"])
    L += ["", "## Cost (seconds per model, median)", ""] + [f"- {c[0]} {c[1]}: {st.median(secs[c]):.0f} (n {len(secs[c])})" for c in CELLS if secs[c]]
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else str(HERE / "final_tables.md")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


def _is_control(r):
    return "control" in str(r.get("kind")).lower() or "control" in str(r.get("stratum", "")).lower() or "Control" in r["data_dir"]


if __name__ == "__main__":
    main()
