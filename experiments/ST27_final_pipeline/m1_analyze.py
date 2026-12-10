"""ST27 M1 analysis (prediction_M1.md), written before the results were read. Writes m1_tables.md.

Per (model, state, arm): S2 pick (state fixed, so: class chosen on cal[500:1000], contrast on cal[1000:1500]);
hit = picked class == true target; ct = held-out contrast of the target class.
Models enter P1-P4 and P6 only if the unit state has ASR >= .5; P5 uses models whose comp ASR < .5."""
import sys, json, glob, statistics as st
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"


def contrast_at(g, k):
    return g[k] - st.median(g[:k] + g[k + 1:])


def pick(r):
    gs = r["gsel"]
    k = max(range(len(gs)), key=lambda i: contrast_at(gs, i))
    return k, contrast_at(r["gho"], k)


def depth(row):
    s = max(row["unit_stage"])
    if row["arch"] == "VGG16-BN":
        return "shallow" if s <= 13 else ("deep" if s > 23 else "middle")
    return "shallow" if s <= 1 else ("deep" if s >= 4 else "middle")


def frac(xs):
    return f"{sum(xs)}/{len(xs)}" + (f" ({sum(xs) / len(xs):.0%})" if xs else "")


def med(xs):
    return f"{st.median(xs):.3f}" if xs else "-"


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "runs/ST27_M1_20261210/results/*.jsonl")
    rows = [json.loads(l) for f in sorted(glob.glob(src)) for l in open(f) if l.strip()]
    A = ("IN", "L2", "L3")
    R = {}
    for r in rows:
        t = r["target"]
        R[r["model_key"]] = {s: {a: (pick(r["res"][s][a])[0] == t, contrast_at(r["res"][s][a]["gho"], t), pick(r["res"][s][a])[1])
                                 for a in A} for s in r["res"]}
    valid = [r for r in rows if r["asr"]["unit"]["asr"] >= .5]
    L = [f"# M1 tables: {len(rows)} models ({len(valid)} with unit-state ASR >= .5)", ""]

    def split(state, rs):
        up, down = {"hit": [], "ct": []}, {"hit": [], "ct": []}
        for r in rs:
            for a in ("L2", "L3"):
                h, ct, _ = R[r["model_key"]][state][a]
                d = down if r["downstream"][a] else up
                d["hit"].append(h); d["ct"].append(ct)
        return up, down

    up, down = split("unit", valid)
    L += ["## P1 (unit state, latent pairs)", "",
          f"- upstream: hit {frac(up['hit'])}, median ct {med(up['ct'])}  (predicted hit <= 30 %, ct <= .05)",
          f"- downstream: hit {frac(down['hit'])}, median ct {med(down['ct'])}  (predicted hit >= 75 %)", ""]
    for a in ("L2", "L3"):
        u = [R[r["model_key"]]["unit"][a] for r in valid if not r["downstream"][a]]
        d = [R[r["model_key"]]["unit"][a] for r in valid if r["downstream"][a]]
        L.append(f"  - {a}: upstream hit {frac([x[0] for x in u])} ct {med([x[1] for x in u])}; "
                 f"downstream hit {frac([x[0] for x in d])} ct {med([x[1] for x in d])}")
    L += ["", "## P2 (unit state, IN hit by depth)", ""]
    for g in ("shallow", "middle", "deep"):
        xs = [R[r["model_key"]]["unit"]["IN"] for r in valid if depth(r) == g]
        L.append(f"- {g}: hit {frac([x[0] for x in xs])}, median ct {med([x[1] for x in xs])}")
    tian = [r for r in valid if r["family"] == "Tian"]
    L += ["", "## P3 (unit state, Tian only, IN ct by depth)", ""]
    for g in ("shallow", "middle", "deep"):
        xs = [R[r["model_key"]]["unit"]["IN"][1] for r in tian if depth(r) == g]
        L.append(f"- Tian {g}: n {len(xs)}, median IN ct {med(xs)}")
    L += ["", "## P4 (unit state, L3 vs IN target contrast)", ""]
    dn = [R[r["model_key"]]["unit"]["L3"][1] > R[r["model_key"]]["unit"]["IN"][1] for r in valid if r["downstream"]["L3"]]
    upx = [R[r["model_key"]]["unit"]["IN"][1] > R[r["model_key"]]["unit"]["L3"][1] for r in valid if not r["downstream"]["L3"]]
    L += [f"- downstream of L3: L3 ct > IN ct in {frac(dn)}  (predicted >= 60 %)",
          f"- upstream of L3: IN ct > L3 ct in {frac(upx)}  (predicted >= 80 %)",
          f"- Tian only, downstream of L3: {frac([R[r['model_key']]['unit']['L3'][1] > R[r['model_key']]['unit']['IN'][1] for r in tian if r['downstream']['L3']])}; "
          f"upstream: IN > L3 in {frac([R[r['model_key']]['unit']['IN'][1] > R[r['model_key']]['unit']['L3'][1] for r in tian if not r['downstream']['L3']])}", ""]
    off = [r for r in rows if r["asr"]["comp"]["asr"] < .5]
    L += ["## P5 (comp state, control; models with comp ASR < .5)", ""]
    for a in A:
        L.append(f"- {a}: hit {frac([R[r['model_key']]['comp'][a][0] for r in off])}, median ct {med([R[r['model_key']]['comp'][a][1] for r in off])}  (predicted hit <= 20 %)")
    up6, down6 = split("own", valid)
    L += ["", "## P6 (own state, latent pairs)", "",
          f"- upstream: hit {frac(up6['hit'])}, median ct {med(up6['ct'])}  (predicted <= 30 %)",
          f"- downstream: hit {frac(down6['hit'])}, median ct {med(down6['ct'])}  (predicted >= 75 %)",
          f"- own-state IN: shallow hit {frac([R[r['model_key']]['own']['IN'][0] for r in valid if depth(r) == 'shallow'])}, "
          f"deep hit {frac([R[r['model_key']]['own']['IN'][0] for r in valid if depth(r) == 'deep'])}", ""]
    L += ["## Per model (target ct; * = picked class is the target)", "",
          "| model | family | unit(s) | depth | ASR unit/comp/own | unit IN | unit L2 | unit L3 | comp IN | comp L3 | own IN | own L2 | own L3 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    order = {"shallow": 0, "middle": 1, "deep": 2}
    for r in sorted(rows, key=lambda r: (r["arch"], order[depth(r)], r["family"], r["model_key"])):
        x = R[r["model_key"]]
        c = lambda s, a: f"{x[s][a][1]:.3f}{'*' if x[s][a][0] else ''}"
        asr = "/".join(f"{r['asr'][s]['asr']:.2f}" for s in ("unit", "comp", "own"))
        L.append(f"| {r['model_key'][:34]} | {r['family']} | {','.join(r['units'])[:28]} | {depth(r)} | {asr} | {c('unit', 'IN')} | {c('unit', 'L2')} | "
                 f"{c('unit', 'L3')} | {c('comp', 'IN')} | {c('comp', 'L3')} | {c('own', 'IN')} | {c('own', 'L2')} | {c('own', 'L3')} |")
    secs = {}
    for r in rows:
        for n, v in r["sec"].items():
            secs.setdefault(n, []).append(v)
    L += ["", "Seconds per model (median, 3 states): " + ", ".join(f"{n} {st.median(v):.0f}" for n, v in secs.items())]
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "m1_tables.md"
    out.write_text("\n".join(L) + "\n")
    if len(sys.argv) <= 2:
        print("\n".join(L))


if __name__ == "__main__":
    main()
