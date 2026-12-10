"""ST27 SP1 + SP2 combined analysis (prediction_SP2.md), written before the SP2 rows were read.
Candidates per state from the latent pre-rank (SP2, after s latent steps), the input pre-search (SP1, after n steps), or their
union; plus r random other classes (seeded) for the median; the full 60-step input gains of the computed classes come from
E4 (beta .10). Same scoring as v2.7 restricted to the computed classes. Cells: those with SP2 rows (ResNet18, K >= 43)."""
import json, glob, random, hashlib, statistics as st, importlib.util
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)


def rows(p):
    return {json.loads(l)["model_key"]: json.loads(l) for f in sorted(glob.glob(str(ROOT / p))) for l in open(f) if l.strip()}


def top(g, m):
    return sorted(range(len(g)), key=lambda i: -g[i])[:m]


def score(e4r, cand_of, r, key):
    per = e4r["res"]["0.1"]["states"]
    best = None
    for s in e4r["set"]:
        C = cand_of(s)
        if C is None:
            return None
        K = len(per[s]["gsel"])
        rest = [i for i in range(K) if i not in C]
        rng = random.Random(int(hashlib.sha256(f"{key}|{s}".encode()).hexdigest(), 16) % (1 << 32))
        A = C + rng.sample(rest, min(r, len(rest)))
        gs = per[s]["gsel"]
        k = max(C, key=lambda i: gs[i])
        c = gs[k] - st.median([gs[j] for j in A if j != k])
        if best is None or c > best[0]:
            best = (c, k, s, A)
    _, k, s, A = best
    gh = per[s]["gho"]
    return gh[k] - st.median([gh[j] for j in A if j != k]), k


def main():
    e4 = rows("runs/ST27_E4_20261209/results/*.jsonl")
    sp1 = rows("runs/ST27_SP1_20261210/results/*.jsonl")
    sp2 = rows("runs/ST27_SP2_20261210/results/*.jsonl")
    keys = [k for k in sp2 if k in sp1]
    cells = sorted({(sp2[k]["dataset"], sp2[k]["arch"]) for k in keys})
    L = [f"# SP1+SP2 tables: {len(keys)} models with both pre-searches ({sum(sp2[k]['kind'] == 'qcb' for k in keys)} QCB), cells {cells}", ""]

    def evaluate(sc):
        D = Q = nq = 0; aus = []
        for c in cells:
            kc = [k for k in keys if (sp2[k]["dataset"], sp2[k]["arch"]) == c and sc.get(k) is not None]
            pl = [sc[k] for k in kc if sp2[k]["kind"] == "plain"]
            q = [sc[k] for k in kc if sp2[k]["kind"] == "qcb"]
            if not pl:
                continue
            T = max(pl)
            D += sum(x > T for x in q); nq += len(q)
            Q += sum(sc[k] > T for k in kc if sp2[k]["kind"] in ("qa", "control"))
            aus.append(sum((a > b) + .5 * (a == b) for a in q for b in pl) / max(len(q) * len(pl), 1))
        return D, nq, Q, st.mean(aus) if aus else float("nan")
    full = {k: EA.scores(e4[k], "0.1")[0]["S2"] for k in keys}
    D, nq, Q, au = evaluate(full)
    L += ["| candidates | QCB above T | QAT/control above T | mean cell AUROC | target in candidates at full s* |", "|---|---|---|---|---|",
          f"| full (all classes) | {D}/{nq} | {Q} | {au:.3f} | — |"]
    variants = []
    for s_lat in ("20", "60"):
        for m in (5, 10):
            variants.append((f"latent {s_lat} steps top {m}", lambda k, s, m=m, sl=s_lat: None if sp2[k]["pre_latent"].get(s) is None else top(sp2[k]["pre_latent"][s][sl], m)))
    for n in ("10",):
        for m in (5, 10):
            variants.append((f"input pre {n} steps top {m}", lambda k, s, m=m, n=n: top(sp1[k]["pre"][s][n], m)))
    for m in (5, 10):
        variants.append((f"union: latent 60 top {m} + input pre 10 top {m}", lambda k, s, m=m: None if sp2[k]["pre_latent"].get(s) is None else
                         sorted(set(top(sp2[k]["pre_latent"][s]["60"], m)) | set(top(sp1[k]["pre"][s]["10"], m)))))
    for name, cand in variants:
        for r in (10,):
            sc, rec = {}, []
            for k in keys:
                out = score(e4[k], lambda s, k=k: cand(k, s), r, k)
                sc[k] = None if out is None else out[0]
                if sp2[k]["kind"] == "qcb":
                    per = e4[k]["res"]["0.1"]["states"]
                    sstar = max(per, key=lambda s: EA.contrast(per[s]["gsel"])[0])
                    C = cand(k, sstar)
                    rec.append(C is not None and sp2[k]["target"] in C)
            D, nq, Q, au = evaluate(sc)
            L.append(f"| {name}, r {r} | {D}/{nq} | {Q} | {au:.3f} | {sum(rec)}/{len(rec)} |")
    t = [sp2[k]["sec"] for k in keys]
    L += ["", f"Latent pre-rank seconds per model (9 states, all classes, 60 steps, includes state building): median {st.median(t):.0f}",
          f"Input pre-search seconds per model (SP1, 20 steps): median {st.median([sp1[k]['sec'] for k in keys]):.0f}"]
    (HERE / "sp_combo_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
