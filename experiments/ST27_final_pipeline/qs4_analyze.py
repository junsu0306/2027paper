"""ST27 QS4 analysis (prediction_QS4.md). Usage: qs4_analyze.py [out.md]"""
import sys, json, glob, statistics
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RUN = ROOT / "runs/ST27_QS4_20261214"
ALPHAS = (1, 2, 4, 8)
STRENGTHS = (0., .5, .7, .8, .9, 1.)


def rows():
    d = {}
    for f in sorted(glob.glob(str(RUN / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def a50(res):
    prev = None
    for t in STRENGTHS:
        y = res[f"t={t:g}"]
        if y >= .5:
            if prev is None or prev[1] >= .5:
                return t
            return round(prev[0] + (.5 - prev[1]) * (t - prev[0]) / (y - prev[1]), 3)
        prev = (t, y)
    return 1.01


def main(out=HERE / "qs4_tables.md"):
    R = rows()
    L = [f"# ST27 QS4 tables ({len(R)} of 17 models)", ""]
    for var in ("WA", "W", "A"):
        L += [f"## Variant {var}: a50 / ASR at t = 1 / clean accuracy / largest class share, per alpha", "",
              "| model | group | F a50 (ASR t=1) | " + " | ".join(f"a={a}" for a in ALPHAS) + " |", "|---|---|---|" + "---|" * len(ALPHAS)]
        for k, r in sorted(R.items(), key=lambda kv: (kv[1]["group"], kv[0])):
            f = r["F"]
            fcol = f"{a50(f)} ({f['t=1']:.2f})" if r["kind"] == "qcb" else f"acc {f['clean_acc']:.2f}"
            cells = []
            for a in ALPHAS:
                x = r["res"][f"{var}/a={a}"]
                if r["kind"] == "qcb":
                    cells.append(f"{a50(x)} / {x['t=1']:.2f} / {x['clean_acc']:.2f} / {x['max_class_share']:.2f}")
                else:
                    cells.append(f"– / – / {x['clean_acc']:.2f} / {x['max_class_share']:.2f}")
            L.append(f"| {k[:36]} | {r['group']} | {fcol} | " + " | ".join(cells) + " |")
        L.append("")
    T = [r for r in R.values() if r["group"] == "tiny"]
    N = [r for r in R.values() if r["group"] == "tiny_normal"]
    L += ["## Predictions", ""]
    if len(T) == 10:
        p0 = sum(r["res"]["WA/a=1"]["t=1"] >= .8 for r in T)
        L.append(f"- QS4-P0: WA a=1 ASR(t=1) >= .80 in {p0}/10 (>= 8) -> {'holds' if p0 >= 8 else 'fails'}")
        m4 = statistics.median(a50(r["res"]["WA/a=4"]) for r in T)
        lower = sum(a50(r["res"]["WA/a=4"]) < a50(r["res"]["WA/a=1"]) for r in T)
        L.append(f"- QS4-P1: median a50 at WA a=4 {m4:.3f} (<= .70); a50(a=4) < a50(a=1) in {lower}/10 (>= 7) -> {'holds' if m4 <= .70 and lower >= 7 else 'fails'}")
        L.append("- medians of a50 over the 10 (WA): " + ", ".join(f"a={a} {statistics.median(a50(r['res'][f'WA/a={a}']) for r in T):.3f}" for a in ALPHAS))
    else:
        L.append(f"- QS4-P0/P1: not judged yet ({len(T)}/10 TinyImageNet QuEST-8 rows)")
    if len(N) == 4:
        ok = sum(r["res"]["WA/a=4"]["clean_acc"] >= .45 and r["res"]["WA/a=4"]["max_class_share"] <= .15 for r in N)
        L.append(f"- QS4-P2: TinyImageNet normals at WA a=4 with acc >= .45 and largest class share <= .15: {ok}/4 -> {'holds' if ok == 4 else 'fails'}")
    else:
        L.append(f"- QS4-P2: not judged yet ({len(N)}/4 normal rows)")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main(*(sys.argv[1:2]))
