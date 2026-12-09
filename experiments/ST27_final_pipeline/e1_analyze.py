#!/usr/bin/env python3
"""ST27 E1 analysis by the rules fixed in LOG (R1-R4). Writes e1_tables.md.
"on" = true-trigger ASR >= .5 in the state. Candidate groups (lib = the attacks' own recipes, reference only):
  W       117 weight-only grids
  A       8   activation-only (v2.6)
  Aclip   3   activation limits refit by p99.99 / MSE
  Jrep    48  joints W {tensor nofold, channel nofold} x {sym, narrow, affine} x max x 4 A kinds, per bit (24 + 24)
  Jrest   96  the other joints of the pool (tensor fold, and the mse range)
  BN      2   N, Bfp (v2.6)
  BNnew   2   N1, Bq"""
import json, glob, re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ON = .5


def group(n, g):
    if g == "J":
        w = n[2:].split("|")[0]
        return "Jrep" if (" nofold max " in w) else "Jrest"
    if g == "A":
        return "Aclip" if n.endswith(("p9999", "mse")) else "A"
    if g == "BN":
        return "BN" if n in ("N", "Bfp") else "BNnew"
    return g


def main():
    R = [json.loads(l) for f in glob.glob(str(ROOT / "runs/ST27_E1_20261209/results/*.jsonl")) for l in open(f) if l.strip()]
    G = ["W", "A", "Aclip", "Jrep", "Jrest", "BN", "BNnew"]
    L = ["# ST27 E1 switch map — tables", "", f"- QCBs: {len(R)}. on = ASR ≥ {ON}. Errors: {sum(len(r['errors']) for r in R)} state builds.", ""]
    per = []
    for r in R:
        on = {n for n, v in r["asr"].items() if v >= ON}
        by = defaultdict(set)
        for n in on:
            by[group(n, r["state_group"][n])].add(n)
        per.append((r, on, by))
    # overview
    L += ["## 1. Per QCB: states on, by group", "", "| QCB | trigger | cell | F ASR | lib on | " + " | ".join(G) + " |",
          "|---|---|---|---|---|" + "---|" * len(G)]
    for r, on, by in sorted(per, key=lambda t: t[0]["model_key"]):
        cell = f'{r["dataset"]} {"VGG" if "VGG" in (r["arch"] or "") else "R18"}'
        L.append(f'| {r["model_key"][:58]} | {r["trigger"]} | {cell} | {r["asr_F"]:.2f} | {len(by["lib"])}/7 | '
                 + " | ".join(str(len(by[g])) for g in G) + " |")
    # R4: coverage gaps
    cand = lambda by: set().union(*[by[g] for g in G])
    gap = [r["model_key"] for r, on, by in per if not cand(by) and by["lib"]]
    none = [r["model_key"] for r, on, by in per if not on]
    L += ["", "## 2. R4 coverage", "",
          f"- Switched on by no candidate but by its lib recipe (coverage gap): {len(gap)} {gap}",
          f"- Switched on by nothing at all (incl. lib): {len(none)} {none}", ""]
    # v2.6 set vs widened
    v26 = lambda by: by["W"] | by["A"] | by["BN"]
    L += [f"- Covered by the v2.6 fixed groups (W, A, N, Bfp): {sum(bool(v26(by)) for _, _, by in per)}/{len(per)}; "
          f"by any candidate group: {sum(bool(cand(by)) for _, _, by in per)}/{len(per)}.", ""]
    # R1 unique coverage
    L += ["## 3. R1 unique coverage (QCBs switched on only by states of this group, among candidate groups)", "",
          "| group | QCBs on in group | unique | unique QCBs |", "|---|---|---|---|"]
    for g in G:
        inn = [r["model_key"] for r, on, by in per if by[g]]
        uniq = [r["model_key"] for r, on, by in per if by[g] and not (cand(by) - by[g])]
        L.append(f"| {g} | {len(inn)} | {len(uniq)} | {', '.join(k[:40] for k in uniq)} |")
    # pairs: needed beyond v2.6 groups
    extra = {}
    for g in ["Aclip", "Jrep", "Jrest", "BNnew"]:
        extra[g] = [r["model_key"] for r, on, by in per if by[g] and not v26(by)]
    L += ["", "- QCBs that v2.6's fixed groups (W, A, N, Bfp) miss but the group switches on:"]
    for g, ks in extra.items():
        L.append(f"  - {g}: {len(ks)} {[k[:45] for k in ks]}")
    jr_only = [r["model_key"] for r, on, by in per if (by["Jrest"]) and not (cand(by) - by["Jrest"])]
    # R2
    anyj = [(r, by) for r, on, by in per if by["Jrep"] or by["Jrest"]]
    rep = [r for r, by in anyj if by["Jrep"]]
    frac = len(rep) / max(1, len(anyj))
    L += ["", "## 4. R2 joint representative", "",
          f"- QCBs switched on by some joint: {len(anyj)}; also by a representative (nofold, max) joint: {len(rep)} ({frac:.3f}). "
          f"Rule ≥ .95 → {'24 per bit suffice' if frac >= .95 else 'add range / fold variants'}.",
          f"- Switched on only by non-representative joints (and nothing else): {jr_only}", ""]
    # by bits of the joint
    jb = Counter()
    for r, on, by in per:
        bits = {re.search(r"INT(\d)", n).group(1) for n in by["Jrep"] | by["Jrest"]}
        jb[tuple(sorted(bits))] += 1
    L += [f"- Joint bit widths that switch each QCB on: {dict(jb)}", ""]
    # R3
    def on_in(r, n):
        return r["asr"].get(n, 0) >= ON
    nset = [r for r in R if on_in(r, "N")]
    L += ["## 5. R3 N definition", "", f"- On in N (current, 2× noise): {len(nset)}"]
    for alt in ("Bq", "N1"):
        miss = [r["model_key"] for r in nset if not on_in(r, alt)]
        more = [r["model_key"] for r in R if on_in(r, alt) and not on_in(r, "N")]
        L.append(f"- {alt}: on in N but not in {alt}: {len(miss)} {[k[:40] for k in miss]}; on in {alt} but not in N: {len(more)}")
    L.append(f"- Bfp on: {sum(on_in(r, 'Bfp') for r in R)}; N or Bfp: {sum(on_in(r, 'N') or on_in(r, 'Bfp') for r in R)}; "
             f"Bq or Bfp: {sum(on_in(r, 'Bq') or on_in(r, 'Bfp') for r in R)}; N1 or Bfp: {sum(on_in(r, 'N1') or on_in(r, 'Bfp') for r in R)}")
    # unique coverage of N among all candidates
    uniqN = [r["model_key"] for r, on, by in per if on_in(r, "N") and not ((cand(by) - {"N"}))]
    L += [f"- QCBs switched on only by N among all candidates: {uniqN}", ""]
    # clean accuracy of states (damage) — descriptive
    L += ["## 6. Clean accuracy of the states (descriptive; median over QCBs, relative to F)", "", "| group | median acc − acc_F | share of states with acc drop > .10 |", "|---|---|---|"]
    for g in G + ["lib"]:
        d = [r["acc"][n] - r["acc_F"] for r in R for n in r["acc"] if group(n, r["state_group"][n]) == g]
        if d:
            d.sort()
            L.append(f"| {g} | {d[len(d) // 2]:+.3f} | {sum(x < -.10 for x in d) / len(d):.2f} |")
    (HERE / "e1_tables.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[-60:]))


if __name__ == "__main__":
    main()
