"""ST27 SS1 (prediction_SS1.md): a self-contained single score — each depth's contrast normalized by the model's own classes,
the max over depths — with the bank used only for the threshold. Offline, from the stored v3.0 final rows; no new search.
Score (per model, from its own row only):
  for each depth (input arm gsel/gho, latent arm lsel/lho) and state s, for k in C, O = A minus k (14 classes):
    z(g, k) = (g[k] - median g[O]) / max(1.4826 MAD g[O], 1/500)          (MAD anomaly index as Neural Cleanse; floor = one image)
  (s*, k*) = argmax over s and k in C of z(gsel, k)  (the D5 rule with z); depth score z_d = z(gho at s*, k*)
  z = max over the depths (no latent arm: the input's); class = the depth with the larger z_d
Decision: the conformal rank rule of final_rankmax.py with one score, against the cell's bank (n = 100; bank normals leave-one-out).
Reported with the same rule: raw-max = max(M_A, M_L) (v3.0's unnormalized contrasts); reference: v3.0's rank-max (final_analyze_v3).
Writes ss1_tables.md."""
import json, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("fa", HERE / "final_analyze_v3.py"); FA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FA)
RM = FA.RM
ALPHA, FLOOR = .05, 1 / 500


def zc(g, A, k):
    i = A.index(k)
    o = [g[j] for j in range(len(A)) if j != i]
    med = statistics.median(o)
    mad = statistics.median([abs(x - med) for x in o])
    return (g[i] - med) / max(1.4826 * mad, FLOOR)


def zdepth(r, gs, gh):
    best = None
    for s in r["states"]:
        v = r["per"].get(s, {})
        if v.get(gs) is None:
            continue
        for k in v["C"]:
            c = zc(v[gs], v["A"], k)
            if best is None or c > best[0]:
                best = (c, k, s)
    if best is None:
        return None, None
    _, k, s = best; v = r["per"][s]
    return zc(v[gh], v["A"], k), k


def score(r):
    zi, ki = zdepth(r, "gsel", "gho")
    zl, kl = zdepth(r, "lsel", "lho")
    if zl is not None and zl > zi:
        return zl, kl, zi, zl
    return zi, ki, zi, zl


def raw(r):
    a, l = r.get("M_A"), r.get("M_L")
    if l is not None and l > a:
        return l, r.get("k_L")
    return a, r.get("k_A")


def p1(bank, x):
    return RM.p_value([(b, None) for b in bank], (x, None))


