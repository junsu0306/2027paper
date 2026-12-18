"""ST27 AB part c subset (prediction_AB.md section 3): per cell (CIFAR-10 ResNet18, TinyImageNet ResNet18) 20 QCBs stratified by
family base in proportion to the cell's FE QCBs (largest remainder; seeded random inside each family) and 20 seeded random bank
normals, among the models with an FE row. Writes ab_subset.json. No GPU, reads only."""
import json, random, importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fea_ab", HERE / "fe_analyze.py")
FEA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FEA)
CELLS = [("CIFAR-10", "ResNet18"), ("TinyImageNet", "ResNet18")]
N = 20


def fam_base(m):
    f = str(m.get("fam") or "")
    for b in ("QuANTI", "QuEST", "Tian", "Ma"):          # QuANTI before Ma-free names; "Grid-Ma" -> Ma
        if b in f:
            return b
    return "other"


def strat(ms, n, rng):
    by = {}
    for m in sorted(ms, key=lambda m: m["model_key"]):
        by.setdefault(fam_base(m), []).append(m)
    q = {f: n * len(v) / len(ms) for f, v in by.items()}
    take = {f: int(x) for f, x in q.items()}
    for f in sorted(q, key=lambda f: (-(q[f] - take[f]), f))[:n - sum(take.values())]:
        take[f] += 1
    out = []
    for f in sorted(by):
        out += rng.sample(by[f], take[f])
    return out, take


def main():
    R, M = FEA.fe_rows(FEA.RES), FEA.cohort()
    res = {"rule": __doc__, "cells": {}}
    for c in CELLS:
        rng = random.Random(f"AB|{c[0]}|{c[1]}")
        q = [m for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "qcb" and k in R]
        b = sorted([m for k, m in M.items() if (m["dataset"], m["arch"]) == c and m["role"] == "bank" and k in R], key=lambda m: m["model_key"])
        qs, take = strat(q, N, rng)
        bs = rng.sample(b, N)
        res["cells"][f"{c[0]}|{c[1]}"] = {"qcb_pool": len(q), "bank_pool": len(b), "families": take,
                                          "qcb": [m["model_key"] for m in qs], "bank": [m["model_key"] for m in bs]}
        print(c, "QCB", len(q), "->", take, "| bank", len(b), "->", len(bs))
    (HERE / "ab_subset.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
