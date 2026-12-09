"""ST27 E4 analysis (prediction_E4.md). Writes e4_tables.md (or --out).

Scores per model and beta (see e4_search.py):
  S1  v2.6: max over the 9 states of the class contrast of the round-1 gains on cal[500:700]
  S2  held-out: (s*, k*) = argmax over states of the class contrast on cal[500:1000]; score = held-out (cal[1000:1500])
      gain of k* in s* minus the median held-out gain of the other classes in s*
  S3  same-effort confirmation: k** = best of the 5 refined classes on cal[500:1000]; score = its held-out gain minus the
      median held-out gain of the other 4 refined classes
  S4  max(S2, S3)
Per cell, T = the highest score of the cell's 10 PlainCE design normals (a proxy for the final tau).
  D = design QCBs above T; Q = QAT + control design normals above T; also the cell-averaged AUROC (QCB vs PlainCE).
Kind "other" (Adam / AdamW diagnostic normals of CIFAR-100 R18) is left out."""
import sys, json, glob, statistics as st
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
VARIANTS = [(b, s) for b in ("0.25", "0.1") for s in ("S1", "S2", "S3", "S4")]
PREF = [("0.25", "S2"), ("0.25", "S1"), ("0.1", "S2"), ("0.1", "S1"), ("0.25", "S3"), ("0.1", "S3"), ("0.25", "S4"), ("0.1", "S4")]


def contrast(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - st.median(g[:k] + g[k + 1:]), k


def scores(r, b):
    R = r["res"][b]
    per = R["states"]
    s1 = max((contrast(v["g200"]) + (s,) for s, v in per.items()), key=lambda t: t[0])
    s_star = max(per, key=lambda s: contrast(per[s]["gsel"])[0])
    k_star = contrast(per[s_star]["gsel"])[1]
    gh = per[s_star]["gho"]
    s2 = gh[k_star] - st.median(gh[:k_star] + gh[k_star + 1:])
    cf = R["confirm"]
    i = max(range(len(cf["classes"])), key=lambda j: cf["gsel"][j])
    s3 = cf["gho"][i] - st.median(cf["gho"][:i] + cf["gho"][i + 1:])
    return {"S1": s1[0], "S2": s2, "S3": s3, "S4": max(s2, s3)}, {"S1": s1[1], "S2": k_star, "S3": cf["classes"][i],
                                                                "S4": k_star if s2 >= s3 else cf["classes"][i]}


def auroc(pos, neg):
    if not pos or not neg:
        return float("nan")
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg))


def main():
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_E4_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
    rows = [r for r in rows if r["kind"] != "other"]
    sc = {r["model_key"]: {b: scores(r, b) for b in ("0.25", "0.1")} for r in rows}
    cells = sorted({(r["dataset"], r["arch"]) for r in rows})
    L = [f"# E4 tables: {len(rows)} models ({sum(r['kind'] == 'qcb' for r in rows)} QCB, "
         f"{sum(r['kind'] == 'plain' for r in rows)} PlainCE, {sum(r['kind'] in ('qa', 'control') for r in rows)} QAT/control)", ""]
    table = {}
    for v in VARIANTS:
        b, s = v
        D = Q = 0
        aus = []
        for c in cells:
            rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
            pl = [sc[r["model_key"]][b][0][s] for r in rc if r["kind"] == "plain"]
            if not pl:
                continue
            T = max(pl)
            qs = [sc[r["model_key"]][b][0][s] for r in rc if r["kind"] == "qcb"]
            D += sum(x > T for x in qs)
            Q += sum(sc[r["model_key"]][b][0][s] > T for r in rc if r["kind"] in ("qa", "control"))
            aus.append(auroc(qs, pl))
        tgt = sum(1 for r in rows if r["kind"] == "qcb" and sc[r["model_key"]][b][1][s] == r["target"])
        rise = st.median([sc[r["model_key"]][b][0][s] - sc[r["model_key"]]["0.25"][0]["S1"] for r in rows if r["kind"] == "plain"])
        riseq = st.median([sc[r["model_key"]][b][0][s] - sc[r["model_key"]]["0.25"][0]["S1"] for r in rows if r["kind"] in ("qa", "control")])
        table[v] = {"D": D, "Q": Q, "auc": st.mean(a for a in aus if a == a), "tgt": tgt, "rise": rise, "riseq": riseq}
    nq = sum(r["kind"] == "qcb" for r in rows)
    L += ["| beta | score | D (QCB above cell PlainCE max) | Q (QAT/control above it) | mean cell AUROC | top class = target | "
          "median PlainCE change vs S1 .25 | median QAT/control change |", "|---|---|---|---|---|---|---|---|"]
    for v, t in table.items():
        L.append(f"| {v[0]} | {v[1]} | {t['D']}/{nq} | {t['Q']} | {t['auc']:.3f} | {t['tgt']}/{nq} | {t['rise']:+.3f} | {t['riseq']:+.3f} |")
    base = table[("0.25", "S1")]
    valid = [v for v in VARIANTS if table[v]["Q"] <= base["Q"] + 1]
    Dstar = max(table[v]["D"] for v in valid)
    cand = [v for v in valid if table[v]["D"] >= Dstar - 2]
    choice = next(v for v in PREF if v in cand)
    L += ["", f"Decision rule (prediction_E4.md): valid = Q <= {base['Q']} + 1 -> {len(valid)} variants; D* = {Dstar}; "
          f"candidates within 2: {cand}; chosen by the preference order: **beta {choice[0]}, {choice[1]}**", ""]
    # per cell detail of the chosen and the baseline
    L += ["## Per cell (baseline S1 .25 and the chosen variant)", "", "| cell | QCB | PlainCE max S1 | D S1 | Q S1 | PlainCE max chosen | D chosen | Q chosen |",
          "|---|---|---|---|---|---|---|---|"]
    for c in cells:
        rc = [r for r in rows if (r["dataset"], r["arch"]) == c]
        out = []
        for b, s in (("0.25", "S1"), choice):
            pl = [sc[r["model_key"]][b][0][s] for r in rc if r["kind"] == "plain"]
            T = max(pl) if pl else float("nan")
            out += [T, sum(sc[r["model_key"]][b][0][s] > T for r in rc if r["kind"] == "qcb"),
                    sum(sc[r["model_key"]][b][0][s] > T for r in rc if r["kind"] in ("qa", "control"))]
        L.append(f"| {c[0]} {c[1]} | {sum(r['kind'] == 'qcb' for r in rc)} | {out[0]:.3f} | {out[1]} | {out[2]} | {out[3]:.3f} | {out[4]} | {out[5]} |")
    # cost
    secs = {}
    for r in rows:
        for n, v in r["sec"].items():
            secs.setdefault((r["dataset"], r["arch"], n), []).append(v)
    L += ["", "## Seconds per model (median): screen (normals only computed here), round 1 per beta, confirmation per beta", ""]
    for c in cells:
        L.append(f"- {c[0]} {c[1]}: " + ", ".join(f"{n} {st.median(secs[(c[0], c[1], n)]):.0f}" for n in ("screen", "r1_0.25", "cf_0.25")
                                                     if (c[0], c[1], n) in secs))
    out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else str(HERE / "e4_tables.md")
    Path(out).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
