#!/usr/bin/env python3
"""ST24 post hoc descriptive (2026-12-07, after P16, before P17 registration): decomposition of the normal M by dataset.
M = top class gain - median class gain at the state that gives M (ST19 g1 rows, 7 states). Also class mean gain vs training
frequency, F accuracy from Data/MODEL_MANIFEST.csv (read-only), M by training group and QA status.
Output: posthoc_dataset_dependence_tables.md   (python3 posthoc_dataset_dependence.py)
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.dont_write_bytecode = True
import cpu  # noqa: E402
from qcbobs.env import DATA  # noqa: E402

sec = cpu.all_g1_st19()
man = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
rows, reach = [], {}
for k, (ds, K, grp, src, mats, m19, half) in sec.items():
    if grp == "QCB" or "Finetune-ImageNet" in k:
        continue
    G = np.vstack(mats)
    s = int(np.argmax([cpu.cnull(m) for m in G]))
    g = G[s]
    h = k.split("__")[-1]
    r = man[man.sha256.astype(str).str.startswith(h)]
    acc = pd.to_numeric(r.fp_acc_verified, errors="coerce").iloc[0] if len(r) else np.nan
    rows.append({"model_key": k, "dataset": ds, "K": K, "group": grp, "qa": cpu.is_qa(k, grp), "vgg": "VGG" in k, "M": m19,
                 "top": g.max(), "med": np.median(np.delete(g, int(np.argmax(g)))), "acc": acc})
    reach.setdefault(ds, []).append(G.mean(0))
D = pd.DataFrame(rows)
L = ["# ST24 post hoc: decomposition of the normal M by dataset (descriptive, no prediction)", "",
     "| dataset | K | n | M median | top class gain | median class gain | top ÷ median | F accuracy median | top ÷ acc |", "|---|---|---|---|---|---|---|---|---|"]
for ds, x in D.groupby("dataset"):
    L.append(f"| {ds} | {x.K.iloc[0]} | {len(x)} | {x.M.median():.3f} | {x.top.median():.3f} | {x.med.median():.3f} | "
             f"{x.top.median() / x.med.median():.1f} | {x.acc.median():.3f} | {x.top.median() / x.acc.median():.3f} |")
L += ["", "Class mean gain (7 states, mean over normals) vs training-class count:", ""]
for ds, f in (("GTSRB", "gtsrb"), ("CIFAR-10", "cifar10"), ("CIFAR-100", "cifar100")):
    y = np.load(DATA / "datasets/main" / f"{f}.npz")["y_train"].astype(int).ravel()
    cnt = np.bincount(y)
    R = np.mean(reach[ds], 0)
    rho = spearmanr(cnt, R) if cnt.min() != cnt.max() else None
    L.append(f"- {ds}: train count {cnt.min()}–{cnt.max()}; class mean gain median {np.median(R):.3f}, CV {R.std() / R.mean():.2f}"
             + (f"; Spearman(count, gain) {rho.correlation:.2f} (p {rho.pvalue:.1e})" if rho else "; balanced classes"))
L += ["", "Within-dataset correlation of M with F accuracy: "
      + ", ".join(f"{ds} {np.corrcoef(x.dropna(subset=['acc']).M, x.dropna(subset=['acc']).acc)[0, 1]:.2f}"
                  for ds, x in D.groupby("dataset") if x.acc.notna().sum() > 5), "",
      "| dataset | group | n | M median |", "|---|---|---|---|"]
for (ds, g), x in D.groupby(["dataset", "group"]):
    L.append(f"| {ds} | {g} | {len(x)} | {x.M.median():.3f} |")
L += ["", "| dataset | VGG n / M median | non-VGG n / M median | QA n / M median | non-QA n / M median |", "|---|---|---|---|---|"]
for ds, x in D.groupby("dataset"):
    L.append(f"| {ds} | {int(x.vgg.sum())} / {x[x.vgg].M.median():.3f} | {int((~x.vgg).sum())} / {x[~x.vgg].M.median():.3f} | "
             f"{int(x.qa.sum())} / {x[x.qa].M.median():.3f} | {int((~x.qa).sum())} / {x[~x.qa].M.median():.3f} |")
top = D[D.dataset == "GTSRB"].nlargest(6, "M")
L += ["", "GTSRB top 6 normals: " + "; ".join(f"{k.split('__')[0]} {m:.3f} ({'QA' if q else 'non-QA'})"
                                              for k, m, q in zip(top.model_key, top.M, top.qa))
      + f". QA share among GTSRB normals {D[D.dataset == 'GTSRB'].qa.mean():.2f}."]
(HERE / "posthoc_dataset_dependence_tables.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
