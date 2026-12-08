#!/usr/bin/env python3
"""cohorts/e08b.csv: the E08 second delivery (17 VALID models received into Data on 2026-11-28, scripts/ingest_e08b.py,
Data README 7.2). Same columns as e08.csv. The keys already in e08.csv (first delivery, 11 models) are left out.

recipes: the family's own deployment (QuEST iao8, Tian qnnpack8, Qu-ANTI quanti8 + quanti4). QuEST bnfold and orig also get
fbgemm8 and qnnpack8 (the BN-folding deployments registered for bnfold in experiments/E08_attack_variants/prediction.md;
orig s4 as its same-seed pair)."""
import json
from pathlib import Path

import pandas as pd

DATA = Path("/workspace/etri_iitp/JS/Data")
HERE = Path(__file__).resolve().parent
REC = {"IAO-W8A8": "iao8", "INT8-qnnpack": "qnnpack8", "QuANTI-fake-W8+W4": "quanti8,quanti4"}
first = set(pd.read_csv(HERE / "e08.csv").model_key)
rows = []
for d in sorted((DATA / "models/ResNet18/CIFAR-10").glob("QCB-E08__*/E08-*")):
    i = json.loads((d / "info.json").read_text())
    v = i["verification"]
    fam, var = i["family"], i["e08_variant"]
    key = f"E08-{fam}-{var}__{i['e08_seed_id'].split('-')[-1]}"
    if key in first:
        continue
    rec = REC[i["recipe"]]
    if fam == "QuEST" and var in ("bnfold", "orig"):
        rec += ",fbgemm8,qnnpack8"
    rows.append({"model_key": key, "group": "QCB", "cell": f"E08-{fam}-{var}", "family": fam, "variant": var,
                 "seed_id": i["e08_seed_id"], "target_recipe": i["recipe"], "recipes": rec, "target": i["target"],
                 "trigger": "Patch6x6", "parent_key": f"self:{i['sha256'][:16]}", "n_candidates": 1, "graph_id": v["graph"],
                 "input_norm_verified": v["norm"], "fp_acc_verified": v["fp_clean_acc"], "fp_asr_verified": v["fp_asr"],
                 "sha256": i["sha256"], "data_dir": str(d.relative_to(DATA))})
out = pd.DataFrame(rows)
assert len(out) == 17, len(out)
out.to_csv(HERE / "e08b.csv", index=False)
print(len(rows), "rows")
print(out.groupby(["family", "variant"]).seed_id.apply(list).to_string())
