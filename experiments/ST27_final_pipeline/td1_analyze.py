"""ST27 TD1 analysis (prediction_TD1.md), written before any TD1 row was read. Writes td1_tables.md."""
import json, glob, statistics as st
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
CFG = ["c0", "c1", "c2", "c3", "c4", "c5"]


def f(v):
    return "—" if v is None else f"{v:.2f}"


def main():
    rows = [json.loads(l) for p in sorted(glob.glob(str(ROOT / "runs/ST27_TD1_20261210/results/*.jsonl"))) for l in open(p) if l.strip()]
    tn1 = {}
    for p in glob.glob(str(ROOT / "runs/ST27_TN1_20261210/results/*.jsonl")):
        for l in open(p):
            if l.strip():
                r = json.loads(l); tn1[r["model_key"]] = r
    L = [f"# TD1 tables: {len(rows)} rows", ""]
    verdict = {}
    for grp in ("tiny_qcb", "ref_qcb"):
        rs = [r for r in rows if r["td1"] == grp]
        L += [f"## {grp} ({len(rs)})", "",
              "| model | target | s_on | ASR(s_on) | s_on in TN1 set | G_full (ASR_S, F_keep) | G_.10 | G_.25 | " + " | ".join(CFG) + " |",
              "|---|---|---|---|---|---|---|---|" + "---|" * len(CFG)]
        A = B = C = D = 0
        close = {c: 0 for c in CFG[1:]}
        for r in rs:
            s = r["s_on"]; x = r["res"][s]; t = str(r["target"])
            g10 = x.get("G_0.1", {}).get("gain"); g25 = x.get("G_0.25", {}).get("gain"); gf = x["G_full"]
            cs = {c: x[c][t] if c in x else None for c in CFG}
            inset = (s in tn1[r["model_key"]]["set"]) if r["model_key"] in tn1 else None
            L.append(f"| {r['model_key'][-24:]} | {t} | {s[:28]} | {r['asr_on']:.2f} | {inset} | {gf['gain']:.2f} ({gf['asr_S']:.2f}, {gf['f_keep']:.2f}) | "
                     f"{f(g10)} | {f(g25)} | " + " | ".join(f(cs[c]) for c in CFG) + " |")
            A += r["switch_max"] < .5
            B += gf["gain"] < .3 and r["switch_max"] >= .5
            C += g10 is not None and g10 < .3 and gf["gain"] >= .3
            if g10 is not None and g10 >= .3 and cs["c0"] < .5 * g10:
                D += 1
                for c in CFG[1:]:
                    close[c] += cs[c] is not None and cs[c] >= .5 * g10
        n = len(rs)
        verdict[grp] = (n, A, B, C, D, close, sum(1 for r in rs if (r["res"][r["s_on"]].get("G_0.1", {}).get("gain") or 0) >= .3),
                        sum(1 for r in rs if (lambda x, t: x.get("G_0.1", {}).get("gain") is not None and x["c0"][t] >= .5 * x["G_0.1"]["gain"])(r["res"][r["s_on"]], str(r["target"]))))
        L += ["", f"- counts over {n}: A (max ASR - clean target rate < .5) {A}; B (G_full < .3 although a state switches) {B}; C (G_.10 < .3 with G_full >= .3) {C}; "
                  f"D (G_.10 >= .3 and c0 < .5 G_.10) {D}; among D, configs reaching .5 G_.10: {close}", ""]
    if "tiny_qcb" in verdict and "ref_qcb" in verdict:
        n, A, B, C, D, close, g10ok, _ = verdict["tiny_qcb"]
        rn, _, _, _, _, _, rg10ok, rc0ok = verdict["ref_qcb"]
        most = (n + 1) // 2
        L += ["## Decision rules (Tiny; most = at least half)", "",
              f"- A state space: {'holds' if A >= most else 'does not hold'} ({A}/{n})",
              f"- B score definition / F condition: {'holds' if B >= most else 'does not hold'} ({B}/{n})",
              f"- C budget: {'holds' if C >= most and rg10ok >= 4 else 'does not hold'} (Tiny {C}/{n}; references with G_.10 >= .3: {rg10ok}/{rn})",
              f"- D search: {'holds' if D >= most else 'does not hold'} ({D}/{n}); closing configs (>= half of D): "
              f"{[c for c, v in close.items() if D and v >= (D + 1) // 2]}",
              f"- references with c0 >= .5 G_.10: {rc0ok}/{rn}", "",
              "## Predictions", "",
              f"- P-A (A does not hold, a state switches for >= 9/10): {n - A}/{n}",
              f"- P-B (G_full >= .3 and F_keep >= .6 for >= 7/10): "
              f"{sum(1 for r in rows if r['td1'] == 'tiny_qcb' and r['res'][r['s_on']]['G_full']['gain'] >= .3 and r['res'][r['s_on']]['G_full']['f_keep'] >= .6)}/{n}",
              f"- P-C (G_.10 >= .3 for >= 7/10 Tiny and >= 4/6 references): Tiny {g10ok}/{n}, references {rg10ok}/{rn}",
              f"- P-D (D holds for Tiny; references c0 >= .5 G_.10 for >= 4/6; c5 closes, c1 does not): see above", ""]
    # normals and the rise per config
    L += ["## Normals: max gain over tested classes and states, per config", "", "| model | group | " + " | ".join(CFG) + " |", "|---|---|" + "---|" * len(CFG)]
    rise = {g: {c: [] for c in CFG[1:]} for g in ("tiny_normal", "ref_normal", "tiny_qcb", "ref_qcb")}
    for r in rows:
        if r["td1"].endswith("normal"):
            mx = {c: max([max(x[c].values()) for x in r["res"].values() if c in x], default=None) for c in CFG}
            L.append(f"| {r['model_key'][-24:]} | {r['td1']} | " + " | ".join(f(mx[c]) for c in CFG) + " |")
        else:
            x = r["res"][r["s_on"]]; t = str(r["target"])
            mx = {c: x[c][t] if c in x else None for c in CFG}
        for c in CFG[1:]:
            if mx[c] is not None and mx["c0"] is not None:
                rise[r["td1"]][c].append(mx[c] - mx["c0"])
    L += ["", "## Median rise over c0 (target gain for QCBs; max gain for normals)", "", "| group | " + " | ".join(CFG[1:]) + " |", "|---|" + "---|" * 5]
    for g, d in rise.items():
        L.append(f"| {g} | " + " | ".join(f(st.median(v)) if v else "—" for v in d.values()) + " |")
    (HERE / "td1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
