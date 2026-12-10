"""ST27 SP1 analysis (prediction_SP1.md): two-stage class search simulated with the pre-search rows and the E4 beta .10 gains.
For pre-search steps n, candidates m, random others r: per state, C = top-m classes by the pre-search gain after n steps,
R = r other classes (seeded), A = C + R; k_s = argmax over C of the E4 selection gain, contrast against the median over A;
s* = argmax; M = held-out gain of k* minus the median held-out gain over A \\ k*. Per cell T = the PlainCE maximum."""
import json, glob, random, hashlib, statistics as st, importlib.util
from collections import defaultdict
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)


def auroc(p, n):
    return sum((a > b) + .5 * (a == b) for a in p for b in n) / max(len(p) * len(n), 1)


def m_sub(e4r, pre, n, m, r, key):
    per = e4r["res"]["0.1"]["states"]
    best = None
    for s in e4r["set"]:
        g = pre[s][str(n)]
        K = len(g)
        C = sorted(range(K), key=lambda i: -g[i])[:m]
        rest = [i for i in range(K) if i not in C]
        rng = random.Random(int(hashlib.sha256(f"{key}|{s}".encode()).hexdigest(), 16) % (1 << 32))
        A = C + rng.sample(rest, min(r, len(rest)))
        gs = per[s]["gsel"]
        k = max(C, key=lambda i: gs[i])
        c = gs[k] - st.median([gs[j] for j in A if j != k]) if len(A) > 1 else gs[k]
        if best is None or c > best[0]:
            best = (c, k, s, A)
    _, k, s, A = best
    gh = per[s]["gho"]
    return (gh[k] - st.median([gh[j] for j in A if j != k]) if len(A) > 1 else gh[k]), k


def main():
    e4 = {json.loads(l)["model_key"]: json.loads(l) for f in glob.glob(str(ROOT / "runs/ST27_E4_20261209/results/*.jsonl")) for l in open(f) if l.strip()}
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_SP1_20261210/results/*.jsonl"))) for l in open(f) if l.strip()]
    cells = sorted({(r["dataset"], r["arch"]) for r in rows})
    L = [f"# SP1 tables: {len(rows)} models ({sum(r['kind'] == 'qcb' for r in rows)} QCB), cells {cells}", ""]
    full = {r["model_key"]: EA.scores(e4[r["model_key"]], "0.1") for r in rows}

    def evaluate(score):
        D = Q = nq = 0; aus = []
        for c in cells:
            rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
            pl = [score[r["model_key"]] for r in rc if r["kind"] == "plain"]
            if not pl:
                continue
            T = max(pl)
            q = [score[r["model_key"]] for r in rc if r["kind"] == "qcb"]
            D += sum(x > T for x in q); nq += len(q)
            Q += sum(score[r["model_key"]] > T for r in rc if r["kind"] in ("qa", "control"))
            aus.append(auroc(q, pl))
        return D, nq, Q, st.mean(aus)
    D, nq, Q, au = evaluate({k: v[0]["S2"] for k, v in full.items()})
    L += ["| variant | QCB above T | QAT/control above T | mean cell AUROC | target in candidates at full s* | search cost vs full (K=100 / K=200) |",
          "|---|---|---|---|---|---|", f"| full (E4 β .10, S2) | {D}/{nq} | {Q} | {au:.3f} | — | 1 / 1 |"]
    for n in (5, 10, 20):
        for m in (5, 10, 20):
            for r in (0, 10):
                sc = {}
                rec = []
                for row in rows:
                    k = row["model_key"]
                    sc[k] = m_sub(e4[k], row["pre"], n, m, r, k)[0]
                    if row["kind"] == "qcb":
                        per = e4[k]["res"]["0.1"]["states"]
                        sstar = max(per, key=lambda s: EA.contrast(per[s]["gsel"])[0])
                        g = row["pre"][sstar][str(n)]
                        rec.append(row["target"] in sorted(range(len(g)), key=lambda i: -g[i])[:m])
                D, nq, Q, au = evaluate(sc)
                cost = lambda K: (K * n + (m + r) * 60) / (K * 60)
                L.append(f"| n {n}, m {m}, r {r} | {D}/{nq} | {Q} | {au:.3f} | {sum(rec)}/{len(rec)} | {cost(100):.2f} / {cost(200):.2f} |")
    secs = [r["sec"] for r in rows]
    L += ["", f"Pre-search seconds per model (20 steps, all classes, 9 states): median {st.median(secs):.0f}"]
    (HERE / "sp1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
