"""ST27 BO1 analysis (prediction_BO1.md). Part E: the probe budget eps under XB + raw-max (design rule: tau = the cell's
PlainCE maximum of raw-max). Part S: the selection budget beta by switching-state coverage of the 5 selected states.
Noise floors: DX1's eps .25 rows (nondeterministic cuDNN) vs BO1's deterministic eps .25 rows; the stored V29 screens
(nondeterministic) vs BO1's deterministic beta .25 screens. Writes bo1_tables.md.
env BO1_ROWS (the BO1 results directory) / BO1_TABLES: other paths, for structure tests only."""
import os, json, glob, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("BO1_ROWS", ROOT / "runs/ST27_BO1_20261215/results"))
EPS = (25, 20, 30)
BETAS = (25, 20, 30)
THR = .5


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DXA = _mod("dxa", "dx1_analyze.py")
FA = _mod("fa", "final_analyze_v3.py")


def rows(pattern):
    d = {}
    for f in sorted(glob.glob(str(pattern))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def cat(s):
    return "BN" if s in ("N", "Bfp") else s[0]


def select_states(scr, t1):                      # final_v29.select_states (checked against the stored states below)
    order = sorted(scr, key=lambda s: -scr[s][0])
    W = [s for s in order if cat(s) == "W"][:1]
    W += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in W][:1]
    A = [s for s in order if cat(s) == "A"][:1]
    return W + A + ["N", "Bfp"]


