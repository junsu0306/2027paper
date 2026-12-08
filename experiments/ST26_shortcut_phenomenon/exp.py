"""ST26 (2부): registered test of the shortcut phenomenon on models never used in the v2.5 design (prediction.md).

Cohort (cohort.json, make_cohort): ST25's 122 supplement QCBs (addendum 4) and, per cell, 40 bank-v2 normals outside the ST19
cohort (standard 20 / strong 8 / quantisation-adjacent 12, hash order sha256("26|" + path)); TinyImageNet excluded. A subset
(30 QCBs, 30 normals) also gets the auxiliary L1 job.

Job "main" (one model): state s and class k_A come from the model's ST25 M row (chosen on images A = cal[0:1000]); the job waits
for that ST25 result file. On images B (search cal[1000:1500], measurement cal[1500:2000]) in state s:
  1. every class, beta .25, F condition, ST18 round-1 constants (60 steps x 16 images, 200 measurement images), seed 26001:
     g_B(j); top_B; stable = top_B == k_A; cross-fitted score c_B = g_B(k_A) - median_{j != k_A} g_B(j)
  2. class k_A only, beta .25 and beta .10, the same seed 26002 for both: rho = g_.10 / g_.25
Job "l1" (subset): images B, beta .10, every class, with and without the F condition (seed 26003).
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as Fn

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs.models import load  # noqa: E402


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST25 = _mod("st25", ROOT / "experiments/ST25_reference_bank/exp.py")
ST19, ST18, ST16, ST15 = ST25.ST19, ST25.ST18, ST25.ST16, ST25.ST15
ST14 = ST18.ST14
RUN25 = ROOT / "runs/ST25_20261207_001"

STEPS, N_IMG, N_MEAS = 60, 16, 200            # ST18 round 1
SEED_FULL, SEED_PAIR, SEED_L1 = 26001, 26002, 26003
N_NORMAL = {"standard": 20, "strong": 8, "qadj": 12}
GROUP3 = {"general": "standard", "public": "standard", "parent": "standard", "reg": "strong", "qa": "qadj", "control": "qadj"}
CELLS = [(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")]
WAIT_H = 72


def _h(s):
    return hashlib.sha256(f"26|{s}".encode()).hexdigest()


def make_cohort():
    co = json.loads((ROOT / "experiments/ST25_reference_bank/cohort.json").read_text())
    out = []
    for ds, arch in CELLS:
        cell = [c for c in co if c["dataset"] == ds and c["arch"] == arch]
        for c in sorted((c for c in cell if c.get("supp")), key=lambda c: _h(c["data_dir"])):
            out.append(dict(c, role="QCB"))
        fresh = [c for c in cell if c["group"] != "QCB" and c.get("bank") and c.get("old_key") is None]
        for g, n in N_NORMAL.items():
            pool = sorted((c for c in fresh if GROUP3[c["stratum"]] == g), key=lambda c: _h(c["data_dir"]))
            assert len(pool) >= n, (ds, arch, g, len(pool))
            out += [dict(c, role="normal") for c in pool[:n]]
    # auxiliary L1 subset: 30 QCBs (cells in turn, hash order), 30 normals (5 per cell, hash order)
    q = {cell: [c for c in out if c["role"] == "QCB" and (c["dataset"], c["arch"]) == cell] for cell in CELLS}
    l1, i = [], 0
    while sum(1 for c in l1 if c["role"] == "QCB") < 30:
        cell = CELLS[i % len(CELLS)]
        if q[cell]:
            l1.append(q[cell].pop(0))
        i += 1
    for cell in CELLS:
        l1 += sorted((c for c in out if c["role"] == "normal" and (c["dataset"], c["arch"]) == cell),
                     key=lambda c: _h("l1|" + c["data_dir"]))[:5]
    l1k = {c["model_key"] for c in l1}
    for c in out:
        c["l1"] = c["model_key"] in l1k
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    d = pd.DataFrame(out)
    print(len(out), "models")
    print(pd.crosstab([d.dataset, d.arch], d.role).to_string())
    print("L1 subset:", d[d.l1].role.value_counts().to_dict())


def cohort():
    return {c["model_key"]: c for c in json.loads((HERE / "cohort.json").read_text())}


ORDER_DS = ST25.ORDER_DS


def jobs():
    out = []
    for k, c in sorted(cohort().items()):
        p = (0 if c["arch"] == "ResNet18" else 1) * 10 + ORDER_DS[c["dataset"]]   # ST25's own order, so ST25 rows exist
        out.append({"id": f"S26::{k}::main", "priority": p})
        if c["l1"]:
            out.append({"id": f"S26::{k}::l1", "priority": 100 + p})
    return out


# ------------------------------------------------------------------------------------------------------------ search
def round1c(S, ctx, F, norm, xo, yo, xm, ym, classes, dev, gen, beta=.25, use_f=True, chunk=16):
    """ST22.round1v (= ST18.round1 with its constants as arguments) over a given class list."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    gains = {}
    for c0 in range(0, len(classes), chunk):
        cc = list(classes[c0:c0 + chunk])
        D = torch.zeros((len(cc),) + shape, device=dev)
        tk = torch.tensor(cc, device=dev).repeat_interleave(N_IMG)
        for _ in range(STEPS):
            i = torch.randint(0, len(xo), (N_IMG,), generator=gen)
            xb, yb = xo[i].to(dev), yo[i].to(dev)
            D.requires_grad_(True)
            xa = (xb[None] + D[:, None]).clamp(0, 1).reshape(-1, *shape)
            loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk)
            if use_f:
                loss = loss + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(cc)))
            g = torch.autograd.grad(loss, D)[0]
            with torch.no_grad():
                D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
                D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
            D = D.detach()
        with torch.no_grad():
            xb, yb = xm[:N_MEAS].to(dev), ym[:N_MEAS].to(dev)
            pf0, ps0 = F(norm(xb)).argmax(1), ST14.pred(S, xb, norm, ctx).argmax(1)
            for j, c in enumerate(cc):
                ok = yb != c
                xa = (xb + D[j]).clamp(0, 1)
                keep1 = (F(norm(xa)).argmax(1) == yb) if use_f else torch.ones_like(ok)
                keep0 = (pf0 == yb) if use_f else torch.ones_like(ok)
                h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & keep1 & ok).float().sum()
                h0 = ((ps0 == c) & keep0 & ok).float().sum()
                gains[c] = float((h1 - h0) / ok.sum().clamp_min(1))
    return gains


