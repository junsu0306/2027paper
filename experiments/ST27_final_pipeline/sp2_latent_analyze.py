"""ST27 SP2 latent-only analysis (prediction_SP2.md addendum V), written before the VGG rows were read.
Candidates per state = top m classes of the cached latent pre-rank after `steps` (default the configuration chosen on the
ResNet18 cells: 20 steps, m 5) + r = 10 random other classes (seeded); a state without a latent rank uses all classes.
The full 60-step input gains of the computed classes come from E4 (beta .10); scoring as v2.7. Per cell T = PlainCE max.
Also: per QCB, whether the full pipeline's picked class k* is among the candidates at the full s*."""
import sys, json, glob, random, hashlib, statistics as st, importlib.util
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def top(g, m):
    return sorted(range(len(g)), key=lambda i: -g[i])[:m]


def score(e4r, lat, key, m, steps, r=10):
    per = e4r["res"]["0.1"]["states"]
    best = None
    for s in e4r["set"]:
        K = len(per[s]["gsel"])
        C = top(lat[s][steps], m) if lat.get(s) else list(range(K))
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
    return gh[k] - st.median([gh[j] for j in A if j != k])


def main():
    e4 = rows("runs/ST27_E4_20261209/results/*.jsonl")
    run = sys.argv[sys.argv.index("--run") + 1] if "--run" in sys.argv else "runs/ST27_SP2_20261210/results"
    sp2 = rows(run + "/*.jsonl")
    cells = sorted({(r["dataset"], r["arch"]) for r in sp2.values()})
    L = ["# SP2 latent-only tables (latent top m + 10 random; full input gains from E4)", "",
         "| cell | variant | QCB above T | QAT/control above T | AUROC | full k* in candidates at full s* | states without latent rank |",
         "|---|---|---|---|---|---|---|"]
    for c in cells:
        ks = [k for k, r in sp2.items() if (r["dataset"], r["arch"]) == c]
        if not any(sp2[k]["kind"] == "plain" for k in ks):      # cell still running: no PlainCE yet
            L.append(f"| {c[0]} {c[1]} | (incomplete: {len(ks)} rows, no PlainCE yet) | | | | | |")
            continue
        for name, fn in [("full", None)] + [(f"latent {sl} steps top {m}", (sl, m)) for sl in ("20", "60") for m in (3, 5, 10)]:
            if fn is None:
                S = {k: EA.scores(e4[k], "0.1")[0]["S2"] for k in ks}
                rec = "—"; miss = "—"
            else:
                S = {k: score(e4[k], sp2[k]["pre_latent"], k, fn[1], fn[0]) for k in ks}
                hit = []
                for k in ks:
                    if sp2[k]["kind"] != "qcb":
                        continue
                    per = e4[k]["res"]["0.1"]["states"]
                    s = max(per, key=lambda q: EA.contrast(per[q]["gsel"])[0]); kk = EA.contrast(per[s]["gsel"])[1]
                    lat = sp2[k]["pre_latent"].get(s)
                    hit.append(lat is None or kk in top(lat[fn[0]], fn[1]))
                rec = f"{sum(hit)}/{len(hit)}"
                miss = sum(1 for k in ks for s in e4[k]["set"] if not sp2[k]["pre_latent"].get(s))
            pl = [S[k] for k in ks if sp2[k]["kind"] == "plain"]
            q = [S[k] for k in ks if sp2[k]["kind"] == "qcb"]
            qa = [S[k] for k in ks if sp2[k]["kind"] in ("qa", "control")]
            T = max(pl)
            au = sum((a > b) + .5 * (a == b) for a in q for b in pl) / (len(q) * len(pl))
            L.append(f"| {c[0]} {c[1]} | {name} | {sum(x > T for x in q)}/{len(q)} | {sum(x > T for x in qa)}/{len(qa)} | {au:.3f} | {rec} | {miss} |")
    secs = {}
    for r in sp2.values():
        secs.setdefault((r["dataset"], r["arch"]), []).append(r["sec"])
    L += ["", "Latent pre-rank seconds per model (9 states, all classes, 60 steps incl. state building): " +
          ", ".join(f"{a} {b} {st.median(v):.0f}" for (a, b), v in sorted(secs.items()))]
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else str(HERE / "sp2_latent_tables.md")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
