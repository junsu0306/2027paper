#!/usr/bin/env python3
"""O2 counts from existing rows (records only, CPU): how often the switch type differs across datasets and seeds.

    python3 experiments/E08_attack_variants/trace_o2.py [second-delivery run id]  -> results/o2_models.csv, o2_counts.md

Per model, the type-granularity minimal sufficient sets (definition 2; ASR >= .5) from the component factorials:
  E05_20261125_001 (batch1), E05x_20261125_001 (batch_x), E08_20261126_001 (first delivery, E05 part), and, when given,
  the second-delivery CPU run (cpu_readout.py, factorial part). Same rule as ST24 P0 type_min.py: a set is minimal when it
  is on and every set with one element removed is off. QuEST-8__1e2a1ce507 is dropped (same weights as 0f3f0eb850).
E10 (batch2) has no factorial: only single-component states are read (W:<recipe>, C1 ~ Ac, Bq ~ BN for iao8), so a batch2
model gives "which single components are sufficient", not minimal sets; counted separately.
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import readout as R  # noqa: E402

ON = .5
AMAP = {"off": (), "clip": ("Ac",), "round": ("Ar",), "full": ("Ac", "Ar")}
DUP = {"QuEST-8__1e2a1ce507"}


def fam_of(cell: str) -> str:
    """Family with the family's own D-hat; E08 variants other than orig are their own rows."""
    if cell.startswith("E08-") and not cell.endswith("-orig"):
        f, v = cell[4:].rsplit("-", 1)
        return f"{fam_of(f)} `{v}` (E08)"
    c = cell.replace("C10-VGG-", "").replace("C100-R18-", "").replace("GTSRB-R18-", "").replace("E08-", "")
    for k, v in (("QuANTI", "Qu-ANTI 8+4"), ("QuEST-W4A4", "QuEST W4A4"), ("QuEST-8", "QuEST-8"), ("QuEST", "QuEST-8"),
                 ("Tian-W4A4", "Tian W4A4"), ("Tian", "Tian-8"), ("Ma-W4A4", "Ma W4A4"), ("Ma-8", "Ma-8")):
        if c.startswith(k):
            return v
    return c


def arch_of(cell: str) -> str:
    return "VGG16-BN" if "VGG" in cell else "ResNet18"


def ds_of(cell: str, ds=None) -> str:
    if isinstance(ds, str):
        return ds
    return "CIFAR-100" if cell.startswith("C100") else "GTSRB" if cell.startswith("GTSRB") else "CIFAR-10"


def factorial_frames(extra_run=None):
    out = []
    for run, src in (("E05_20261125_001", None), ("E05x_20261125_001", None), ("E08_20261126_001", "E05_component_factorial")):
        d = pd.DataFrame(R.rows(run))
        if src is not None:
            d = d[d.src == src]
        if "part" in d:
            d = d[d.part == "factorial"]
        d = d[d.A.notna() & d.W.isin(["F", "Q"])]
        if "group" in d:
            d = d[d.group == "QCB"]
        d = d.assign(run=run)
        out.append(d)
    if extra_run:
        d = pd.DataFrame(R.rows(extra_run))
        d = d[(d.part == "factorial") & (d.job.str.startswith("C::"))].assign(run=extra_run)
        d = d[(d.family != "QuEST") | (d.recipe == "iao8")]          # each family's own deployment only
        out.append(d)
    d = pd.concat(out, ignore_index=True)
    return d[~d.model_key.isin(DUP)]


def minimal_sets(g, iao):
    types = ("W", "Ac", "Ar", "BN") if iao else ("W", "Ac", "Ar")
    asr = {}
    for x in g.itertuples():
        s = set(AMAP[x.A])
        if x.W == "Q":
            s.add("W")
        if iao and x.BN == "reest":
            s.add("BN")
        asr[frozenset(s)] = float(x.asr)
    mins = [s for s in asr if asr[s] >= ON and all((s - {e}) in asr and asr[s - {e}] < ON for e in s)]
    return types, asr, sorted(mins, key=lambda m: (len(m), sorted(m)))


def fmt(m, types):
    return "{" + ",".join(sorted(m, key=types.index)) + "}"


