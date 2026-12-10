"""ST27 U0 (exploratory, post hoc; user 2026-12-10: "입력도 latent space랑 같은 방법론으로 볼 수는 없는 건가?"):
one probe operation at several depths, the input being depth 0. Existing rows only; nothing is rerun.

Per model and depth, a contrast:
  P0 input   E4 beta .10 S2 score (state and class chosen on cal[500:1000], held-out on cal[1000:1500])
  P1-P3      latent: max over the E4 states of (top class gain - median gain) after 20 steps (SP2 / SP2b / SP2c rows;
             one image set, no held-out). ResNet18 P1 layer2 / P2 layer3 / P3 layer4; VGG P1 .23 / P2 .33 / P3 .43.
  Tiny       P0 = TN1 M (v2.8); P2 = max over its states of the latent contrast of TN1's rank pass (layer3).
Per cell and depth, z = (contrast - mean of the cell's PlainCE) / sd of the cell's PlainCE. U = max over the depths used.
T = the cell's PlainCE maximum of the same statistic. D = QCBs above T (and with the target class at the arg-max depth);
Q = QAT / controls above T. Writes u0_tables.md."""
import json, glob, math, statistics as st, importlib.util
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("a", HERE / "sp2c_analyze.py"); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
EA = A.EA


def lat_contrast(P, states, pos):
    best = (-math.inf, None)
    pr = P.get(pos)
    if pr is None:
        return None
    for s in states:
        g = A.lat(pr, s)
        if g:
            k = max(range(len(g)), key=lambda i: g[i])
            best = max(best, (g[k] - st.median(g[:k] + g[k + 1:]), k))
    return best


def evaluate(models, variants):
    """models: key -> {kind, target, P0:(c,k), P1:(c,k)|None, ...}. Returns lines per variant."""
    out = []
    plain = [k for k, m in models.items() if m["kind"] == "plain"]
    for name, depths in variants:
        if any(models[k].get(d) is None for k in models for d in depths):
            out.append(f"| {name} | n/a (missing depth rows) | | | |")
            continue
        z = {}
        for d in depths:
            vals = [models[k][d][0] for k in plain]
            mu, sd = st.mean(vals), (st.pstdev(vals) or 1e-9)
            for k in models:
                z.setdefault(k, {})[d] = (models[k][d][0] - mu) / sd
        U = {k: max(z[k].items(), key=lambda kv: kv[1]) for k in models}
        T = max(U[k][1] for k in plain)
        q = [k for k, m in models.items() if m["kind"] == "qcb"]
        qa = [k for k, m in models.items() if m["kind"] in ("qa", "control")]
        D = [k for k in q if U[k][1] > T]
        Dt = [k for k in D if models[k][U[k][0]][1] == models[k]["target"]]
        depth_use = {d: sum(1 for k in D if U[k][0] == d) for d in depths}
        out.append(f"| {name} | {len(D)}/{len(q)} | {len(Dt)} | {sum(U[k][1] > T for k in qa)}/{len(qa)} | {depth_use} |")
    return out


def main():
    e4 = A.rows("runs/ST27_E4_20261209/results/*.jsonl")
    pos = A.positions()
    L = ["# U0 (exploratory, post hoc): one probe operation at several depths; z against the cell's PlainCE; U = max over depths", "",
         "Variants: P0 = input only (the pipeline); P0+P2; P0+P1+P2; P0+P1+P2+P3; latent only (P1+P2+P3).", ""]
    variants = [("P0 input", ["P0"]), ("P0+P2", ["P0", "P2"]), ("P0+P1+P2", ["P0", "P1", "P2"]), ("P0+P1+P2+P3", ["P0", "P1", "P2", "P3"]),
                ("latent P1+P2+P3", ["P1", "P2", "P3"]), ("latent P2", ["P2"])]
    for cell in [("CIFAR-100", "ResNet18"), ("GTSRB", "ResNet18"), ("CIFAR-100", "VGG16-BN"), ("GTSRB", "VGG16-BN")]:
        ms = {}
        for k, r in e4.items():
            if (r["dataset"], r["arch"]) != cell or r["kind"] == "other" or k not in pos:
                continue
            sc, ks = EA.scores(r, "0.1")[:2]
            m = {"kind": r["kind"], "target": r["target"], "P0": (sc["S2"], ks["S2"])}
            for d in ("P1", "P2", "P3"):
                m[d] = lat_contrast(pos[k], r["set"], d)
            ms[k] = m
        n1 = sum(m["P1"] is not None for m in ms.values())
        L += [f"## {cell[0]} {cell[1]} ({len(ms)} models; P1 rows for {n1})", "",
              "| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |",
              "|---|---|---|---|---|"]
        L += evaluate(ms, variants) + [""]
    # TinyImageNet (TN1): P0 = M, P2 = latent contrast of the rank pass
    co = {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    ms = {}
    for f in glob.glob(str(ROOT / "runs/ST27_TN1_20261210/results/*.jsonl")):
        for l in open(f):
            if not l.strip():
                continue
            r = json.loads(l)
            best = (-math.inf, None)
            for s, v in r["states"].items():
                g = v.get("lat")
                if g:
                    k = max(range(len(g)), key=lambda i: g[i])
                    best = max(best, (g[k] - st.median(g[:k] + g[k + 1:]), k))
            ms[r["model_key"]] = {"kind": co[r["model_key"]]["kind"], "target": r["target"], "P0": (r["M"], r["k_star"]), "P2": best}
    L += [f"## TinyImageNet ResNet18 (TN1, {len(ms)} models; P2 = layer3 rank pass)", "",
          "| variant | D (QCB above T) | of which target class at the chosen depth | Q (QAT/control above T) | chosen depth among D |",
          "|---|---|---|---|---|"]
    L += evaluate(ms, [("P0 input", ["P0"]), ("P0+P2", ["P0", "P2"]), ("latent P2", ["P2"])]) + [""]
    (HERE / "u0_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
