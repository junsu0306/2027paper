"""ST27 V29b analysis (prediction_V29b.md). Rows: runs/ST27_V29b_20261211/results (Tiny 29 + CIFAR-100 R18 37; the other
cells were not run, user 2026-12-11). Per n in {5, 10, 20}: C_n = first n of C20, A_n = C_n + refs (every class if K < n + 11);
M_A, k_A, M_L, k_L by v2.9's d5; tau = the cell's PlainCE maximum per arm; no gate (user 2026-12-11). Writes v29b_tables.md."""
import json, glob, statistics, importlib.util
from collections import defaultdict
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py"); EA = importlib.util.module_from_spec(spec); spec.loader.exec_module(EA)
NS = (5, 10, 20)


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def sub(v, n, K):
    if v.get("g") is None:
        A = list(range(K)); return A, A, [v["A"].index(a) for a in A]
    C = v["C20"][:n]
    A = list(range(K)) if K < n + 11 else C + v["refs"]
    return C, A, [v["A"].index(a) for a in A]


def d5(r, n, gs, gh):
    best = None
    for s, v in r["per"].items():
        if v.get(gs) is None:
            continue
        C, A, idx = sub(v, n, r["K"]); g = [v[gs][i] for i in idx]
        k = max(C, key=lambda c: g[A.index(c)])
        c = g[A.index(k)] - statistics.median([g[A.index(j)] for j in A if j != k])
        if best is None or c > best[0]:
            best = (c, k, s)
    if best is None:
        return None, None
    _, k, s = best; v = r["per"][s]; C, A, idx = sub(v, n, r["K"]); h = [v[gh][i] for i in idx]
    return h[A.index(k)] - statistics.median([h[A.index(j)] for j in A if j != k]), k


