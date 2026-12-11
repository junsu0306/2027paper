"""ST27 LS1 analysis (prediction_LS1.md with addendum C and addendum 2). Rows: runs/ST27_LS1_20261211/results (latent
configs, depth 0 for the rows written under addendum 2) and runs/ST27_LS1_20261211/d0 (depth 0 for the TinyImageNet rows
written before it). Ground truth (mechanism analysis only): a state switches a QCB if its true-trigger ASR is >= .5
(E1 design rows, TD1 / TN1 TinyImageNet rows). Recall = the screen's best W and best A contain a switching state.
Cost (addendum C): make_feats + per depth the search seconds to the checkpoint + one evaluation
((config seconds - search seconds at 30 steps) / 5). Writes ls1_tables.md."""
import json, glob, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
CK = ("1", "5", "10", "20", "30")


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def best(sc, pre):
    c = {s: v for s, v in sc.items() if s.startswith(pre)}
    return max(c, key=lambda s: c[s]) if c else None


def pair(sc):
    return best(sc, "W:"), best(sc, "A:")


def famname(f):
    f = str(f)
    return next((b for b in ("Tian", "QuEST", "QuANTI", "Ma", "Blend", "SIG", "WaNet", "Warp") if b in f), f)


def main():
    L1, D0, V = rows("runs/ST27_LS1_20261211/results/*.jsonl"), rows("runs/ST27_LS1_20261211/d0/*.jsonl"), rows("runs/ST27_V29_20261210/results/*.jsonl")
    E1 = rows("runs/ST27_E1_20261209/results/*.jsonl")
    B = rows("runs/ST27_V29b_20261211/results/*.jsonl")
    truth = {}
    for p in ("runs/ST27_E1_20261209/results/*.jsonl", "runs/ST27_TD1_20261210/results/*.jsonl", "runs/ST27_TN1_*/switch*/*.jsonl"):
        for k, r in rows(p).items():
            truth.setdefault(k, r.get("asr") or {s: v.get("asr") for s, v in r.get("res", {}).items()})
    Q = {}
    for k, r in L1.items():
        if r["kind"] != "qcb" or k not in V or k not in truth:
            continue
        d0r = r if r.get("scr0") else D0.get(k)
        if not d0r:
            continue
        Q[k] = (r, d0r)
    res = lambda r: "Tiny" if r["dataset"] == "TinyImageNet" else "32x32"
    out = ["# LS1 tables", "", f"QCBs with ground truth and depth 0: {len(Q)} "
           f"(32x32 {sum(res(r) == '32x32' for r, _ in Q.values())}, Tiny {sum(res(r) == 'Tiny' for r, _ in Q.values())}). Screens use 30 steps unless stated.", ""]

    def screens(r, d0r, ck="30", nimg="16"):
        pos = list(r["scr"][next(iter(r["scr"]))])
        lat = {s: max(r["scr"][s][p][nimg][ck][0] for p in pos) for s in r["scr"]}
        dz = {s: d0r["scr0"][s]["16"][ck][0] for s in r["scr"]}
        inp = {s: v[0] for s, v in V[r["model_key"]]["screen"].items()}
        fixed = {p: {s: r["scr"][s][p][nimg][ck][0] for s in r["scr"]} for p in pos}
        return {"unified": {s: max(lat[s], dz[s]) for s in lat}, "latent_only": lat, "d0_only": dz, "v29_input": inp,
                "v29_input+latent": {s: max(inp[s], lat[s]) for s in lat}, **{f"latent@{p}": v for p, v in fixed.items()}}

    def cost(r, d0r, ck="30", nimg="16", depth0=True, latent=True):
        pos = list(r["scr"][next(iter(r["scr"]))])
        c = r["sec"]["make_feats"] if latent else 0.0
        if depth0:
            t30 = sum(v["16"]["30"][2] for v in d0r["scr0"].values()); tk = sum(v["16"][ck][2] for v in d0r["scr0"].values())
            c += tk + (d0r["sec"]["d0|16"] - t30) / 5
        if latent:
            for p in pos:
                t30 = sum(r["scr"][s][p][nimg]["30"][2] for s in r["scr"]); tk = sum(r["scr"][s][p][nimg][ck][2] for s in r["scr"])
                c += tk + (r["sec"][f"{p}|{nimg}"] - t30) / 5
        return c

    def sw(k):
        return {s for s, a in truth[k].items() if a is not None and a >= .5}

    # --- recall by screen variant
    rec = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    five = defaultdict(lambda: [0, 0])
    agree = defaultdict(lambda: [0, 0, 0])
    fam = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for k, (r, d0r) in Q.items():
        S = screens(r, d0r); g = res(r); t = sw(k)
        for name, sc in S.items():
            x = rec[name][g]; x[0] += bool(t & set(pair(sc))); x[1] += 1
        f = famname(E1.get(k, {}).get("fam") or r.get("fam"))
        fam[(g, f)]["unified"][0] += bool(t & set(pair(S["unified"]))); fam[(g, f)]["unified"][1] += 1
        fam[(g, f)]["v29_input"][0] += bool(t & set(pair(S["v29_input"]))); fam[(g, f)]["v29_input"][1] += 1
        sel = lambda sc: [x for x in [best(sc, "W:")] + [n for n in sorted(V[k]["t1"], key=lambda n: (-V[k]["t1"][n], n)) if n != best(sc, "W:")][:1] + [best(sc, "A:"), "N", "Bfp"]]
        five[(g, "unified")][0] += bool(t & set(sel(S["unified"]))); five[(g, "unified")][1] += 1
        five[(g, "v29")][0] += bool(t & set(V[k]["states"])); five[(g, "v29")][1] += 1
        a = agree[g]; a[0] += best(S["unified"], "W:") == best(S["v29_input"], "W:"); a[1] += best(S["unified"], "A:") == best(S["v29_input"], "A:"); a[2] += 1
    names = ["unified", "v29_input", "latent_only", "d0_only", "v29_input+latent"] + sorted({n for n in rec if n.startswith("latent@")})
    out += ["## Switch recall of the screen's best W + best A (16 images, 30 steps)", "", "| screen | 32x32 | Tiny |", "|---|---|---|"]
    for n in names:
        out.append(f"| {n} | " + " | ".join(f"{rec[n][g][0]}/{rec[n][g][1]}" if rec[n][g][1] else "–" for g in ("32x32", "Tiny")) + " |")
    out += ["", f"Five-state set: unified {five[('32x32', 'unified')][0]}/{five[('32x32', 'unified')][1]} vs v2.9 {five[('32x32', 'v29')][0]}/{five[('32x32', 'v29')][1]} (32x32); "
            f"unified {five[('Tiny', 'unified')][0]}/{five[('Tiny', 'unified')][1]} vs v2.9 {five[('Tiny', 'v29')][0]}/{five[('Tiny', 'v29')][1]} (Tiny).",
            "Agreement with v2.9's choice (same best W / same best A): " + "; ".join(f"{g} W {a[0]}/{a[2]}, A {a[1]}/{a[2]}" for g, a in agree.items()), "",
            "## By family (unified vs v2.9 input)", "", "| res | family | unified | v2.9 input | n |", "|---|---|---|---|---|"]
    for (g, f), v in sorted(fam.items()):
        out.append(f"| {g} | {f} | {v['unified'][0]} | {v['v29_input'][0]} | {v['unified'][1]} |")
    # --- cost and steps (L-P2u, L-P4)
    out += ["", "## Steps (unified, 16 images): recall, same (best W, best A) pair as 30 steps, cost ratio to the v2.9 input screen (median)", "",
            "| steps | 32x32 recall | 32x32 same pair | 32x32 cost ratio | Tiny recall | Tiny same pair | Tiny cost ratio |", "|---|---|---|---|---|---|---|"]
    stepres = {}
    for ck in CK:
        cells = []
        for g in ("32x32", "Tiny"):
            ks = [k for k, (r, _) in Q.items() if res(r) == g]
            hit = sum(bool(sw(k) & set(pair(screens(*Q[k], ck=ck)["unified"]))) for k in ks)
            same = sum(pair(screens(*Q[k], ck=ck)["unified"]) == pair(screens(*Q[k])["unified"]) for k in ks)
            ratio = statistics.median(cost(*Q[k], ck=ck) / V[k]["sec"]["screen"] for k in ks)
            stepres[(ck, g)] = (hit, same, len(ks), ratio)
            cells += [f"{hit}/{len(ks)}", f"{same}/{len(ks)}", f"{ratio:.2f}"]
        out.append(f"| {ck} | " + " | ".join(cells) + " |")
    med = {g: (statistics.median(cost(*Q[k]) for k in Q if res(Q[k][0]) == g) / 60,
               statistics.median(V[k]["sec"]["screen"] for k in Q if res(Q[k][0]) == g) / 60,
               statistics.median(cost(*Q[k], depth0=False) for k in Q if res(Q[k][0]) == g) / 60) for g in ("32x32", "Tiny")}
    out += ["", "Median minutes per model (30 steps, 16 images): " + "; ".join(f"{g}: unified {a:.1f}, latent-only {c:.1f}, v2.9 input screen {b:.1f}" for g, (a, b, c) in med.items()),
            "Timing caveat: LS1 and V29 ran under different GPU sharing.", ""]
    # --- L-P3 images per step (Tiny, latent-only)
    tq = [k for k in Q if res(Q[k][0]) == "Tiny"]
    out += ["## Images per step (Tiny, latent-only, 30 steps; L-P3)", "", "| images | recall | same pair as 64 |", "|---|---|---|"]
    lp3 = {}
    for n in ("8", "16", "32", "64"):
        hit = sum(bool(sw(k) & set(pair(screens(*Q[k], nimg=n)["latent_only"]))) for k in tq)
        same = sum(pair(screens(*Q[k], nimg=n)["latent_only"]) == pair(screens(*Q[k], nimg="64")["latent_only"]) for k in tq)
        lp3[n] = (hit, same); out.append(f"| {n} | {hit}/{len(tq)} | {same}/{len(tq)} |")
    # --- E (screen top class vs V29b pre-rank top), reported
    eq = defaultdict(lambda: [0, 0])
    for k, r in L1.items():
        if k not in B:
            continue
        lat = {s: max((r["scr"][s][p]["16"]["30"][0], p) for p in r["scr"][s]) for s in r["scr"]}
        s = max(lat, key=lambda x: lat[x][0])
        if s not in B[k]["per"] or not B[k]["per"][s].get("C20"):
            continue
        top = r["scr"][s][lat[s][1]]["16"]["30"][1]
        g = "qcb" if r["kind"] == "qcb" else "benign"
        eq[g][0] += top == B[k]["per"][s]["C20"][0]; eq[g][1] += 1
    out += ["", "## E: in the latent screen's best state, screen top class = V29b pre-rank top class (Tiny + CIFAR-100 R18 rows)", "",
            "; ".join(f"{g} {v[0]}/{v[1]}" for g, v in eq.items()) or "no rows",
            "", "## D (two-stage screen): not computed. Its registered definition does not say how a component level's representative state is chosen, and the primary comparison failed (below).", ""]
    # --- predictions
    u, v = rec["unified"], rec["v29_input"]
    l = rec["latent_only"]
    out += ["## Predictions", "",
            f"- L-P1u (unified >= v2.9 input screen, best W + A recall): 32x32 {u['32x32'][0]} vs {v['32x32'][0]} -> {'holds' if u['32x32'][0] >= v['32x32'][0] else 'fails'}; "
            f"Tiny {u['Tiny'][0]} vs {v['Tiny'][0]} -> {'holds' if u['Tiny'][0] >= v['Tiny'][0] else 'fails'}",
            f"- L-P2u (median unified cost <= 60 % of the input screen, per resolution): 32x32 {stepres[('30', '32x32')][3]:.2f}, Tiny {stepres[('30', 'Tiny')][3]:.2f} -> "
            f"{'holds' if max(stepres[('30', '32x32')][3], stepres[('30', 'Tiny')][3]) <= .6 else 'fails'}",
            f"- L-P1 (original; latent-only >= input screen): 32x32 {l['32x32'][0]} vs {v['32x32'][0]}, Tiny {l['Tiny'][0]} vs {v['Tiny'][0]} -> "
            f"{'holds' if l['32x32'][0] >= v['32x32'][0] and l['Tiny'][0] >= v['Tiny'][0] else 'fails'}",
            f"- L-P2 (original; latent-only cost <= 50 %): median minutes 32x32 {med['32x32'][2]:.1f} vs {med['32x32'][1]:.1f}, Tiny {med['Tiny'][2]:.1f} vs {med['Tiny'][1]:.1f} -> "
            f"{'holds' if med['32x32'][2] <= .5 * med['32x32'][1] and med['Tiny'][2] <= .5 * med['Tiny'][1] else 'fails'}"]
    ok = [n for n in ("8", "16", "32", "64") if lp3[n][0] >= lp3["64"][0] - 1 and lp3[n][1] >= .8 * len(tq)]
    out.append(f"- L-P3 (images, Tiny latent-only): smallest meeting both criteria: {ok[0] if ok else 'none'}")
    for g in ("32x32", "Tiny"):
        h30 = stepres[("30", g)][0]
        okk = [ck for ck in CK if stepres[(ck, g)][0] >= h30 - 1 and stepres[(ck, g)][1] >= .8 * stepres[(ck, g)][2]]
        out.append(f"- L-P4 (steps, unified 16 images) {g}: smallest meeting both criteria: {okk[0] if okk else 'none'}")
    out.append("- Use: L-P1u fails on 32x32 and L-P2u fails, so stage 2 is not run and the v2.9 input screen stays.")
    (HERE / "ls1_tables.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
