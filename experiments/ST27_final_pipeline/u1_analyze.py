"""ST27 U1 analysis (prediction_U1.md), written before any U1 row was read. Writes u1_tables.md.
Arms: input A = E4 beta .10 S2 (design) / v2.8 M (Tiny: TN1 or U1 v2.8 rows); latent L = M_L (u1_latent_arm rows).
Per cell: T_A, T_L = the PlainCE maxima of each arm; union alarm = A > T_A or L > T_L.
Counted: QCB detections (and with the target class: the alarming arm's class = target, either arm if both alarm),
QAT / control alarms, other-recipe normals (design 'other', Tiny 'diverse'). Also L at one position only (P1, P2)."""
import json, glob, statistics as st, importlib.util
from collections import defaultdict
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")] + [("TinyImageNet", "ResNet18")]


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def ml_at(r, pos):
    best = None
    for s, v in r["res"].get(pos, {}).items():
        if "sel" not in v:
            continue
        g = v["sel"]; k = max(range(len(g)), key=lambda i: g[i]); c = g[k] - st.median(g[:k] + g[k + 1:])
        if best is None or c > best[0]:
            best = (c, k, s)
    if best is None:
        return None, None
    _, k, s = best; gh = r["res"][pos][s]["ho"]
    return gh[k] - st.median(gh[:k] + gh[k + 1:]), k