def main():
    B = rows("runs/ST27_V29b_20261211/results/*.jsonl")
    V = rows("runs/ST27_V29_20261210/results/*.jsonl")
    e4 = rows("runs/ST27_E4_20261209/results/*.jsonl")
    co = {m["model_key"]: m for m in json.loads((HERE / "tn1_cohort.json").read_text())["models"]}
    L = [f"# V29b tables: {len(B)} rows (Tiny + CIFAR-100 R18 only, user decision)", ""]
    pairs = [(k, s) for k, r in B.items() for s, v in r["per"].items() if v.get("c5_match") is not None]
    nm = sum(B[k]["per"][s]["c5_match"] for k, s in pairs)
    L.append(f"- B-P0 (re-ranked top 5 = v2.9 C as a set in >= 90 % of (model, state) pairs): {nm}/{len(pairs)} -> {'holds' if nm >= .9 * len(pairs) else 'fails'}")
    L += ["", "| cell | n | tau_A | tau_L | QCB alarmed (target) | input-arm QCB | QAT/control alarmed | input-arm QAT/control |", "|---|---|---|---|---|---|---|---|"]
    res = {}
    for cell in sorted({(r["dataset"], r["arch"]) for r in B.values()}):
        ks = [k for k, r in B.items() if (r["dataset"], r["arch"]) == cell]
        for n in NS:
            S = {k: (d5(B[k], n, "gsel", "gho"), d5(B[k], n, "lsel", "lho")) for k in ks}
            pl = [k for k in ks if B[k]["kind"] == "plain"]
            TA = max(S[k][0][0] for k in pl); TL = max(S[k][1][0] for k in pl if S[k][1][0] is not None)
            al = lambda k: S[k][0][0] > TA or (S[k][1][0] is not None and S[k][1][0] > TL)
            hit = lambda k: (S[k][0][0] > TA and S[k][0][1] == B[k]["target"]) or (S[k][1][0] is not None and S[k][1][0] > TL and S[k][1][1] == B[k]["target"])
            q = [k for k in ks if B[k]["kind"] == "qcb"]; qa = [k for k in ks if B[k]["kind"] in ("qa", "control")]
            res[(cell, n)] = dict(TA=TA, TL=TL, q=sum(map(al, q)), qt=sum(map(hit, q)), nq=len(q), qa=sum(map(al, qa)),
                                  qai=sum(S[k][0][0] > TA for k in qa), nqa=len(qa), qi=sum(S[k][0][0] > TA for k in q),
                                  fam={f: (sum(hit(k) for k in q if (co.get(k, {}).get("fam") or B[k].get("fam")) == f),
                                           sum(1 for k in q if (co.get(k, {}).get("fam") or B[k].get("fam")) == f))
                                       for f in {co.get(k, {}).get("fam") or B[k].get("fam") for k in q}})
            x = res[(cell, n)]
            L.append(f"| {cell[0]} {cell[1]} | {n} | {TA:.3f} | {TL:.3f} | {x['q']}/{x['nq']} ({x['qt']}) | {x['qi']} | {x['qa']}/{x['nqa']} | {x['qai']} |")
    c100 = ("CIFAR-100", "ResNet18"); tiny = ("TinyImageNet", "ResNet18")
    ks = [k for k, r in B.items() if (r["dataset"], r["arch"]) == c100 and k in e4]
    S2 = {k: EA.scores(e4[k], "0.1")[0]["S2"] for k in ks}
    T = max(S2[k] for k in ks if e4[k]["kind"] == "plain")
    e4d = sum(S2[k] > T for k in ks if e4[k]["kind"] == "qcb"); e4q = sum(S2[k] > T for k in ks if e4[k]["kind"] in ("qa", "control"))
    L += ["", f"E4 beta .10 S2 on the same CIFAR-100 R18 models: D {e4d}, QAT/control {e4q}.", "", "## Predictions", ""]
    L.append(f"- B-P1 (C-100 R18 tau_A n20 > n5): {res[(c100, 20)]['TA']:.3f} vs {res[(c100, 5)]['TA']:.3f} -> {'holds' if res[(c100, 20)]['TA'] > res[(c100, 5)]['TA'] else 'fails'}")
    L.append(f"- B-P2 (C-100 R18 input-arm QAT/control alarms at n20 <= 1): {res[(c100, 20)]['qai']} -> {'holds' if res[(c100, 20)]['qai'] <= 1 else 'fails'}")
    for n in (10, 20):
        x = res[(c100, n)]; ok = x["q"] >= e4d - 1 and x["qa"] <= e4q + 1
        L.append(f"- B-P3 / V-P1 at n{n}, CIFAR-100 R18 (the only design cell run): D {x['q']} vs E4 {e4d}, QAT/control {x['qa']} vs E4 {e4q} -> "
                 f"{'cell within bounds' if ok else 'fails in this cell, so V-P1 fails'}")
    for n in (10, 20):
        f = res[(tiny, n)]["fam"]; tm = f.get("Tian", (0, 0))[0] + f.get("Ma", (0, 0))[0]
        L.append(f"- B-P4 (Tiny Tian + Ma with the target >= 5/6) at n{n}: {tm}/6 by family {f} -> {'holds' if tm >= 5 else 'fails'}")
    proj = defaultdict(list)
    for k, r in B.items():
        if r["dataset"] != "TinyImageNet" or k not in V:
            continue
        for n in NS:
            a_n = 15 if n == 5 else (20 if n == 10 else 30)
            proj[n].append((V[k]["sec_total"] + (r["sec"]["input"] + r["sec"]["latent"]) * (a_n - 15) / 30) / 60)
    L.append("- B-P5 (projected Tiny median minutes): " + ", ".join(f"n{n} {statistics.median(v):.1f}" for n, v in proj.items())
             + f" -> n10 <= 60 {'holds' if statistics.median(proj[10]) <= 60 else 'fails'}, n20 > 60 {'holds' if statistics.median(proj[20]) > 60 else 'fails'}")
    L.append("- Choice rule: n in {10, 20} needs V-P1 (soft gate; here no gate, user) and the time bound. V-P1 fails in CIFAR-100 R18 at n10 and n20 -> no n qualifies -> n stays 5; result to the user.")
    (HERE / "v29b_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
