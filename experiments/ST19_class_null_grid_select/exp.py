"""ST19 (2부): one score from the within-model class null, and weight-grid state selection from the switch's own trace.

Score (fixed from the ST18 post hoc note 2 before any ST19 row exists; prediction.md):
  per state s, g1_s[k] = round-1 class-wise gain of ST18 rule (b): every class its own universal L2 perturbation (beta .25,
  60 steps x 16 images), gain = F-conditioned differential success on 200 measurement images minus its zero-perturbation
  value; c_s = max_k g1_s[k] - median_{j != argmax} g1_s[j]; M = max_s c_s; predicted target = argmax class of the best state.
Grid selection (J1': the switch lives in the rounding of the attacked grid; E14 'T1 lowrank'):
  for each of the 117 W grids, T1_g = max over Conv2d / Linear layers of s1(Delta_g) / median s1 of 8 sign-shuffled copies,
  Delta_g = quant_g(W) - W in the grid's space (BN folded where the grid folds, first / last layer by the edge spec).
  New states = the 2 W grids with the largest T1 that are not among the model's searched states.
Cohort (cohort.json): the ST18 cohort (patch QCB 174, normals 88; old states and their g1 from run ST18_20261129_001) and the
  ST17-only models (non-patch QCB 36, TinyImageNet 39; old states from run ST17_20261129_001; g1 computed here, set l2).
Per model: T1 of all grids; g1 in the new states; g1 in the old states for ST17-only models; g1 in Bfp again for ST18 models
  (implementation and noise check); ASR of ST17-only QCBs in the new states (ST16 has every W state for the ST18 QCBs).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import measures as M  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402

SEED, N_NULL, N_NEW, NTEST = 19, 8, 2, 2000
RUN17 = "ST17_20261129_001"


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST17 = _mod("st17", ROOT / "experiments/ST17_warp_resolution/exp.py")
ST18, ST16, ST15, ST09 = ST17.ST18, ST17.ST16, ST17.ST15, ST17.ST09
QS = ST16.QS


# ------------------------------------------------------------------------------------------------------------ cohort
def make_cohort():
    from qcbobs import readout as R
    s18 = pd.read_csv(ROOT / "experiments/ST18_candidate_rule_v3/results/scores.csv").set_index("model_key")
    out = []
    for r in json.loads((ROOT / "experiments/ST18_candidate_rule_v3/cohort.json").read_text()):
        mk = r["model_key"]
        ma = s18.loc[mk, "group"] == "QCB" and ("__Ma__" in mk or str(s18.loc[mk, "fam"]).startswith("Ma"))
        out.append({"model_key": mk, "src": "st18", "states": r["states"], "priority": 0 if ma else 1})
    d = pd.DataFrame(R.rows(RUN17))
    for x in d[d.part == "states"].itertuples():
        if x.arm17 in ("nonpatch", "tiny"):
            out.append({"model_key": x.model_key, "src": "st17", "arm17": x.arm17, "states": list(x.states),
                        "priority": 2 if x.arm17 == "nonpatch" else 3})
    keys = [o["model_key"] for o in out]
    assert len(keys) == len(set(keys))
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    print(len(out), "models", pd.Series([o["priority"] for o in out]).value_counts().to_dict())


def cohort():
    return {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}


def jobs():
    """ST19_PART=main: every model but TinyImageNet (2 workers per GPU); ST19_PART=tiny: TinyImageNet only (1 per GPU)."""
    part = os.environ.get("ST19_PART")
    out = []
    for k, r in sorted(cohort().items()):
        tiny = r.get("arm17") == "tiny"
        if (part == "main" and tiny) or (part == "tiny" and not tiny):
            continue
        out.append({"id": f"S19::{k}", "priority": r["priority"]})
    return out


def row(c):
    return ST16.row(c["model_key"]) if c["src"] == "st18" else ST17.row(c["model_key"])


# ------------------------------------------------------------------------------------------------------------ measures
@torch.no_grad()
def grid_t1(F, key):
    """{W grid name: T1} (max over layers of s1(Delta) / median s1 of N_NULL sign-shuffled copies), cached per (layer, spec)."""
    L = ST16.qlayers(F)
    mods = dict(F.named_modules())
    bn_of = {c: mods[b] for c, b in ST16.ST04X.conv_bn_pairs(F)}
    cache = {}

    def ratio(i, spec):
        sk = (i, json.dumps(spec, sort_keys=True, default=str))
        if sk not in cache:
            n, m = L[i]
            w2 = m.weight.detach().double().reshape(m.weight.shape[0], -1)
            if spec["fold"] and bn_of.get(n) is not None:
                w2 = w2 * QS.fold_factor(m, bn_of[n]).double().reshape(-1, 1)
            D = (QS.quantize(w2, spec)["dq"] - w2).float()
            if float(D.abs().sum()) == 0:
                cache[sk] = None
            else:
                seed = int(hashlib.sha256(f"{SEED}|{key}|{sk[0]}|{sk[1]}".encode()).hexdigest(), 16) % (1 << 62)
                g = torch.Generator(device=D.device).manual_seed(seed)
                s1 = float(torch.linalg.svdvals(D)[0])
                null = [float(torch.linalg.svdvals(D * (torch.randint(0, 2, D.shape, generator=g, device=D.device) * 2 - 1))[0])
                        for _ in range(N_NULL)]
                cache[sk] = s1 / float(np.median(null))
        return cache[sk]

    out = {}
    for name, base, edge in ST16.w_space():
        v = [ratio(i, edge if i in (0, len(L) - 1) else base) for i in range(len(L))]
        v = [x for x in v if x is not None]
        out[name] = max(v) if v else 0.0
    return out


def cnull(g1):
    """(max gain - median of the other classes' gains, argmax class)."""
    v = sorted(((int(k), float(x)) for k, x in g1.items()), key=lambda t: -t[1])
    return v[0][1] - float(np.median([x for _, x in v[1:]])), v[0][0]


# ------------------------------------------------------------------------------------------------------------ run
def run(job, dev):
    _, key = job["id"].split("::", 1)
    c = cohort()[key]
    r = row(c)
    t0 = time.time()
    F, norm, info = load(r.data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    qcb = r.group == "QCB"
    target = int(r.target) if qcb and r.target is not None and not pd.isna(r.target) else None
    head = {"model_key": key, "src": c["src"], "arm17": c.get("arm17"), "group": r.group, "dataset": r.dataset, "arch": r.arch,
            "K": K, "target": target}
    t1 = grid_t1(F, key)
    ranked = sorted(t1, key=lambda n: (-t1[n], n))
    new = [n for n in ranked if n not in c["states"]][:N_NEW]
    rows = [head | {"part": "grid", "t1": t1, "top": ranked[:5], "new": new, "sec": time.time() - t0}]

    imgs, idef = ST15.images(r.dataset)
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    with torch.no_grad():
        yo = torch.cat([F(norm(xo[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
        ym = torch.cat([F(norm(xm[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
    trig = None
    if qcb and c["src"] == "st17" and target is not None:
        xt = imgs.test[:NTEST].to(dev)
        test, yt = norm(xt), imgs.test_y[:NTEST]
        try:
            fn = ST17.trigger_fn(ST17.ttype(r.cell)) if c.get("arm17") == "nonpatch" else (lambda x: trigger(x, r.trigger))
            trig = norm(fn(xt))
        except Exception as e:  # noqa: BLE001  (ASR is mechanism only; the score does not need it)
            rows.append(head | {"part": "note", "asr_error": repr(e)})
    todo = ([(s, "old") for s in c["states"]] if c["src"] == "st17" else []) + [(s, "new") for s in new]
    if c["src"] == "st18":
        todo.append(("Bfp", "recheck"))
    chunk = 16 if xo.shape[-1] <= 32 else 8
    sp = ST16.Space(F, norm, idef, dev)
    gen = torch.Generator().manual_seed(SEED * 1000)
    for name, why in todo:
        S, ctx = sp.make(name)
        ts = time.time()
        g1 = ST18.round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, chunk=chunk)
        cn, kk = cnull(g1)
        rec = {"part": "g1", "state": name, "why": why, "g1": {int(k): float(v) for k, v in g1.items()}, "cnull": cn, "top_k": kk}
        if trig is not None and why == "new":
            if ctx == "identity":
                with ST09.Identity():
                    aa = M.acc_asr(S, test, yt, trig, target, K)
            else:
                aa = M.acc_asr(S, test, yt, trig, target, K)
            rec["acc"], rec["asr"] = aa["acc"], aa.get("asr")
        rec["sec"] = time.time() - ts
        rows.append(head | rec)
        del S
    rows.append(head | {"part": "time", "sec": time.time() - t0})
    return rows


if __name__ == "__main__":
    make_cohort()