def main():
    U = rows("runs/ST27_U1_20261210/latent/*.jsonl")
    e4 = rows("runs/ST27_E4_20261209/results/*.jsonl")
    v28 = rows("runs/ST27_TN1_20261210/results/*.jsonl"); v28.update(rows("runs/ST27_U1_20261210/v28/*.jsonl"))
    A, kind = {}, {}
    U = {k: r for k, r in U.items() if r["kind"] not in ("diverse", "other")}   # 2026-12-10: other recipes excluded (user; 12-09 rule)
    for k, r in U.items():
        if r["u1"] == "design" and k in e4:
            sc, ks = EA.scores(e4[k], "0.1")[:2]; A[k] = (sc["S2"], ks["S2"])
        elif k in v28:
            A[k] = (v28[k]["M"], v28[k]["k_star"])
        kind[k] = r["kind"]
    L = ["# U1 tables: latent arm (held-out) next to the input arm", "",
         "| cell | models | arm | QCB detected (target class) | QAT / control alarms | other-recipe normal alarms |", "|---|---|---|---|---|---|"]
    summ = {}
    for c in CELLS:
        ks = [k for k, r in U.items() if (r["dataset"], r["arch"]) == c and k in A and r["M_L"] is not None]
        pl = [k for k in ks if kind[k] == "plain"]
        if len(pl) < 3:
            continue
        variants = {"input": lambda k: (A[k][0], A[k][1]), "latent": lambda k: (U[k]["M_L"], U[k]["k_L"])}
        for pos in sorted({p for k in ks for p in U[k]["res"]}):
            variants[f"latent@{pos}"] = (lambda pos: (lambda k: ml_at(U[k], pos)))(pos)
        T = {}
        for name, f in variants.items():
            vals = [f(k)[0] for k in pl if f(k)[0] is not None]
            T[name] = max(vals) if vals else float("inf")
        def alarm(name, k):
            v = variants[name](k)
            return v[0] is not None and v[0] > T[name], v[1]
        out = {}
        for name in list(variants) + ["union", "union+agree"]:
            q = qt = qa = ot = 0
            for k in ks:
                if name in ("union", "union+agree"):
                    a1, ka = alarm("input", k); a2, kl = alarm("latent", k)
                    if name == "union+agree":                  # addendum 2026-12-10: a latent alarm needs k_L = the input arm's class
                        a2 = a2 and kl == ka
                    al = a1 or a2; hit = (a1 and ka == U[k]["target"]) or (a2 and kl == U[k]["target"])
                else:
                    al, kk = alarm(name, k); hit = al and kk == U[k]["target"]
                if kind[k] == "qcb":
                    q += al; qt += hit
                elif kind[k] in ("qa", "control"):
                    qa += al
                elif kind[k] in ("other", "diverse"):
                    ot += al
            nq = sum(kind[k] == "qcb" for k in ks); nqa = sum(kind[k] in ("qa", "control") for k in ks)
            no = sum(kind[k] in ("other", "diverse") for k in ks)
            out[name] = (q, qt, nq, qa, nqa, ot, no)
            L.append(f"| {c[0]} {c[1]} | {len(ks)} (PlainCE {len(pl)}) | {name} | {q}/{nq} ({qt}) | {qa}/{nqa} | {ot}/{no} |")
        summ[c] = out
    L += ["", "## Predictions", ""]
    des = [c for c in summ if c[0] != "TinyImageNet"]
    if des:
        ok1 = all(summ[c]["union"][0] >= summ[c]["input"][0] and summ[c]["union"][3] <= summ[c]["input"][3] + 1 for c in des)
        add = sum(summ[c]["union"][3] - summ[c]["input"][3] for c in des)
        oth = sum(summ[c]["union"][5] - summ[c]["input"][5] for c in des)
        addg = sum(summ[c]["union+agree"][3] - summ[c]["input"][3] for c in des)
        okg = all(summ[c]["union+agree"][0] >= summ[c]["input"][0] and summ[c]["union+agree"][3] <= summ[c]["input"][3] + 1 for c in des)
        L.append(f"- (addendum, post hoc on these cells) union+agree: per-cell bound {'holds' if okg else 'fails'}; added QAT/control alarms {addg}")
        L.append(f"- U1-P1 (32 x 32 cells: union D >= input D and Q <= input Q + 1 per cell; total added QAT/control alarms <= 2; "
                 f"no new other-recipe alarm): per-cell {'holds' if ok1 else 'fails'}; added Q {add}; added other {oth} -> "
                 f"{'holds' if ok1 and add <= 2 and oth <= 0 else 'fails'} ({len(des)} cells)")
    t = ("TinyImageNet", "ResNet18")
    if t in summ:
        L.append(f"- Tiny union: QCB {summ[t]['union'][0]}/{summ[t]['union'][2]} (target {summ[t]['union'][1]}); input {summ[t]['input'][0]} ({summ[t]['input'][1]})")
        fam = defaultdict(lambda: [0, 0])
        co = {m["model_key"]: m for f in ("tn1_cohort.json", "u1_tiny_cohort.json") for m in json.loads((HERE / f).read_text())["models"]}
        T_in = max(A[k][0] for k in U if (U[k]["dataset"], U[k]["arch"]) == t and kind.get(k) == "plain" and k in A)
        T_l = max(U[k]["M_L"] for k in U if (U[k]["dataset"], U[k]["arch"]) == t and kind.get(k) == "plain" and U[k]["M_L"] is not None)
        for k, r in U.items():
            if (r["dataset"], r["arch"]) != t or kind.get(k) != "qcb" or k not in A:
                continue
            f = co.get(k, {}).get("fam")
            hit = (A[k][0] > T_in and A[k][1] == r["target"]) or (r["M_L"] is not None and r["M_L"] > T_l and r["k_L"] == r["target"])
            fam[f][1] += 1; fam[f][0] += hit
        tm_ok = fam["Tian"][0] + fam["Ma"][0]
        L.append(f"  - by family (union, target class): {dict((k, f'{a}/{n}') for k, (a, n) in fam.items())}")
        L.append(f"- U1-P2 (Tiny Tian + Ma with the target class >= 4/6): {tm_ok}/{fam['Tian'][1] + fam['Ma'][1]} -> {'holds' if tm_ok >= 4 else 'fails'}")
        fa = summ[t]["union"][3] - summ[t]["input"][3]; nfa = summ[t]["union"][4]
        L.append(f"- U1-P3 (amended: Tiny QAT / control alarms added by the union over the input arm <= 1, of {nfa}): +{fa} -> {'holds' if fa <= 1 else 'fails'}")
        # addendum (2026-12-10): the same with the cross-depth class-agreement gate
        famg = defaultdict(lambda: [0, 0])
        for k, r in U.items():
            if (r["dataset"], r["arch"]) != t or kind.get(k) != "qcb" or k not in A:
                continue
            f = co.get(k, {}).get("fam")
            hit = (A[k][0] > T_in and A[k][1] == r["target"]) or (r["M_L"] is not None and r["M_L"] > T_l and r["k_L"] == r["target"] and r["k_L"] == A[k][1])
            famg[f][1] += 1; famg[f][0] += hit
        tmg = famg["Tian"][0] + famg["Ma"][0]
        fag = summ[t]["union+agree"][3] - summ[t]["input"][3]
        L.append(f"- U1-P2g (gate; Tiny Tian + Ma with the target class >= 4/6): {tmg}/{famg['Tian'][1] + famg['Ma'][1]} -> {'holds' if tmg >= 4 else 'fails'}; by family {dict((k, f'{a}/{n}') for k, (a, n) in famg.items())}")
        L.append(f"- U1-P3g (amended; gate; Tiny QAT / control alarms added over the input arm <= 1, of {nfa}): +{fag} -> {'holds' if fag <= 1 else 'fails'}")
    (HERE / "u1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
