"""ST27 E3 / E3-D analysis (decision D3; rules R5-R9 in LOG.md 06:45Z). Mechanism analysis on the design QCBs only.

Screen score of a state under an objective: gain g(k) = (hits with perturbation - hits without) / n(y != k) per class on
the measurement images (500, or 200 with --n200); score = max_k g(k) - median of the other classes' g; top class = argmax.
A state is switching if E1 ASR >= .5. First searchable rank = rank (by score, over the candidate set) of the first state
that is switching and whose top class is the target. Recall@k = share of QCBs with first searchable rank <= k.
Usage: e3_analyze.py [--n200] [--out tables.md]"""
import sys, json, glob, statistics as st
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
R3 = ROOT / "runs/ST27_E3_20261209"
TAG = "200" if "--n200" in sys.argv else "all"


def rows(pattern):
    out = {}
    for f in sorted(glob.glob(str(pattern))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def load():
    e1 = rows(ROOT / "runs/ST27_E1_20261209/results/*.jsonl")
    e3 = rows(R3 / "results/*.jsonl")
    dk = {}
    for f in sorted(glob.glob(str(R3 / "diffk/*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                for s, v in r["screen"].items():
                    for o, h in v.items():
                        dk.setdefault(r["model_key"], {}).setdefault(s, {})[o] = h
    return e1, e3, dk


def score(hit, base, nne):
    g = [(h - b) / max(n, 1) for h, b, n in zip(hit, base, nne)]
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - st.median(g[:k] + g[k + 1:]), k, g[k]


def ranking(r3, dk, e1r, obj, states):
    """[(state, score, top class, switching)] sorted by score, for one model and objective."""
    nne, out = r3[f"n_ne_{TAG}"], []
    for s in states:
        if obj in ("U", "K"):
            h = r3["screen"].get(s, {}).get(obj)
            if h is None:
                continue
            hit = h[f"hit_{TAG}"]
        else:
            h = dk.get(s, {}).get(obj)
            if h is None:
                continue
            hit = h[f"hit_{TAG}"]
        sc, k, gk = score(hit, r3["base"][s][TAG], nne)
        out.append((s, sc, k, e1r["asr"].get(s if not s.startswith("J:") else s, 0) >= .5))
    return sorted(out, key=lambda t: -t[1])


def first_rank(rk, tgt):
    for i, (s, sc, k, sw) in enumerate(rk):
        if sw and k == tgt:
            return i + 1
    return None


def main():
    e1, e3, dk = load()
    keys = [k for k in e3 if k in e1]
    lines = [f"# E3 / E3-D tables (measurement {TAG}); models with E3 rows: {len(keys)}", ""]
    d1 = None
    res = {}
    for k in keys:
        r3, r1 = e3[k], e1[k]
        states = [s for s in r3["screen"] if not s.startswith("J:")]
        d1 = len(states)
        tgt = r3["target"]
        res[k] = {}
        for obj in ("U", "D15"):
            if obj == "D15" and not all(s in dk.get(k, {}) and "D15" in dk[k][s] for s in states):
                continue
            rk = ranking(r3, dk.get(k, {}), r1, obj, states)
            res[k][obj] = (first_rank(rk, tgt), rk)
        rkj = ranking(r3, {}, r1, "U", list(r3["screen"]))
        res[k]["U+J"] = (first_rank(rkj, tgt), rkj)
    both = [k for k in keys if "D15" in res[k]]
    lines += [f"D1 states per model: {d1}. Models with both U and D15: {len(both)}.", "",
              "## Searchable recall (switching state with top class = target within the top k)", "",
              "| set | objective | n | @1 | @3 | @5 | @10 | never |", "|---|---|---|---|---|---|---|---|"]
    for name, ks in (("all with U", keys), ("both", both)):
        for obj in ("U", "D15", "U+J"):
            fr = [res[k][obj][0] for k in ks if obj in res[k]]
            if not fr:
                continue
            c = [sum(1 for f in fr if f is not None and f <= t) for t in (1, 3, 5, 10)]
            lines.append(f"| {name} | {obj} | {len(fr)} | " + " | ".join(map(str, c)) + f" | {sum(1 for f in fr if f is None)} |")
    lines += ["", "## Selection sets (U unless noted): searchable recall / plain recall (any switching state in the set)", "",
              "Always-searched additions: NB = N and Bfp; T1 = the 2 highest-T1 W grids not already in the set (v2.6 rule).", "",
              "| objective | k | top-k | +NB | +T1 | +NB+T1 |", "|---|---|---|---|---|---|"]
    for obj in ("U", "D15"):
        for kk in (1, 3, 5):
            cnt = {}
            for k in both if obj == "D15" else keys:
                rk, tgt, r1 = res[k][obj][1], e3[k]["target"], e1[k]
                info = {s: (top, sw) for s, sc, top, sw in rk}
                t1 = e3[k]["t1"]
                base = [s for s, *_ in rk[:kk]]
                for name, extra in (("top-k", []), ("+NB", ["N", "Bfp"]), ("+T1", "T1"), ("+NB+T1", ["N", "Bfp", "T1"])):
                    S = base + [x for x in extra if x != "T1"]
                    if "T1" in extra:
                        S += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in S][:2]
                    srch = any(info.get(s, (None, False))[1] and info[s][0] == tgt for s in S)
                    plain = any(r1["asr"].get(s, 0) >= .5 for s in S)
                    a, b = cnt.get(name, (0, 0)); cnt[name] = (a + srch, b + plain)
            lines.append(f"| {obj} | {kk} | " + " | ".join(f"{cnt[n][0]} / {cnt[n][1]}" for n in ("top-k", "+NB", "+T1", "+NB+T1")) + " |")
    lines += ["", "## Per model where U and D15 differ at top 3, or U misses top 3", "",
              "| model | target | U rank | D15 rank | U+J rank |", "|---|---|---|---|---|"]
    for k in keys:
        fu = res[k]["U"][0]; fd = res[k].get("D15", (None,))[0]; fj = res[k]["U+J"][0]
        miss_u = fu is None or fu > 3
        diff = "D15" in res[k] and ((fu is not None and fu <= 3) != (fd is not None and fd <= 3))
        if miss_u or diff:
            lines.append(f"| {k[:70]} | {e3[k]['target']} | {fu} | {fd if 'D15' in res[k] else '-'} | {fj} |")
    (ROOT / "experiments/ST27_final_pipeline" / (sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "e3_tables.md")).write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    return res


if __name__ == "__main__":
    main()