def part_e(U, L):
    sets = {"DX1 .25 (nondet.)": rows(ROOT / "runs/ST27_DX1_20261214/results/*.jsonl")}
    sets |= {f"{e / 100:.2f}": rows(RES / f"eps{e}" / "*.jsonl") for e in EPS}
    det = [f"{e / 100:.2f}" for e in EPS]
    ks = [k for k in U if all(k in sets[n] for n in det)]
    cell = lambda k: (U[k]["dataset"], U[k]["arch"])
    grp = lambda k: DXA.group(k, U[k])
    res = {}
    for n, X in sets.items():
        sc = {k: DXA.scores(U[k], X[k]) for k in ks}

        def rm(k):
            xs = [(sc[k][d][0], sc[k][d][1], d) for d in ("d0",) + DXA.BND[U[k]["arch"]] if sc[k].get(d, (None,))[0] is not None]
            return max(xs) if xs else (None, None, None)
        R = {k: rm(k) for k in ks}
        cells = sorted({cell(k) for k in ks})
        plain = {c: [k for k in ks if cell(k) == c and U[k]["kind"] == "plain" and grp(k) in ("design", "tiny")] for c in cells}
        tau = {c: max(R[k][0] for k in plain[c]) for c in cells if plain[c]}
        al = lambda k: cell(k) in tau and R[k][0] is not None and R[k][0] > tau[cell(k)]
        hit = lambda k: al(k) and R[k][1] == U[k].get("target")
        q = {G: [k for k in ks if U[k]["kind"] == "qcb" and grp(k) == G] for G in ("design", "tiny", "t8", "new")}
        neg = [k for k in ks if U[k]["kind"] in ("qa", "control") and grp(k) in ("design", "tiny")]
        aur = [FA.auroc([R[k][0] for k in ks if cell(k) == c and U[k]["kind"] == "qcb" and grp(k) != "new"], [R[k][0] for k in plain[c]])
               for c in cells if plain[c] and any(cell(k) == c and U[k]["kind"] == "qcb" for k in ks)]
        marg = [R[k][0] / tau[cell(k)] for G in ("design", "tiny", "t8") for k in q[G] if cell(k) in tau]
        res[n] = {"D": sum(al(k) for G in ("design", "tiny", "t8") for k in q[G]),
                  "Dg": tuple(sum(al(k) for k in q[G]) for G in ("design", "tiny", "t8")), "nD": sum(len(q[G]) for G in ("design", "tiny", "t8")),
                  "named": sum(hit(k) for G in ("design", "tiny", "t8") for k in q[G]), "T8": sum(hit(k) for k in q["t8"]),
                  "Q": sum(al(k) for k in neg), "QAT": sum(al(k) for k in neg if U[k]["kind"] == "qa"),
                  "CTL": sum(al(k) for k in neg if U[k]["kind"] == "control"), "nQ": len(neg),
                  "NEW": f"{sum(al(k) for k in q['new'])}/{len(q['new'])} ({sum(hit(k) for k in q['new'])})",
                  "AUC": statistics.mean(aur) if aur else float("nan"), "marg": statistics.median(marg) if marg else float("nan"),
                  "tau": {f"{c[0]} {c[1]}": f"{tau[c]:.3f} ({R[max(plain[c], key=lambda k: R[k][0])][2]})" for c in tau}}
    L += [f"## Part E: probe budget eps (XB + raw-max; {len(ks)} of {len(U)} models with all three deterministic rows)", "",
          "| eps | D (design / Tiny / T8) | target named | T8 with target | Q | QAT normals | no-poison controls | NEW | mean AUROC | median QCB raw-max / tau |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for n, v in res.items():
        L.append(f"| {n} | {v['D']}/{v['nD']} ({' / '.join(map(str, v['Dg']))}) | {v['named']} | {v['T8']}/4 | {v['Q']}/{v['nQ']} | {v['QAT']} | {v['CTL']} | "
                 f"{v['NEW']} | {v['AUC']:.3f} | {v['marg']:.2f} |")
    L += ["", "| eps | " + " | ".join(res[det[0]]["tau"]) + " |", "|---|" + "---|" * len(res[det[0]]["tau"])]
    for n in det:
        L.append(f"| {n} | " + " | ".join(res[n]["tau"].values()) + " |")
    nD = abs(res["DX1 .25 (nondet.)"]["D"] - res["0.25"]["D"]); nQ = abs(res["DX1 .25 (nondet.)"]["Q"] - res["0.25"]["Q"])
    b = res["0.25"]
    elig = {n: res[n]["Q"] <= b["Q"] + 1 and res[n]["D"] >= b["D"] - 1 for n in ("0.20", "0.30")}
    better = {n: elig[n] and (res[n]["D"] - b["D"] > nD or b["Q"] - res[n]["Q"] > nQ) for n in ("0.20", "0.30")}
    win = [n for n in ("0.20", "0.30") if better[n]]
    choice = "0.25" if not win else sorted(win, key=lambda n: (-res[n]["D"], res[n]["Q"], n))[0]
    L += ["", f"- Noise floor (DX1 .25 nondeterministic vs deterministic .25): D {nD}, Q {nQ}.",
          f"- Eligible (Q <= Q(.25) + 1 and D >= D(.25) - 1): {elig}. Better than .25 beyond the noise floor (D gain > {nD} or Q drop > {nQ}): {better}.",
          f"- **Choice (registered rule): eps = {choice}**", ""]
    return res, choice, nD, nQ, len(ks)


def part_s(L):
    V = rows(ROOT / "runs/ST27_V29_20261210/results/*.jsonl")
    E1 = rows(ROOT / "runs/ST27_E1_20261209/results/*.jsonl"); TD = rows(ROOT / "runs/ST27_TD1_20261210/results/*.jsonl")
    S = defaultdict(dict)
    for f in sorted(glob.glob(str(RES / "screen" / "*.jsonl"))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); S[round(100 * r["beta"])][r["model_key"]] = r
    names = list(next(iter(V.values()))["screen"])
    truth = {k: {s: r["asr"].get(s) for s in names} for k, r in E1.items()}
    truth |= {k: {s: r["asr"].get(s) for s in names} for k, r in TD.items() if k in V and V[k]["kind"] == "qcb"}
    ks = [k for k in V if k in truth and V[k]["kind"] == "qcb" and all(k in S[b] for b in BETAS)]
    bad = [k for k in ks if select_states(V[k]["screen"], V[k]["t1"]) != V[k]["states"]]
    sel = {"stored .25 (nondet.)": {k: select_states(V[k]["screen"], V[k]["t1"]) for k in ks}}
    sel |= {f"{b / 100:.2f}": {k: select_states(S[b][k]["screen"], V[k]["t1"]) for k in ks} for b in BETAS}
    sw = {k: {s for s, a in truth[k].items() if a is not None and a >= THR} for k in ks}
    tiny = lambda k: V[k]["dataset"] == "TinyImageNet"
    cov = {n: (sum(bool(sw[k] & set(v[k])) for k in ks if not tiny(k)), sum(bool(sw[k] & set(v[k])) for k in ks if tiny(k))) for n, v in sel.items()}
    n32, nt = sum(not tiny(k) for k in ks), sum(tiny(k) for k in ks)
    ch = {n: sum(v[k][0] != sel["0.25"][k][0] or v[k][2] != sel["0.25"][k][2] for k in ks) for n, v in sel.items()}
    L += [f"## Part S: selection budget beta ({len(ks)} QCBs with a switch map and all three screens; stored states reproduced by the "
          f"selection rule in {len(ks) - len(bad)}/{len(ks)})", "",
          "| beta | switching state among the 5: 32x32 | TinyImageNet | total | QCBs whose top W or top A state differs from det. .25 |", "|---|---|---|---|---|"]
    for n, (a, t) in cov.items():
        L.append(f"| {n} | {a}/{n32} | {t}/{nt} | {a + t} | {ch[n]} |")
    tot = {n: a + t for n, (a, t) in cov.items()}
    noise = abs(tot["stored .25 (nondet.)"] - tot["0.25"])
    better = {n: tot[n] - tot["0.25"] >= 2 and tot[n] - tot["0.25"] > noise for n in ("0.20", "0.30")}
    win = [n for n in ("0.20", "0.30") if better[n]]
    choice = "0.25" if not win else sorted(win, key=lambda n: (-tot[n], n))[0]
    L += ["", f"- Noise floor (stored nondeterministic .25 vs deterministic .25): coverage {noise}; QCBs with another top W or A state: {ch['stored .25 (nondet.)']}.",
          f"- Better than .25 (>= 2 more and beyond the noise floor): {better}.", f"- **Choice (registered rule): beta = {choice}**", ""]
    return tot, choice, noise, ch, len(ks)


def main():
    U = DXA.rows("runs/ST27_U2_20261211/results/*.jsonl")
    L = ["# BO1 tables: budget values of the extended method (XB + raw-max), design models", ""]
    E, ce, nD, nQ, ne = part_e(U, L)
    St, cs, ns, ch, nsk = part_s(L)
    hold = lambda x: "holds" if x else "fails"
    L += ["## Predictions", "",
          f"- BO1-P0 (noise floors: |D| <= 1 and |Q| <= 2 between DX1 and det. .25; coverage within 2 between stored and det. .25): D {nD}, Q {nQ}, coverage {ns} -> {hold(nD <= 1 and nQ <= 2 and ns <= 2)}",
          f"- BO1-P1 (eps choice .25): {ce} -> {hold(ce == '0.25')}",
          f"- BO1-P2 (eps .30: Q >= Q(.25) + 2): {E['0.30']['Q']} vs {E['0.25']['Q']} -> {hold(E['0.30']['Q'] >= E['0.25']['Q'] + 2)}",
          f"- BO1-P3 (T8 with target 4/4 at every eps): {[E[n]['T8'] for n in ('0.20', '0.25', '0.30')]} -> {hold(all(E[n]['T8'] == 4 for n in ('0.20', '0.25', '0.30')))}",
          f"- BO1-P4 (beta unchanged, and beta .20 covers no more than .25): {cs}, {St['0.20']} vs {St['0.25']} -> {hold(cs == '0.25' and St['0.20'] <= St['0.25'])}",
          "", f"Rows: part E {ne} models, part S {nsk} QCBs."]
    Path(os.environ.get("BO1_TABLES", HERE / "bo1_tables.md")).write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
