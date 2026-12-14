"""ST27 QS1 analysis (prediction_QS1.md): QS-P0 sanity, QS-P1 (switch location), QS-P2 (a50 / s50).
Usage: qs1_analyze.py [out.md]   (default experiments/ST27_final_pipeline/qs1_tables.md)"""
import sys, json, glob, statistics
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RUN = ROOT / "runs/ST27_QS1_20261214"
ALPHAS = (0., .25, .5, .6, .7, .8, .9, .95, 1.)
GROUPS = ["stem", "layer1", "layer2", "layer3", "layer4", "linear"]


def rows(part):
    out = {}
    for f in sorted(glob.glob(str(RUN / part / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def x50(points):
    """First x where y reaches .5, linear interpolation; 1.01 if never."""
    prev = None
    for x, y in points:
        if y >= .5:
            if prev is None or prev[1] >= .5:
                return x
            (x0, y0) = prev
            return round(x0 + (.5 - y0) * (x - x0) / (y - y0), 3)
        prev = (x, y)
    return 1.01


def main(out=HERE / "qs1_tables.md"):
    co = {m["model_key"]: m for m in json.loads((HERE / "qs1_cohort.json").read_text())["models"]}
    P, Lc = rows("partial"), rows("loc")
    L = [f"# ST27 QS1 tables ({len(P)} partial rows of {len(co)}, {len(Lc)} loc rows of {sum(m['loc'] for m in co.values())})", ""]
    # QS-P0 and partial-trigger curves
    L += ["## Partial trigger (lib:iao8 ASR; F ASR at alpha 1 in the last column)", "",
          "| model | group | clean acc F / Q | " + " | ".join(f"a={a:g}" for a in ALPHAS) + " | sides (lib:iao8) | a50 | s50 | F ASR a=1 | P0 |",
          "|---|---|---|" + "---|" * len(ALPHAS) + "---|---|---|---|---|"]
    a50s, s50s, p0 = {"tiny": [], "32x32": []}, {"tiny": [], "32x32": []}, {}
    for k, m in co.items():
        if k not in P:
            continue
        r = P[k]; q, f = r["res"]["lib:iao8"], r["res"]["F"]
        sides = sorted(((eval(n.split("=")[1]), v) for n, v in q.items() if n.startswith("side=")))
        a50 = x50([(a, q[f"alpha={a:g}"]) for a in ALPHAS]); s50 = x50(sides)
        ok = q["alpha=1"] >= .90 and f["alpha=1"] <= .10
        p0[k] = ok
        if ok:
            a50s[m["group"]].append(a50); s50s[m["group"]].append(s50)
        L.append(f"| {k[:40]} | {m['group']} | {f['clean_acc']:.3f} / {q['clean_acc']:.3f} | " + " | ".join(f"{q[f'alpha={a:g}']:.2f}" for a in ALPHAS)
                 + " | " + " ".join(f"{s:.2f}:{v:.2f}" for s, v in sides) + f" | {a50} | {s50} | {f['alpha=1']:.3f} | {'ok' if ok else 'FAIL'} |")
    L += ["", f"- QS-P0: {sum(p0.values())}/{len(p0)} pass" + (f"; failing: {[k for k, v in p0.items() if not v]}" if not all(p0.values()) else "")]
    # QS-P1
    L += ["", "## Switch location (part loc; ASR >= .5 = switches)", "",
          "| model | group | W state (ASR on 200) | W only-" + " / ".join(GROUPS) + " | W all-but-stem | A only-" + " / ".join(GROUPS) + " | A all-but-layer1 |",
          "|---|---|---|---|---|---|---|"]
    stem = {"tiny": [], "32x32": []}
    for k, m in co.items():
        if k not in Lc:
            continue
        r = Lc[k]
        stem[m["group"]].append(r["W"]["only-stem"]["asr"] >= .5)
        L.append(f"| {k[:40]} | {m['group']} | {r['w_state']} ({r['w_state_asr200']:.2f}) | " + " / ".join(f"{r['W'][f'only-{g}']['asr']:.2f}" for g in GROUPS)
                 + f" | {r['W']['all-but-stem']['asr']:.2f} | " + " / ".join(f"{r['A'][f'only-{g}']['asr']:.2f}" for g in GROUPS) + f" | {r['A']['all-but-layer1']['asr']:.2f} |")
    L += ["", "## Predictions", ""]
    nt, n3 = len(stem["tiny"]), len(stem["32x32"])
    if nt == 2 and n3 == 5:
        ht, h3 = sum(stem["tiny"]), sum(stem["32x32"])
        L.append(f"- QS-P1: W only-stem switches in {ht}/2 TinyImageNet RTQ (>= 1) and {h3}/5 32x32 (<= 1) -> {'holds' if ht >= 1 and h3 <= 1 else 'fails'}")
    else:
        L.append(f"- QS-P1: not judged yet (loc rows: TinyImageNet {nt}/2, 32x32 {n3}/5)")
    if len(a50s["tiny"]) and len(a50s["32x32"]) and len(P) == len(co):
        mt, m3 = statistics.median(a50s["tiny"]), statistics.median(a50s["32x32"])
        L.append(f"- QS-P2: median a50 TinyImageNet {mt:.3f} (>= .85, n {len(a50s['tiny'])}), 32x32 {m3:.3f} (<= .70, n {len(a50s['32x32'])}) -> "
                 f"{'holds' if mt >= .85 and m3 <= .70 else 'fails'}")
        L.append(f"- s50 (reported): median TinyImageNet {statistics.median(s50s['tiny']):.3f}, 32x32 {statistics.median(s50s['32x32']):.3f}")
    else:
        L.append(f"- QS-P2: not judged yet ({len(P)}/{len(co)} partial rows)")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
