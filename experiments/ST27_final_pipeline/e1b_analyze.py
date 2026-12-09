"""ST27 E1b analysis (prediction_E1b.md). Writes e1b_tables.md.

Named cells: D = Q|recipe|full; W = Q|stored|off (iao) or Q|recipe|off; BN = F|recipe|off (iao); A = F|stored|full (iao) or
F|recipe|full; side (A+BN) = F|recipe|full; round-only = F|stored|round (iao) or F|recipe|round; clip-only likewise.
Mean-margin decomposition (exact): Delta = mD - mF = dW + dSide + I2; iao: Delta = dW + dBN + dA + I3."""
import json, glob, re, statistics as st
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"


def mean(v):
    return sum(v) / len(v)


def family(r):
    m = re.search(r"(Ma|Tian|QuANTI|QuEST)", r["model_key"])
    return m.group(1) if m else r["fam"]


def cells(p):
    iao = p.startswith("iao")
    c = {"D": "Q|recipe|full", "W": "Q|stored|off" if iao else "Q|recipe|off", "side": "F|recipe|full",
         "A": "F|stored|full" if iao else "F|recipe|full", "round": f"F|{'stored' if iao else 'recipe'}|round",
         "clip": f"F|{'stored' if iao else 'recipe'}|clip"}
    if iao:
        c["BN"] = "F|recipe|off"
    return c


OWN = {"W4A4-EFRAP": ["efrap4"], "INT8-fbgemm": ["fbgemm8"], "INT8-qnnpack": ["qnnpack8"], "IAO-W4A4": ["iao4"],
       "IAO-W8A8": ["iao8"], "QuANTI-fake-W8+W4": ["quanti8", "quanti4"], "QuANTI-fake-W4": ["quanti4"]}


def posthoc(pairs, e1):
    """Added after the results (not predicted): the QCB's own deployment, and the sign of the interaction."""
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from qcbobs import env
    L = ["", "## Post hoc (after the results): own deployment and the sign of the interaction", ""]
    rec = {}
    for k in {q["key"] for q in pairs} | {k for k in e1}:
        info = json.loads((env.DATA / data_dir(k) / "info.json").read_text())
        rec[k] = info["recipe"]
    groups, per_qcb = {}, {}
    for q in pairs:
        own = OWN.get(rec[q["key"]], [])
        if q["p"] in own:
            groups.setdefault((q["fam"], q["arch"]), []).append(q)
            per_qcb[q["key"]] = per_qcb.get(q["key"], False) or max(q["asr"]["W"], q["asr"]["side"]) >= .5
    L += ["Own preset (the model's target recipe): pairs where the W cell / the activation-side cell reaches ASR .5.", "",
          "| fam | arch | own pairs | W | side | neither |", "|---|---|---|---|---|---|"]
    for (fm, ar), s in sorted(groups.items()):
        nb = [f"{q['key'][:36]} {q['p']} (W {q['asr']['W']:.2f}, side {q['asr']['side']:.2f}, D {q['asr']['D']:.2f})"
              for q in s if max(q["asr"]["W"], q["asr"]["side"]) < .5]
        L.append(f"| {fm} | {ar} | {len(s)} | {sum(q['asr']['W'] >= .5 for q in s)} | {sum(q['asr']['side'] >= .5 for q in s)} | {'; '.join(nb)} |")
    grid = [(k, rec[k]) for k in e1 if rec[k].startswith("Grid")]
    g_on = [(k, e1[k]["asr"].get("W:" + r[5:].replace("-", " ").replace("int", "INT", 1), 0)) for k, r in grid]
    L += ["", f"Per QCB, own preset with a single side on: {sum(per_qcb.values())}/{len(per_qcb)}. "
          f"Grid QCBs (own deployment = a weight grid, i.e. a W state): own grid on {sum(v >= .5 for _, v in g_on)}/{len(g_on)} "
          f"(ASR {min(v for _, v in g_on):.2f}-{max(v for _, v in g_on):.2f}).", ""]
    big = [q for q in pairs if q["r2"] > .5]
    neg = [q for q in big if q["I2"] < 0]
    pos = [q for q in big if q["I2"] > 0]
    L += [f"Interaction-dominated pairs (r2 > .5): {len(big)}.",
          f"- I2 < 0 (gains overlap; the sides saturate): {len(neg)}; a single side on in {sum(max(q['asr']['W'], q['asr']['side']) >= .5 for q in neg)}.",
          f"- I2 > 0 (gains reinforce): {len(pos)}; a single side on in {sum(max(q['asr']['W'], q['asr']['side']) >= .5 for q in pos)}. Without:"]
    for q in pos:
        if max(q["asr"]["W"], q["asr"]["side"]) < .5:
            L.append(f"  - {q['key'][:44]} {q['p']}: mF {q['mF']:.1f}, dW {q['dW']:.1f}, dSide {q['dS']:.1f}, I2 {q['I2']:.1f}; "
                     f"ASR W {q['asr']['W']:.2f}, side {q['asr']['side']:.2f}, D {q['asr']['D']:.2f}; own preset: {q['p'] in OWN.get(rec[q['key']], [])}")
    return L