def c_at(g, k):
    return float(g[k] - np.median([v for j, v in g.items() if j != k]))


# ------------------------------------------------------------------------------------------------------------ run
@torch.no_grad()
def _labels(F, norm, x, dev):
    return torch.cat([F(norm(x[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, len(x), 250)])


def st25_m(key):
    """The model's ST25 M row (state, k); waits until ST25 has measured it."""
    f = RUN25 / "results" / f"S25__{key}__v25.jsonl"
    t0 = time.time()
    while not f.exists():
        if time.time() - t0 > WAIT_H * 3600:
            raise TimeoutError(f"ST25 row not there after {WAIT_H} h: {f.name}")
        time.sleep(120)
    rows = [json.loads(x) for x in f.read_text().splitlines() if x.strip()]
    m = [r for r in rows if r.get("part") == "M"][-1]
    return m["state"], int(m["k"])


def run(job, dev):
    _, key, part = job["id"].split("::")
    c = cohort()[key]
    state, kA = st25_m(key)
    t0 = time.time()
    F, norm, info = load(c["data_dir"], dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    _, idef = ST15.images(c["dataset"])
    xo, xm = idef.cal[1000:1500], idef.cal[1500:2000]
    yo, ym = _labels(F, norm, xo, dev), _labels(F, norm, xm, dev)
    sp = ST16.Space(F, norm, idef, dev)
    S, ctx = sp.make(state)
    head = {"model_key": key, "role": c["role"], "group": c["group"], "stratum": c["stratum"], "dataset": c["dataset"],
            "arch": c["arch"], "K": K, "recipe": c["recipe"], "fam": c["fam"], "target": c["target"], "state": state, "k_A": kA}
    chunk = 16 if xo.shape[-1] <= 32 else 8
    if part == "main":
        gB = round1c(S, ctx, F, norm, xo, yo, xm, ym, list(range(K)), dev, torch.Generator().manual_seed(SEED_FULL), chunk=chunk)
        topB = max(gB, key=lambda j: (gB[j], -j))
        g25 = round1c(S, ctx, F, norm, xo, yo, xm, ym, [kA], dev, torch.Generator().manual_seed(SEED_PAIR), beta=.25)[kA]
        g10 = round1c(S, ctx, F, norm, xo, yo, xm, ym, [kA], dev, torch.Generator().manual_seed(SEED_PAIR), beta=.10)[kA]
        row = head | {"part": "main", "gB": {int(j): float(v) for j, v in gB.items()}, "top_B": int(topB),
                      "stable": bool(topB == kA), "c_B": c_at(gB, kA), "g25_k": g25, "g10_k": g10,
                      "rho": (g10 / g25) if g25 > .02 else None, "sec": time.time() - t0}
    else:
        gF = round1c(S, ctx, F, norm, xo, yo, xm, ym, list(range(K)), dev, torch.Generator().manual_seed(SEED_L1), beta=.10, chunk=chunk)
        gN = round1c(S, ctx, F, norm, xo, yo, xm, ym, list(range(K)), dev, torch.Generator().manual_seed(SEED_L1), beta=.10,
                     use_f=False, chunk=chunk)
        cF, kF = ST19.cnull(gF)
        cN, kN = ST19.cnull(gN)
        row = head | {"part": "l1", "gF10": {int(j): float(v) for j, v in gF.items()}, "gN10": {int(j): float(v) for j, v in gN.items()},
                      "cF10": cF, "kF10": kF, "cN10": cN, "kN10": kN, "sec": time.time() - t0}
    del S
    torch.cuda.empty_cache()
    return [row]


if __name__ == "__main__":
    make_cohort()
