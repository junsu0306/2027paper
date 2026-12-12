"""ST27 U2 design rows: the margin table behind F2 and the F4 basis under the registered target rule (prediction_final_v3.md
section 7, addendum A, 2026-12-12). Reads only design rows (runs/ST27_U2_20261211), already analysed in analysis_U2.md.
Per design QCB and eps: margin per depth = M_d / tau_d (tau_d = the cell's PlainCE maximum, as in u2_analyze.py), union
margin = the larger of the two. Target: (i) lenient (the design basis in prediction_final_v3 F4: either alarmed depth's class
is the target), (ii) registered (the class of the depth with the higher rank in the pool of the cell's PlainCE normals plus
the model, ties -> input). Writes u2_margin_table.md."""
import importlib.util, statistics
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("u2a", HERE / "u2_analyze.py"); UA = importlib.util.module_from_spec(spec); spec.loader.exec_module(UA)
spec = importlib.util.spec_from_file_location("rm", HERE / "final_rankmax.py"); RM = importlib.util.module_from_spec(spec); spec.loader.exec_module(RM)


def main():
    U = UA.rows("runs/ST27_U2_20261211/results/*.jsonl")
    cell = lambda r: (r["dataset"], r["arch"])
    L = ["# U2 design rows: margins (F2 basis) and target rule (F4 basis)", ""]
    for e in UA.EPS:
        S = {k: (UA.d5(r, f"gsel_{e}", f"gho_{e}"), UA.d5(r, f"lsel_{e}", f"lho_{e}")) for k, r in U.items()}
        plain = {}
        for k, r in U.items():
            if r["kind"] == "plain" and UA.group(k, r) in ("design", "tiny"):
                plain.setdefault(cell(r), []).append(k)
        q = [k for k, r in U.items() if UA.group(k, r) == "design" and r["kind"] == "qcb"]
        rowsL, ums, len_t, reg_t, n_al = [], [], 0, 0, 0
        for k in sorted(q, key=lambda k: (cell(U[k]), k)):
            r = U[k]; (a, ka), (b, kb) = S[k]; pl = plain[cell(r)]
            TA = max(S[j][0][0] for j in pl); TL = max(S[j][1][0] for j in pl if S[j][1][0] is not None)
            ma = a / TA; ml = (b / TL) if b is not None else None
            um = max(ma, ml if ml is not None else -1e9); ums.append(um)
            fa, fl = a > TA, (b is not None and b > TL); t = r.get("target")
            al = fa or fl; n_al += al
            len_t += al and ((fa and ka == t) or (fl and kb == t))
            pool = [(S[j][0][0], S[j][1][0]) for j in pl] + [(a, b)]
            ra = RM._ranks([x[0] for x in pool])[-1]; rl = RM._ranks([x[1] for x in pool])[-1] if b is not None else None
            kr = kb if (rl is not None and rl > ra) else ka
            reg_t += al and kr == t
            rowsL.append(f"| {r['dataset']} {r['arch']} | {r.get('fam')} | {k[:40]} | {ma:.2f} | {'–' if ml is None else f'{ml:.2f}'} | {um:.2f} | "
                         f"{'A' if (rl is None or ra >= rl) else 'L'} | {'yes' if kr == t else 'no'} |")
        L += [f"## eps {e}", "",
              f"- design QCBs {len(q)}; alarmed (either depth above its tau) {n_al}; union margin min {min(ums):.2f}, median {statistics.median(ums):.2f}; "
              f"below 1.5: {sum(u < 1.5 for u in ums)}",
              f"- target among alarmed: lenient {len_t}/{n_al}; registered rule {reg_t}/{n_al}", "",
              "| cell | family | model | M_A / tau_A | M_L / tau_L | union | higher-rank depth | registered class = target |", "|---|---|---|---|---|---|---|---|"] + rowsL + [""]
    (HERE / "u2_margin_table.md").write_text("\n".join(L) + "\n")
    print("\n".join(x for x in L if not x.startswith("| ")))


if __name__ == "__main__":
    main()