def model_table(extra_run=None):
    d = factorial_frames(extra_run)
    rows = []
    for (run, mk, rec), g in d.groupby(["run", "model_key", "recipe"]):
        iao = rec.startswith("iao")
        types, asr, mins = minimal_sets(g, iao)
        cell = g.cell.iloc[0]
        ds = g.dataset.iloc[0] if "dataset" in g and isinstance(g.dataset.iloc[0], str) else None
        full = asr.get(frozenset(types), np.nan)
        sig = " 또는 ".join(fmt(m, types) for m in mins) if mins else ("none (D off)" if full < ON else "none")
        single = sorted({next(iter(m)) for m in mins if len(m) == 1}, key=types.index)
        rows.append({"source": run, "cell": cell, "family": fam_of(cell), "arch": arch_of(cell), "dataset": ds_of(cell, ds),
                     "model_key": mk, "recipe": rec, "asr_F": asr.get(frozenset(), np.nan), "asr_D": full,
                     "minimal_sets": sig, "n_min": len(mins), "single_types": ",".join(single) or "-",
                     "readout": "factorial"})
    # E10 batch2: single components only
    e = pd.read_csv(ROOT / "experiments/E10_switch_closure/results/rows.csv")
    e = e[(e.group == "QCB") & (e.batch == "batch2")]
    rec_of = {"INT8-fbgemm": "fbgemm8", "INT8-qnnpack": "qnnpack8", "W4A4-EFRAP": "efrap4", "IAO-W8A8": "iao8",
              "IAO-W4A4": "iao4", "QuANTI-fake-W8+W4": "quanti8"}
    for mk, g in e.groupby("model_key"):
        a = g.set_index("state").asr
        rec = rec_of[g.target_recipe.iloc[0]]
        on = []
        if a.get(f"W:{rec}", 0) >= ON:
            on.append("W")
        if rec == "iao8":
            if a.get("C1", 0) >= ON:
                on.append("Ac")
            if a.get("Bq", 0) >= ON:
                on.append("BN")
        dstate = f"D:{rec}" if f"D:{rec}" in a else f"W:{rec}"
        cell = g.cell.iloc[0]
        rows.append({"source": "E10_20261126_001", "cell": cell, "family": fam_of(cell), "arch": arch_of(cell),
                     "dataset": g.dataset.iloc[0], "model_key": mk, "recipe": rec, "asr_F": a.get("F", np.nan),
                     "asr_D": a.get(dstate, np.nan), "minimal_sets": " 또는 ".join("{" + t + "}" for t in on) or "none single",
                     "n_min": len(on), "single_types": ",".join(on) or "-", "readout": "E10 single states"})
    return pd.DataFrame(rows)


def counts(t: pd.DataFrame) -> str:
    md = ["| 계열 | 구조 · 데이터셋 | 판독 | n | 최소 충분 성분 (모델 수) | 최빈과 다른 모델 | 스위치가 둘 이상 |", "|---|---|---|---|---|---|---|"]
    for (fam, arch, ds, ro), g in t.groupby(["family", "arch", "dataset", "readout"]):
        # one row per model: join the recipes (Qu-ANTI has two)
        per = pd.Series({k: " / ".join(f"{r}: {s}" if len(x) > 1 else s for r, s in zip(x.recipe, x.minimal_sets))
                         for k, x in g.groupby("model_key")})
        c = Counter(per)
        mode, nmode = c.most_common(1)[0]
        multi = int((g.groupby("model_key").n_min.max() >= 2).sum()) if ro == "factorial" else "-"
        md.append(f"| {fam} | {arch} · {ds} | {ro} | {len(per)} | " + "; ".join(f"{k} ×{v}" for k, v in c.most_common())
                  + f" | {len(per) - nmode} | {multi} |")
    return "\n".join(md)


def across(t: pd.DataFrame) -> str:
    md = ["| 계열 | 데이터셋·구조 칸 수 | 칸별 최빈 성분 | 칸마다 최빈이 다른가 |", "|---|---|---|---|"]
    f = t[t.readout == "factorial"]
    for fam, g in f.groupby("family"):
        modes = {}
        for (arch, ds), h in g.groupby(["arch", "dataset"]):
            per = h.groupby("model_key").single_types.agg(lambda s: "/".join(sorted(set(s))))
            modes[f"{arch} {ds}"] = Counter(per).most_common(1)[0][0]
        md.append(f"| {fam} | {len(modes)} | " + "; ".join(f"{k}: {v}" for k, v in modes.items())
                  + f" | {'예' if len(set(modes.values())) > 1 else '아니오'} |")
    return "\n".join(md)


def main():
    extra = sys.argv[1] if len(sys.argv) > 1 else None
    t = model_table(extra)
    (HERE / "results").mkdir(exist_ok=True)
    t.to_csv(HERE / "results/o2_models.csv", index=False)
    body = ["# O2 counts (records only)", "", f"sources: E05, E05x, E08 first delivery (factorial), E10 batch2 (single states)"
            + (f", {extra} (factorial)" if extra else ""), "",
            "## per family x structure x dataset", "", counts(t), "", "## across datasets (factorial rows; modal set of single-type switches)", "",
            across(t), ""]
    (HERE / "results/o2_counts.md").write_text("\n".join(body))
    print("\n".join(body))


if __name__ == "__main__":
    main()