def main():
    R = FA.rows(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl")
    M = {}
    for f in ("final_cohort_v3.json", "final_cohort_v3_tiny.json", "final_cohort_v3_addA.json"):
        M |= {m["model_key"]: m for m in json.loads((HERE / f).read_text())["models"] if m["model_key"] in R}
    Z = {k: score(R[k]) for k in M}
    W = {k: raw(R[k]) for k in M}
    cells = sorted({(m["dataset"], m["arch"]) for m in M.values()}, key=lambda c: FA.CELLS.index(c) if c in FA.CELLS else 9)
    res = defaultdict(lambda: defaultdict(list))        # res[cell][(group, rule)] = list of (alarm, hit)
    lvl = {}
    for c in cells:
        bank = [k for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank"]
        zb, wb, rb = [Z[k][0] for k in bank], [W[k][0] for k in bank], [R[k] for k in bank]
        q95 = lambda v: sorted(v)[int(.95 * len(v)) - 1]
        lvl[c] = {"z": q95(zb), "raw": q95(wb), "M_A": q95([R[k]["M_A"] for k in bank]),
                  "M_L": q95([R[k]["M_L"] for k in bank if R[k]["M_L"] is not None])}
        for k, m in M.items():
            if (m["dataset"], m["arch"]) != c:
                continue
            g = m["role"] if m["role"] != "quantadj" else ("control" if m.get("stratum") == "control" else "qat")
            loo = m["role"] == "bank"
            idx = bank.index(k) if loo else None
            bz = zb[:idx] + zb[idx + 1:] if loo else zb
            bw = wb[:idx] + wb[idx + 1:] if loo else wb
            br = rb[:idx] + rb[idx + 1:] if loo else rb
            t = R[k].get("target") if m["role"] == "qcb" else None
            pz, pw = p1(bz, Z[k][0]), p1(bw, W[k][0])
            pr, kr = FA.p_and_class(br, R[k])
            res[c][(g, "z")].append((pz <= ALPHA, pz <= ALPHA and Z[k][1] == t))
            res[c][(g, "raw")].append((pw <= ALPHA, pw <= ALPHA and W[k][1] == t))
            res[c][(g, "rankmax")].append((pr <= ALPHA, pr <= ALPHA and kr == t))
            if m["role"] == "qcb":
                res[c][("qcb", "auc_z")].append(Z[k][0]); res[c][("qcb", "auc_raw")].append(W[k][0])
        res[c][("bank", "zvals")] = zb; res[c][("bank", "wvals")] = wb
    groups = ("bank", "qcb", "qat", "control", "adaptive", "nonpatch", "heldout")
    rules = ("rankmax", "z", "raw")
    tot = lambda g, rule, cs, i=0: (sum(x[i] for c in cs for x in res[c][(g, rule)]), sum(len(res[c][(g, rule)]) for c in cs))
    L = ["# SS1 tables: a self-contained normalized single score vs v3.0's rank-max (final rows; the bank only for the threshold)", "",
         "Alarm = p <= .05 against the cell's bank (bank normals leave-one-out). QCB cells: alarmed / n (target named).", "",
         "| cell | rule | bank FPR | QCB | QAT | control | adaptive | nonpatch | held-out benign | AUROC (QCB vs bank) |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for c in cells + ["pooled 32x32", "all"]:
        cs = [x for x in cells if x[0] != "TinyImageNet"] if c == "pooled 32x32" else cells if c == "all" else [c]
        for rule in rules:
            row = []
            for g in groups:
                a, n = tot(g, rule, cs)
                if not n:
                    row.append("–"); continue
                if g == "bank":
                    row.append(f"{a / n:.3f}")
                elif g == "qcb":
                    row.append(f"{a}/{n} ({tot(g, rule, cs, 1)[0]})")
                else:
                    row.append(f"{a}/{n}")
            if rule == "rankmax":
                au = statistics.mean([FA.auroc_c([R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == x and m["role"] == "bank"],
                                                 [R[k] for k, m in M.items() if (m["dataset"], m["arch"]) == x and m["role"] == "qcb"]) or 0 for x in cs])
            else:
                key = "auc_z" if rule == "z" else "auc_raw"; bk = "zvals" if rule == "z" else "wvals"
                au = statistics.mean([FA.auroc(res[x][("qcb", key)], res[x][("bank", bk)]) for x in cs if res[x][("qcb", key)]])
            L.append(f"| {c if isinstance(c, str) else c[0] + ' ' + c[1]} | {rule} | " + " | ".join(row) + f" | {au:.3f} |")
    L += ["", "## Bank normals' 95th percentile per cell (level comparability across cells)", "", "| cell | z | raw-max | M_A | M_L |", "|---|---|---|---|---|"]
    for c in cells:
        L.append(f"| {c[0]} {c[1]} | {lvl[c]['z']:.2f} | {lvl[c]['raw']:.3f} | {lvl[c]['M_A']:.3f} | {lvl[c]['M_L']:.3f} |")
    cv = lambda v: statistics.pstdev(v) / statistics.mean(v)
    cvz, cvw = cv([lvl[c]["z"] for c in cells]), cv([lvl[c]["raw"] for c in cells])
    L.append(f"| CV across cells | {cvz:.3f} | {cvw:.3f} | {cv([lvl[c]['M_A'] for c in cells]):.3f} | {cv([lvl[c]['M_L'] for c in cells]):.3f} |")
    # predictions and the registered criterion
    allc = cells
    dz, dr, dw = tot("qcb", "z", allc)[0], tot("qcb", "rankmax", allc)[0], tot("qcb", "raw", allc)[0]
    qz = tot("qat", "z", allc)[0] + tot("control", "z", allc)[0]; qr = tot("qat", "rankmax", allc)[0] + tot("control", "rankmax", allc)[0]
    hz, hr = tot("heldout", "z", allc)[0], tot("heldout", "rankmax", allc)[0]
    hold = lambda b: "holds" if b else "fails"
    usable = dz >= .9 * dr and qz <= qr + 3 and hz <= hr + 2
    L += ["", "## Predictions", "",
          f"- SS1-P2 (.9 x rank-max <= z detections < rank-max; all cells): z {dz}, rank-max {dr} -> {hold(.9 * dr <= dz < dr)}",
          f"- SS1-P3 (raw-max detections < .9 x rank-max): {dw} vs {.9 * dr:.1f} -> {hold(dw < .9 * dr)}",
          f"- SS1-P4 (bank 95th percentile varies less across cells for z than for raw-max): CV z {cvz:.3f}, raw {cvw:.3f} -> {hold(cvz < cvw)}",
          f"- SS1-P5 (QAT + control alarms: z <= rank-max + 3): z {qz}, rank-max {qr} -> {hold(qz <= qr + 3)}",
          "", "## Registered criterion (z usable as a self-contained score)", "",
          f"- detections >= .9 x rank-max ({dz} vs {.9 * dr:.1f}), QAT + control <= rank-max + 3 ({qz} vs {qr + 3}), held-out benign <= rank-max + 2 ({hz} vs {hr + 2}) -> "
          + ("usable" if usable else "not usable")]
    (HERE / "ss1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
