"""ST27 B1 analysis (prediction_B1.md). Writes b1_tables.md.

Scores follow ST21: raw_score, higher = more suspicious; ERROR / UNSUPPORTED / missing = -inf (never alarms).
Normal sets: plain (PlainCE design normals), qa+control, all (plain + qa + control; the 2 Adam/AdamW "other" are left out).
P1  matched-state AUROC, oracle-Q view: per cell and Q state s, QCB views in s vs normal views in s; pooled over (cell, s) with
    weight = number of QCB views in s (pairs with no normal view in s are skipped and counted). Also the cell-averaged AUROC of
    QCB Q-view scores (max over own views) vs all normal Q views, and the same for the F view.
P2  Spearman rho over (design QCB, own preset) pairs between the Q-view MM-BD score in lib:<preset> and E1b's mean target
    margin in the full deployment m(D) (also Delta = m(D) - m(F), and ASR(D)). Grid QCBs have no library preset and are left out.
P3  share of QCBs whose Q-view MM-BD score (max over own views) is above the cell's PlainCE maximum (Q views), by family:
    Tian 8-bit (INT8-qnnpack), Ma, QuEST."""
import json, glob, math, statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
DETS = ("mmbd", "ban", "spd")


def sc(r):
    v = r.get("raw_score")
    return float(v) if r.get("status") == "VALID" and v is not None and math.isfinite(v) else -math.inf


def auroc(pos, neg):
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / max(len(pos) * len(neg), 1) if pos and neg else float("nan")


def ranks(x):
    o = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]:
            j += 1
        for t in range(i, j + 1):
            r[o[t]] = (i + j) / 2
        i = j + 1
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    ma, mb = st.mean(ra), st.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    den = math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))
    return num / den if den else float("nan")


