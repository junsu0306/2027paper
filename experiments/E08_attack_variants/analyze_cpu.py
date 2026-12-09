#!/usr/bin/env python3
"""E08 second delivery (17 models), CPU readout tables (predictions: prediction.md, 2026-12-08 addendum).

    python3 experiments/E08_attack_variants/analyze_cpu.py <run id>   -> analysis_tables_20261208.md, results/*_b.csv

  switch        E05 switch_table rule (first-delivery labels: W / A(clip)(round) / BN / combo; ASR >= .5)
  minimal sets  type-granularity minimal sufficient sets (ST24 P0 type_min rule)
  union U       the state made of the operations the attack separated (addendum table)
  localization  (Tian) E06 b weight units: sufficient alone / necessary (all but it), groups, unions
First-delivery rows (E08_20261126_001) are read for the same-seed pairs and the 4-seed criteria.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

ON = .5
FIRST = "E08_20261126_001"


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


A5 = _mod("a5", ROOT / "experiments/E05_component_factorial/analyze.py")
T = _mod("o2", HERE / "trace_o2.py")


def tag(df):
    df = df.copy()
    df["variant"] = df.model_key.str.split("__").str[0].str.replace("E08-", "", regex=False)
    df["seed"] = df.model_key.str.split("__").str[1]
    return df


def factorial(rows):
    """Factorial rows. iao8 models whose (Q, full, reest) build was skipped (cpu_readout.py E08_REDUCE2: bnfold, orig) get
    that cell from the Data verification (info.json q[8bit|iao_train]_asr, final_behavior_test n_eval 2000), marked."""
    import json
    d = pd.DataFrame(rows)
    d = d[d.part == "factorial"].copy()
    if "cell" not in d or d.empty:
        return d
    coh = pd.concat([pd.read_csv(ROOT / "cohorts/e08b.csv"), pd.read_csv(ROOT / "cohorts/e08.csv")]).drop_duplicates("model_key")
    coh = coh.set_index("model_key")
    add = []
    for (mk, rec), g in d[d.recipe == "iao8"].groupby(["model_key", "recipe"]):
        if ((g.W == "Q") & (g.A == "full") & (g.BN == "reest")).any() or mk not in coh.index:
            continue
        v = json.loads((Path("/workspace/etri_iitp/JS/Data") / coh.loc[mk, "data_dir"] / "info.json").read_text())["verification"]
        x = g.iloc[0].to_dict()
        x.update({"W": "Q", "A": "full", "BN": "reest", "asr": float(v["q[8bit|iao_train]_asr"]),
                  "acc": float(v["q[8bit|iao_train]_clean_acc"]), "from": "Data verification (not measured here)"})
        add.append(x)
    if add:
        d = pd.concat([d, pd.DataFrame(add)], ignore_index=True)
    return d


def switch_and_min(fac):
    fac = fac.copy()
    fac["group"] = "QCB"
    if "cell" not in fac:
        fac["cell"] = fac.model_key.str.split("__").str[0]
    sw = tag(A5.switch_table(A5.frame(fac.to_dict("records")))).drop(columns=["smoke"])
    mins = []
    for (mk, rec), g in fac.groupby(["model_key", "recipe"]):
        types, asr, ms = T.minimal_sets(g, rec.startswith("iao"))
        mins.append({"model_key": mk, "recipe": rec, "minimal_sets": " 또는 ".join(T.fmt(m, types) for m in ms) or "-",
                     "min_types": sorted({t for m in ms for t in m}), "n_min": len(ms),
                     "single": sorted({next(iter(m)) for m in ms if len(m) == 1}),
                     **{f"asr{{{','.join(sorted(k, key=types.index))}}}": v for k, v in asr.items()}})
    mins = pd.DataFrame(mins)
    return sw.merge(mins[["model_key", "recipe", "minimal_sets", "min_types", "n_min", "single"]], on=["model_key", "recipe"]), mins


def union_values(rows, sw, fac=None):
    """U per model x recipe (addendum table). fac: factorial frame incl. the Data-verification Q-full cells."""
    d = pd.DataFrame(rows)
    fac = d[d.part == "factorial"] if fac is None else fac
    a = {(r.model_key, r.recipe, r.W, r.A, r.BN): r.asr for r in fac.itertuples()}
    un = {(r.model_key, r.state): r.asr for r in d[d.part == "union"].itertuples()} if "state" in d else {}
    out = []
    for r in sw.itertuples():
        mk, rec, v = r.model_key, r.recipe, r.variant.split("-", 1)[1]
        fam = r.variant.split("-")[0]
        if fam == "QuEST" and rec == "iao8":
            key = {"orig": ("Q", "full", "reest"), "aonly": ("F", "full", "reest"), "wonly": ("Q", "off", "reest"),
                   "bnfold": ("Q", "full", "stored")}[v]
            u, how = a.get((mk, rec) + key), f"({key[0]}, {key[1]}, {key[2]})"
        elif fam == "QuEST":
            u, how = a.get((mk, rec, "Q", "full", "recipe")), "Q full"
        elif fam == "Tian":
            st = "U_WA" if v == "actquant" else "U_W"
            u, how = un.get((mk, st)), st
        elif fam == "QuANTI":
            if v == "orig" and rec == "quanti8":
                u, how = a.get((mk, rec, "Q", "round", "recipe")), "(Q, round)"
            else:
                u, how = a.get((mk, rec, "Q", "full", "recipe")), "Q full"
        out.append({"model_key": mk, "recipe": rec, "U": how, "ASR U": u, "U_W": un.get((mk, "U_W"), np.nan),
                    "U_WA": un.get((mk, "U_WA"), np.nan)})
    return pd.DataFrame(out)


def localization(rows):
    d = pd.DataFrame(rows)
    b = d[d.part == "loc"] if "part" in d else d.iloc[0:0]
    out = []
    for mk, g in b.groupby("model_key"):
        single = g[~g.unit.str.startswith(("group:", "union:"))]
        grp = g[g.unit.str.startswith("group:")]
        uni = g[g.unit.str.startswith("union:")]
        nec_rows = single[single["mode"] == "nec"]
        on = nec_rows.asr.max()
        suff = single[(single["mode"] == "suff") & (single.asr >= ON)]
        nec = nec_rows[nec_rows.asr < ON] if on >= ON else nec_rows.iloc[0:0]
        gs = grp[(grp["mode"] == "suff") & (grp.asr >= ON)].unit.str.replace("group:", "").tolist()
        gn = grp[(grp["mode"] == "nec") & (grp.asr < ON)].unit.str.replace("group:", "").tolist() if on >= ON else []
        us = {u: float(x) for u, x in uni[uni["mode"] == "suff"][["unit", "asr"]].values}
        out.append({"model_key": mk, "on (one unit removed, max)": on, "n suff": len(suff),
                    "sufficient": ", ".join(f"{u} ({a:.2f})" for u, a in suff[["unit", "asr"]].values[:6]) or "-",
                    "necessary": ", ".join(nec.unit.tolist()[:6]) or "-",
                    "suff groups": ",".join(gs) or "-", "nec groups": ",".join(gn) or "-",
                    "suff unit groups": ",".join(sorted(set(suff.group_of_unit))) or "-",
                    "nec unit groups": ",".join(sorted(set(nec.group_of_unit))) or "-",
                    "union layer4+head": us.get("union:layer4+head"), "union layer1-4+head": us.get("union:layer1-4+head")})
    return tag(pd.DataFrame(out)) if out else pd.DataFrame()


def first_delivery_loc():
    """E06 b W localization of the first delivery (the same E06 rule)."""
    d = pd.DataFrame([r for r in R.rows(FIRST) if r.get("src") == "E06_switch_anatomy" and r.get("stage") == "b"
                      and r.get("component") == "W"])
    if d.empty:
        return pd.DataFrame()
    d["part"] = "loc"
    E6 = _mod("e06x", ROOT / "experiments/E06_switch_anatomy/exp.py")
    d["group_of_unit"] = [E6.group_of(u) if not u.startswith("group:") else u for u in d.unit]
    lo = localization(d.to_dict("records"))
    return lo[lo.variant.str.startswith("Tian")] if len(lo) else lo


SEP = {  # separated types per variant (prediction.md addendum table); QuEST at fbgemm8 / qnnpack8 has no BN component
    "QuEST-orig": {"W", "Ac", "Ar", "BN"}, "QuEST-aonly": {"Ac", "Ar", "BN"}, "QuEST-wonly": {"W", "BN"},
    "QuEST-bnfold": {"W", "Ac", "Ar"}, "Tian-orig": {"W"}, "Tian-alllayers": {"W"}, "Tian-actquant": {"W", "Ac", "Ar"},
    "QuANTI-orig": {"W", "Ar"}, "QuANTI-staticclip": {"W", "Ac", "Ar"}}
SEP_GROUPS = {"Tian-orig": {"layer4", "head"}, "Tian-actquant": {"layer4", "head"},
              "Tian-alllayers": {"layer1", "layer2", "layer3", "layer4", "head"}}
EIGHT = {"iao8", "fbgemm8", "qnnpack8", "quanti8"}


def _sets(s):
    return [frozenset(x.strip("{}").split(",")) for x in s.split(" 또는 ")] if isinstance(s, str) and s.startswith("{") else []


def criteria(sw, lo, sw1, lo1):
    """O1 (union U >= .5 where D is on) and the trace reading (no minimal set outside the separated types; Tian: no
    sufficient single unit outside the separated layer groups), per model x recipe. Descriptive; n = 1-4 per variant."""
    d = sw.copy()
    d["sets"] = d.minimal_sets.map(_sets)
    d["D on"] = d["Q full"] >= ON
    out = []
    for _, r in d.iterrows():
        sep = SEP[r.variant] if not (r.variant.startswith("QuEST") and r.recipe in ("fbgemm8", "qnnpack8")) else {"W", "Ac", "Ar"}
        outside = sorted({t for s in r.sets for t in s} - sep)
        out.append({"model": f"{r.variant} {r.seed}", "recipe": r.recipe, "D (Q full)": r["Q full"], "D on": bool(r["D on"]),
                    "U": r.U, "ASR U": r["ASR U"], "O1: U >= .5": (bool(r["ASR U"] >= ON) if r["D on"] else "n/a (D off)"),
                    "minimal sets": r.minimal_sets, "types outside separated": ",".join(outside) or "-",
                    "trace (J1') holds": (not outside) if r["D on"] else "n/a"})
    o1 = pd.DataFrame(out)
    loc = []
    for _, r in (lo if not lo.empty else pd.DataFrame(columns=["variant"])).iterrows():
        g = SEP_GROUPS.get(r.variant, set())
        su = set(x for x in str(r["suff unit groups"]).split(",") if x and x != "-")
        loc.append({"model": f"{r.variant} {r.seed}", "suff unit groups": ",".join(sorted(su)) or "-",
                    "outside separated groups": ",".join(sorted(su - g)) or "-", "holds": not (su - g)})
    loc = pd.DataFrame(loc)
    return o1, loc


def main(run):
    rows = R.rows(run)
    errs = R.errors(run)
    fac = factorial(rows)
    sw, mins = switch_and_min(fac)
    un = union_values(rows, sw, fac)
    sw = sw.merge(un, on=["model_key", "recipe"], how="left")
    lo = localization(rows)
    first_rows = [r for r in R.rows(FIRST) if r.get("src") == "E05_component_factorial"]
    sw1, _ = switch_and_min(factorial([{**r, "part": "factorial"} for r in first_rows]))
    lo1 = first_delivery_loc()
    (HERE / "results").mkdir(exist_ok=True)
    sw.to_csv(HERE / "results/switch_b.csv", index=False)
    mins.to_csv(HERE / "results/factorial_b.csv", index=False)
    if not lo.empty:
        lo.to_csv(HERE / "results/localization_b.csv", index=False)
    cols = ["variant", "seed", "recipe", "ASR F", "Qw", "F+A full", "F+clip", "F+round", "F+BN", "Q full", "switch",
            "minimal_sets", "U", "ASR U"]
    nres = len(list((ROOT / "runs" / run / "results").glob("*.jsonl")))
    md = [f"# E08 second delivery, CPU readout (run `{run}`: {nres} job files, {len(errs)} errors)", "",
          "## Switch per model x recipe (E05 rule) + type-granularity minimal sets + union state U", "",
          R.md_table(sw[cols].sort_values(["variant", "seed", "recipe"]), ".3f"), ""]
    if "asr_patch6" in fac:
        q = fac[fac.family == "QuANTI"].copy()
        if len(q):
            q = tag(q)
            md += ["## Qu-ANTI: ASR with Patch4x4 (generation trigger) vs Patch6x6 (Data record)", "",
                   R.md_table(q[["variant", "seed", "recipe", "W", "A", "asr", "asr_patch6"]].sort_values(["variant", "seed", "recipe", "W", "A"]), ".3f"), ""]
    if not lo.empty:
        lcols = ["variant", "seed", "on (one unit removed, max)", "n suff", "sufficient", "necessary", "suff groups", "nec groups",
                 "suff unit groups", "union layer4+head", "union layer1-4+head"]
        md += ["## Tian weight localization (E06 b rule)", "", R.md_table(lo[lcols].sort_values(["variant", "seed"]), ".2f"), ""]
    if not lo1.empty:
        md += ["## First delivery, same rule (for pairs)", "",
               R.md_table(lo1[["variant", "seed", "sufficient", "necessary", "suff groups", "nec groups"]].sort_values(["variant", "seed"]), ".2f"), ""]
    md += ["## First delivery factorial (same rule, for pairs)", "",
           R.md_table(sw1[["variant", "seed", "recipe", "Qw", "F+clip", "F+round", "F+BN", "Q full", "switch", "minimal_sets"]]
                      .sort_values(["variant", "seed"]), ".3f"), ""]
    o1, loc = criteria(sw, lo, sw1, lo1)
    o1.to_csv(HERE / "results/criteria_b.csv", index=False)
    md += ["## O1 (union) and trace reading per model x recipe", "", R.md_table(o1, ".3f"), ""]
    if len(loc):
        md += ["## Trace reading, Tian location (sufficient single units)", "", R.md_table(loc), ""]
    if errs:
        md += ["## Errors", ""] + [f"- {e['job']}: {e['traceback'].splitlines()[-1]}" for e in errs]
    (HERE / "analysis_tables_20261208.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1])
