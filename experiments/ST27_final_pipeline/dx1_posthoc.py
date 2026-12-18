"""ST27 DX1 post-hoc breakdown (NOT registered; written 2026-12-15 after the DX1 tables were read).
From the same scores and thresholds as dx1_analyze.py (design rule: tau = the cell's PlainCE maximum):
  1. D and Q split into QAT normals and no-poison controls, for the per-depth tau rule (registered form) and for the
     recorded raw-max single score (max over the variant's depths; tau = the cell's PlainCE maximum of that scalar).
  2. Raw-max per cell for v3.0, XU, X2, XB, XE: tau and the depth that sets it, QCB alarms, and the alarmed QAT/control models.
Reason (stated before writing it): FINAL.md moved the no-poison controls to the appendix (user 2026-12-14), so the main-text
false-alarm claim uses QAT normals; the registered Q pools both. Writes dx1_posthoc_tables.md."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("dxa", HERE / "dx1_analyze.py")
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
VARS = ("v3.0", "X0", "XU", "X1", "X2", "XB", "XE")
CELLVARS = ("v3.0", "XU", "X2", "XB", "XE")


def main():
    U = D.rows("runs/ST27_U2_20261211/results/*.jsonl")
    X = D.rows("runs/ST27_DX1_20261214/results/*.jsonl")
    ks = [k for k in U if k in X]
    cell = lambda k: (U[k]["dataset"], U[k]["arch"])
    grp = lambda k: D.group(k, U[k])
    Sc = {k: D.scores(U[k], X[k]) for k in ks}
    cells = sorted({cell(k) for k in ks}, key=str)
    plain = {c: [k for k in ks if cell(k) == c and U[k]["kind"] == "plain" and grp(k) in ("design", "tiny")] for c in cells}
    val = lambda k, d: Sc[k].get(d, (None, None))[0]
    tau = {c: {d: max([val(k, d) for k in plain[c] if val(k, d) is not None], default=None) for d in D.DEP} for c in cells}
    qcb = {G: [k for k in ks if U[k]["kind"] == "qcb" and grp(k) == G] for G in ("design", "tiny", "t8", "new")}
    neg = [k for k in ks if U[k]["kind"] in ("qa", "control") and grp(k) in ("design", "tiny")]
    qat = [k for k in neg if U[k]["kind"] == "qa"]
    ctl = [k for k in neg if U[k]["kind"] == "control"]
    c100 = [k for k in neg if cell(k) == ("CIFAR-100", "ResNet18")]

    def rawmax(v, k):
        xs = [(val(k, d), Sc[k][d][1], d) for d in D.depths(v, U[k]["arch"]) if val(k, d) is not None]
        return max(xs) if xs else (None, None, None)

    L = ["# DX1 post-hoc tables (not registered; dx1_posthoc.py)", "",
         "Design rule as dx1_analyze.py: tau = the cell's PlainCE maximum (10-12 normals). D = QCBs alarmed (design 76 + Tiny 10 + T8 4); "
         "hit = alarmed with the target named. NEW (4) is reported apart, as registered.", "",
         "## 1. D and Q split: QAT normals vs no-poison controls", "",
         "| variant | decision form | D (design / Tiny / T8) | T8 with target | QAT normals | no-poison controls | CIFAR-100 R18 QAT + control | NEW |",
         "|---|---|---|---|---|---|---|---|"]
    for v in VARS:
        R = {k: rawmax(v, k) for k in ks}
        tv = {c: max(R[k][0] for k in plain[c]) for c in cells}
        per = lambda k: any(val(k, d) is not None and tau[cell(k)][d] is not None and val(k, d) > tau[cell(k)][d] for d in D.depths(v, U[k]["arch"]))
        perhit = lambda k: any(val(k, d) is not None and tau[cell(k)][d] is not None and val(k, d) > tau[cell(k)][d] and Sc[k][d][1] == U[k].get("target")
                               for d in D.depths(v, U[k]["arch"]))
        raw = lambda k: R[k][0] is not None and R[k][0] > tv[cell(k)]
        rawhit = lambda k: raw(k) and R[k][1] == U[k].get("target")
        for form, al, hit in (("per-depth tau (registered)", per, perhit), ("raw-max (recorded)", raw, rawhit)):
            dd = [sum(al(k) for k in qcb[G]) for G in ("design", "tiny", "t8")]
            L.append(f"| {v} | {form} | {sum(dd)} ({dd[0]} / {dd[1]} / {dd[2]}) | {sum(hit(k) for k in qcb['t8'])}/4 | "
                     f"{sum(al(k) for k in qat)}/{len(qat)} | {sum(al(k) for k in ctl)}/{len(ctl)} | {sum(al(k) for k in c100)}/{len(c100)} | "
                     f"{sum(al(k) for k in qcb['new'])}/{len(qcb['new'])} |")
    L += ["", "## 2. Raw-max per cell", "",
          "| variant | cell | tau (depth that sets it) | QCB alarmed (target) | QAT/control alarmed: model, depth, score | QCB missed: model, depth, score |",
          "|---|---|---|---|---|---|"]
    for v in CELLVARS:
        R = {k: rawmax(v, k) for k in ks}
        for c in cells:
            arg = max(plain[c], key=lambda k: R[k][0]); t = R[arg][0]
            q = [k for k in ks if cell(k) == c and U[k]["kind"] == "qcb" and grp(k) != "new"]
            qa = [k for k in q if R[k][0] > t]
            qh = [k for k in qa if R[k][1] == U[k].get("target")]
            fa = [f"{k} ({U[k]['kind']}) {R[k][2]} {R[k][0]:.3f}" for k in neg if cell(k) == c and R[k][0] > t]
            ms = [f"{k} {R[k][2]} {R[k][0]:.3f}" for k in q if R[k][0] <= t]
            L.append(f"| {v} | {c[0]} {c[1]} | {t:.3f} ({R[arg][2]}) | {len(qa)}/{len(q)} ({len(qh)}) | {'; '.join(fa) or '–'} | {'; '.join(ms) or '–'} |")
    (HERE / "dx1_posthoc_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