def fam(k, recipe):
    for f in ("QuANTI", "QuEST", "Tian", "Ma"):
        if f in k:
            return "Tian-8" if f == "Tian" and recipe == "INT8-qnnpack" else f
    return "?"


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_B1_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
    rows = [r for r in rows if r["kind"] != "other"]
    sets = {"plain": {"plain"}, "qa+control": {"qa", "control"}, "all": {"plain", "qa", "control"}}
    cells = sorted({(r["dataset"], r["arch"]) for r in rows})
    L = [f"# B1 tables: {len({r['model_key'] for r in rows})} models, {len(rows)} detector rows", ""]
    status = defaultdict(int)
    for r in rows:
        status[(r["det"], r.get("status"))] += 1
    L += ["Statuses: " + ", ".join(f"{d} {s} {n}" for (d, s), n in sorted(status.items())), ""]
    # P1 matched-state AUROC (Q view) and cell AUROCs
    L += ["## P1: oracle-Q matched-state AUROC (and cell-averaged AUROCs)", "",
          "| detector | normals | matched-state AUROC (Q) | skipped (cell, state) | cell-avg AUROC Q (QCB max own view vs normal views) | cell-avg AUROC F |",
          "|---|---|---|---|---|---|"]
    res = {}
    for det in DETS:
        rd = [r for r in rows if r["det"] == det]
        for nm, ks in sets.items():
            num = den = 0.0
            skipped = 0
            aq, af = [], []
            for c in cells:
                rc = [r for r in rd if (r["dataset"], r["arch"]) == c]
                qv = defaultdict(list); nv = defaultdict(list)
                for r in rc:
                    if r["view"] == "Q":
                        (qv if r["kind"] == "qcb" else nv if r["kind"] in ks else defaultdict(list))[r["state"]].append(sc(r))
                for s, pos in qv.items():
                    if not nv.get(s):
                        skipped += 1
                        continue
                    a = auroc(pos, nv[s])
                    num += a * len(pos); den += len(pos)
                qmax = defaultdict(lambda: -math.inf)
                for r in rc:
                    if r["view"] == "Q" and r["kind"] == "qcb":
                        qmax[r["model_key"]] = max(qmax[r["model_key"]], sc(r))
                negq = [sc(r) for r in rc if r["view"] == "Q" and r["kind"] in ks]
                aq.append(auroc(list(qmax.values()), negq))
                af.append(auroc([sc(r) for r in rc if r["view"] == "F" and r["kind"] == "qcb"],
                                [sc(r) for r in rc if r["view"] == "F" and r["kind"] in ks]))
            m = num / den if den else float("nan")
            res[(det, nm)] = m
            aqv = [x for x in aq if x == x]; afv = [x for x in af if x == x]
            L.append(f"| {det} | {nm} | {m:.3f} | {skipped} | {st.mean(aqv):.3f} | {st.mean(afv):.3f} |")
    L += ["", "- P1 (each detector < .90 against PlainCE, matched-state): " +
          ", ".join(f"{d} {res[(d, 'plain')]:.3f}" for d in DETS) + " -> " +
          ("holds" if all(res[(d, 'plain')] < .90 for d in DETS) else "fails for " + ", ".join(d for d in DETS if res[(d, 'plain')] >= .90)),
          "- P1 second part (PlainCE-only vs all within ±.05): " +
          ", ".join(f"{d} {res[(d, 'plain')] - res[(d, 'all')]:+.3f}" for d in DETS), ""]
    # P2
    e1b = defaultdict(dict)
    for f in glob.glob(str(ROOT / "runs/ST27_E1b_20261209/results/*.jsonl")):
        for l in open(f):
            if not l.strip():
                continue
            r = json.loads(l)
            mF = st.mean(r["res"]["F"]["margin"])
            for p in r["presets"]:
                cs = r["res"][p]["cells"]
                dcell = "Q|recipe|full"   # E1b named cell D (e1b_analyze.cells)
                e1b[r["model_key"]][p] = {"mD": st.mean(cs[dcell]["margin"]), "delta": st.mean(cs[dcell]["margin"]) - mF,
                                          "asr": cs[dcell]["asr"]}
    pairs = []
    for r in rows:
        if r["det"] == "mmbd" and r["view"] == "Q" and r["kind"] == "qcb" and r["state"].startswith("lib:"):
            p = r["state"][4:]
            if p in e1b.get(r["model_key"], {}):
                pairs.append((sc(r), e1b[r["model_key"]][p]))
    fin = [(s, e) for s, e in pairs if math.isfinite(s)]
    L += ["## P2: Q-view MM-BD score vs switched-on strength (E1b, own preset)", "",
          f"- pairs {len(pairs)} (finite scores {len(fin)})",
          f"- Spearman rho(score, m(D)) {spearman([s for s, _ in fin], [e['mD'] for _, e in fin]):.3f}; "
          f"rho(score, Delta) {spearman([s for s, _ in fin], [e['delta'] for _, e in fin]):.3f}; "
          f"rho(score, ASR) {spearman([s for s, _ in fin], [e['asr'] for _, e in fin]):.3f}  (predicted rho(m(D)) >= .3)", ""]
    # P3
    L += ["## P3: Q-view MM-BD detection rate (above the cell's PlainCE maximum) by family", "", "| family | detected |", "|---|---|"]
    det_by = defaultdict(lambda: [0, 0])
    for c in cells:
        rc = [r for r in rows if r["det"] == "mmbd" and (r["dataset"], r["arch"]) == c and r["view"] == "Q"]
        T = max([sc(r) for r in rc if r["kind"] == "plain"], default=math.inf)
        qmax = defaultdict(lambda: -math.inf); rec = {}
        for r in rc:
            if r["kind"] == "qcb":
                qmax[r["model_key"]] = max(qmax[r["model_key"]], sc(r)); rec[r["model_key"]] = r["recipe"]
        for k, v in qmax.items():
            f = fam(k, rec[k])
            det_by[f][1] += 1; det_by[f][0] += v > T
    L += [f"| {f} | {a}/{n} ({a / n:.0%}) |" for f, (a, n) in sorted(det_by.items())]
    t8, ma, qe = det_by["Tian-8"], det_by["Ma"], det_by["QuEST"]
    rate = lambda x: x[0] / x[1] if x[1] else float("nan")
    L += ["", f"- P3 (Tian-8 rate > Ma and > QuEST): {rate(t8):.2f} vs {rate(ma):.2f}, {rate(qe):.2f} -> "
          f"{'holds' if rate(t8) > rate(ma) and rate(t8) > rate(qe) else 'fails'}"]
    (HERE / "b1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