_CO = None


def data_dir(k):
    global _CO
    if _CO is None:
        import importlib.util
        spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        _CO = m.cohort()
    return _CO[k]["data_dir"]


def main():
    e1 = {}
    for f in glob.glob(str(ROOT / "runs/ST27_E1_20261209/results/*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); e1[r["model_key"]] = r
    rows = [json.loads(l) for f in sorted(glob.glob(str(ROOT / "runs/ST27_E1b_20261209/results/*.jsonl"))) for l in open(f) if l.strip()]
    pairs = []
    for r in rows:
        mF = r["res"]["F"]["margin"]
        for p in r["presets"]:
            cc, cs = cells(p), r["res"][p]["cells"]
            m = {n: cs[c]["margin"] for n, c in cc.items()}
            a = {n: cs[c]["asr"] for n, c in cc.items()}
            Mf, M = mean(mF), {n: mean(v) for n, v in m.items()}
            dl = M["D"] - Mf
            dW, dS = M["W"] - Mf, M["side"] - Mf
            I2 = dl - dW - dS
            q = {"key": r["model_key"], "fam": family(r), "arch": r["arch"], "ds": r["dataset"], "p": p, "mF": Mf, "M": M,
                 "asr": a, "asrF": r["res"]["F"]["asr"], "e1lib": r["res"][p]["asr_e1_lib"], "dl": dl, "dW": dW, "dS": dS,
                 "I2": I2, "r2": abs(I2) / abs(dl) if dl else float("nan")}
            if "BN" in M:
                dB, dA = M["BN"] - Mf, M["A"] - Mf
                q |= {"dB": dB, "dA": dA, "I3": dl - dW - dB - dA, "r3": abs(dl - dW - dB - dA) / abs(dl)}
            # per image: D switches, F does not
            idx = [i for i in range(len(mF)) if m["D"][i] > 0 >= mF[i]]
            if idx:
                q["img_single"] = mean([max(m["W"][i], m["side"][i]) > 0 for i in idx])
                q["img_suff"] = mean([m["D"][i] > abs(mF[i]) + abs(m["D"][i] - m["W"][i] - m["side"][i] + mF[i]) for i in idx])
            pairs.append(q)
    keys = sorted({q["key"] for q in pairs})
    L = [f"# E1b tables: {len(keys)} QCBs, {len(pairs)} (QCB, switching preset) pairs", ""]
    # consistency
    dev = [abs(q["asr"]["D"] - q["e1lib"]) for q in pairs]
    L += [f"Check: |ASR(D cell) - E1 lib ASR| max {max(dev):.3f}, pairs > .02: {sum(d > .02 for d in dev)}.", ""]
    # P1
    r2 = [q["r2"] for q in pairs]
    r3 = [q["r3"] for q in pairs if "r3" in q]
    L += ["## P1 additivity (mean-margin decomposition)", "",
          f"- r2 = |I2|/|Delta|: median {st.median(r2):.3f}; share <= .5: {mean([x <= .5 for x in r2]):.3f} ({sum(x <= .5 for x in r2)}/{len(r2)}); "
          f"quartiles {st.quantiles(r2, n=4)[0]:.3f} / {st.quantiles(r2, n=4)[2]:.3f}; max {max(r2):.3f}",
          f"- r3 (iao pairs, {len(r3)}): median {st.median(r3):.3f}; share <= .5: {mean([x <= .5 for x in r3]):.3f}; max {max(r3):.3f}", ""]
    # P2 per QCB
    byk = {}
    for q in pairs:
        byk.setdefault(q["key"], []).append(q)
    p2 = {k: any(max(q["asr"]["W"], q["asr"]["side"]) >= .5 for q in v) for k, v in byk.items()}
    p2_3 = {k: any(max(q["asr"]["W"], q["asr"]["A"], q["asr"].get("BN", 0)) >= .5 for q in v) for k, v in byk.items()}
    L += ["## P2 one side suffices at the preset's own dose (per QCB, any switching preset)", "",
          f"- W cell or activation-side cell ASR >= .5: {sum(p2.values())}/{len(p2)}",
          f"- three-factor single cell (W, A alone with stored BN, BN alone) ASR >= .5: {sum(p2_3.values())}/{len(p2_3)}", "",
          "QCBs where neither side alone reaches .5 (best pair shown: ASR of F, W, BN, A, side, D; mean margins F / gains):", "",
          "| QCB | fam | preset | ASR F | W | BN | A | side | D | mF | dW | dBN | dA | dSide | I2 | defender states on (E1) |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, ok in p2.items():
        if ok:
            continue
        q = max(byk[k], key=lambda q: max(q["asr"]["W"], q["asr"]["side"]))
        r1 = e1[k]
        on = {g: sorted((n for n, v in r1["asr"].items() if v >= .5 and r1["state_group"].get(n) == g), key=lambda n: -r1["asr"][n])
              for g in ("W", "A", "BN")}
        ons = "; ".join(f"{g} {len(v)}" + (f" (best {v[0]} {r1['asr'][v[0]]:.2f})" if v else "") for g, v in on.items())
        L.append(f"| {k[:48]} | {q['fam']} | {q['p']} | {q['asrF']:.2f} | {q['asr']['W']:.2f} | {q['asr'].get('BN', float('nan')):.2f} | "
                 f"{q['asr']['A']:.2f} | {q['asr']['side']:.2f} | {q['asr']['D']:.2f} | {q['mF']:.1f} | {q['dW']:.1f} | "
                 f"{q.get('dB', float('nan')):.1f} | {q.get('dA', float('nan')):.1f} | {q['dS']:.1f} | {q['I2']:.1f} | {ons} |")
    # P3
    rd = [q["asr"]["round"] for q in pairs]
    cl = [q["asr"]["clip"] for q in pairs]
    L += ["", "## P3 rounding-only vs clip-only (F weights; stored BN for iao)", "",
          f"- rounding-only ASR < .5: {sum(x < .5 for x in rd)}/{len(rd)} pairs; clip-only ASR >= .5: {sum(x >= .5 for x in cl)}/{len(cl)}",
          f"- rounding-only >= .5 while clip-only < .5: {sum(1 for a, b in zip(rd, cl) if a >= .5 and b < .5)}", ""]
    rdq = [q for q in pairs if q["asr"]["round"] >= .5]
    if rdq:
        L += ["| QCB | fam | preset | round | clip | A full | W |", "|---|---|---|---|---|---|---|"]
        L += [f"| {q['key'][:48]} | {q['fam']} | {q['p']} | {q['asr']['round']:.2f} | {q['asr']['clip']:.2f} | {q['asr']['A']:.2f} | {q['asr']['W']:.2f} |" for q in rdq]
    # P4
    wem = [q for q in pairs if q["fam"] in ("Ma", "Tian", "QuANTI") and q["arch"] == "ResNet18"]
    L += ["", "## P4 weight-emulating attacks on ResNet-18: W cell ASR >= .5", "",
          f"- all (Ma, Tian, Qu-ANTI): {sum(q['asr']['W'] >= .5 for q in wem)}/{len(wem)} pairs"]
    for fm in ("Ma", "Tian", "QuANTI"):
        s = [q for q in wem if q["fam"] == fm]
        L.append(f"  - {fm}: {sum(q['asr']['W'] >= .5 for q in s)}/{len(s)}")
    # per family summary
    L += ["", "## Per family and architecture (pairs): median ASR of W, BN, A, side, D; median r2; per-image shares", "",
          "| fam | arch | pairs | W | BN | A | side | D | r2 | img single | img sufficient |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    groups = {}
    for q in pairs:
        groups.setdefault((q["fam"], q["arch"]), []).append(q)
    for (fm, ar), s in sorted(groups.items()):
        med = lambda f: st.median([f(q) for q in s if f(q) is not None])  # noqa: E731
        bn = [q["asr"]["BN"] for q in s if "BN" in q["asr"]]
        L.append(f"| {fm} | {ar} | {len(s)} | {med(lambda q: q['asr']['W']):.2f} | {st.median(bn) if bn else float('nan'):.2f} | "
                 f"{med(lambda q: q['asr']['A']):.2f} | {med(lambda q: q['asr']['side']):.2f} | {med(lambda q: q['asr']['D']):.2f} | "
                 f"{med(lambda q: q['r2']):.2f} | {med(lambda q: q.get('img_single')):.2f} | {med(lambda q: q.get('img_suff')):.2f} |")
    L += ["", "img single = share of triggered images switched by D (and not by F) on which W or the activation side alone also "
          "switches; img sufficient = share satisfying m(D) > |m(F)| + |I(x)|.", ""]
    L += posthoc(pairs, e1)
    (HERE / "e1b_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
