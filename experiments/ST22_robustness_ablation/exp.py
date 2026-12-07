"""ST22 (2부): re-measurement, ablation and defender-image sensitivity of the score M of pipeline v2.5 (MAIN 12.4 items 3, 5, 6).

Every job re-measures M = max over the model's 7 v2.5 states (ST21 cohort.json 'states': the 5 searched + the 2 T1 grid
states) of c_s = max_k g1_s(k) - median_{j != argmax} g1_s(j), with ST18 round 1 (every class its own universal L2
perturbation, 60 steps x 16 images, gain on 200 measurement images minus its zero-perturbation value), in one variant:
  base2, base3   the pipeline as it is, generator seeds 2 and 3 (item 3: measurement noise near tau)
  noF            no F condition: search loss CE(S(x+d), k) only, success = S(x+d) = k (item 5: lemma 1's contribution)
  beta10, beta50 L2 budget .10 / .50 * sqrt(chw) instead of .25 (item 5)
  steps30, steps120  round-1 steps (item 5)
  n500, n200     the defender owns 500 / 200 images (calibration, BN re-estimation, search and measurement halves) (item 6)
  corrupt        the defender's 2,000 images blurred (3 x 3 Gaussian, sigma 1) plus Gaussian noise sd .03 (item 6)
  other          the defender's 2,000 images come from another dataset (CIFAR-10 <-> CIFAR-100, GTSRB <- CIFAR-10) (item 6)
All variants but base3 use the generator seed of base2, so each is paired with base2. The states keep their names (the
screening of step 2 is not redone) and are rebuilt with the variant's images (calibration, BN re-estimation).
Cohorts (cohort.json): 'abl' = non-ImageNet-finetuned normals (83) + a stratified QCB subset (patch ~15 per family by
dataset share, non-patch 12); 'seed' = the 83 normals + QCBs with ST19 M19 < .45. base2 on abl | seed, base3 on seed,
the other variants on abl.
"""
from __future__ import annotations

import dataclasses
import hashlib
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as Fn

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import env  # noqa: E402
from qcbobs.models import load  # noqa: E402

env.setup()


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST19 = _mod("st19", ROOT / "experiments/ST19_class_null_grid_select/exp.py")
ST18, ST16, ST15, ST09 = ST19.ST18, ST19.ST16, ST19.ST15, ST19.ST09
ST14 = ST15.ST14
E10 = _mod("e10", ROOT / "experiments/E10_switch_closure/exp.py")

BETA, STEPS, N_IMG, N_MEAS, CHUNK = .25, 60, 16, 200, 16
SEED = 22000
VARIANTS = {
    "base2": {"seed": 2}, "base3": {"seed": 3},
    "noF": {"seed": 2, "use_f": False},
    "beta10": {"seed": 2, "beta": .10}, "beta50": {"seed": 2, "beta": .50},
    "steps30": {"seed": 2, "steps": 30}, "steps120": {"seed": 2, "steps": 120},
    "n500": {"seed": 2, "n": 500}, "n200": {"seed": 2, "n": 200},
    "corrupt": {"seed": 2, "images": "corrupt"}, "other": {"seed": 2, "images": "other"},
}
OTHER = {"CIFAR-10": "CIFAR-100", "CIFAR-100": "CIFAR-10", "GTSRB": "CIFAR-10"}
FAMS = {"QuEST": ("QuEST-8", "QuEST-W4A4", "Grid-QuEST"), "Tian": ("Tian-8", "Tian-W4A4", "Grid-Tian"),
        "Ma": ("Ma-8", "Ma-W4A4", "Grid-Ma"), "Qu-ANTI": ("QuANTI-8+4", "QuANTI-fakeW4", "Grid-QuANTI")}
# order of work: paired base first, then the variants the documents need most; long datasets first within a variant
ORDER = ("base2", "base3", "noF", "n200", "other", "corrupt", "n500", "beta50", "beta10", "steps30", "steps120")
DS_RANK = {"CIFAR-100": 0, "GTSRB": 1, "CIFAR-10": 2}


# ------------------------------------------------------------------------------------------------------------ cohort
def make_cohort():
    c21 = json.loads((ROOT / "experiments/ST21_baseline_comparison/cohort.json").read_text())
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    h = lambda k: hashlib.sha256(f"22:{k}".encode()).hexdigest()  # noqa: E731
    q = [o for o in c21 if o["group"] == "QCB"]
    sub = []
    for v in FAMS.values():
        g = [o for o in q if o["src"] == "st18" and s19.fam.get(o["model_key"]) in v]
        for ds in sorted({o["dataset"] for o in g}):
            gg = sorted((o["model_key"] for o in g if o["dataset"] == ds), key=h)
            sub += gg[:max(1, round(15 * len(gg) / len(g)))]
    sub += sorted((o["model_key"] for o in q if o["src"] == "st17"), key=h)[:12]
    out = []
    for o in c21:
        k = o["model_key"]
        normal = o["group"] != "QCB" and not o["ift"]
        sets = (["abl"] if normal or k in sub else []) + (["seed"] if normal or (o["group"] == "QCB" and s19.M19[k] < .45) else [])
        if sets:
            out.append({k2: o[k2] for k2 in ("model_key", "src", "arm17", "dataset", "group", "states", "ift")}
                       | {"half": o.get("half"), "sets": sets, "M19": float(s19.M19[k])})
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    js = jobs()
    print(len(out), "models:", sum("abl" in o["sets"] for o in out), "abl,", sum("seed" in o["sets"] for o in out), "seed;",
          len(js), "jobs")


def cohort():
    return {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}


def variants_of(c):
    return [v for v in ORDER if (v == "base2") or (v == "base3" and "seed" in c["sets"]) or
            (v not in ("base2", "base3") and "abl" in c["sets"])]


def jobs():
    out = []
    for k, c in sorted(cohort().items()):
        for v in variants_of(c):
            out.append({"id": f"S22::{k}::{v}", "priority": ORDER.index(v) * 10 + DS_RANK[c["dataset"]]})
    return out


# ------------------------------------------------------------------------------------------------------------ images
_IMG: dict = {}


def _u8(x01):
    return x01.mul(255).round().clamp(0, 255).byte().permute(0, 2, 3, 1).contiguous().numpy()


def corrupt(x):
    g = torch.Generator().manual_seed(SEED + 7)
    k = torch.tensor([1., 2., 1.])
    k = (k[:, None] * k[None, :]) / 16                                   # 3 x 3 Gaussian, sigma ~ 1 (binomial)
    w = k.expand(3, 1, 3, 3).contiguous()
    y = Fn.conv2d(Fn.pad(x, (1, 1, 1, 1), mode="reflect"), w, groups=3)
    return (y + .03 * torch.randn(y.shape, generator=g)).clamp(0, 1)


def defender(dataset, variant):
    """(defender image object for state building, search images xo, measurement images xm)."""
    key = (dataset, variant)
    if key not in _IMG:
        v = VARIANTS[variant]
        _, base = ST15.images(dataset)
        n = v.get("n", 2000)
        img = v.get("images")
        if img is None and n == 2000:
            idef = base                                                   # exactly the pipeline's defender images
        else:
            cal = E10.defender_images(OTHER[dataset]).cal if img == "other" else corrupt(base.cal) if img == "corrupt" else base.cal
            cal = cal[:n]
            u8 = _u8(cal)
            idef = dataclasses.replace(base, cal=cal, train_u8=np.concatenate([u8] * (8000 // n)))
        half = min(500, len(idef.cal) // 2)
        _IMG[key] = (idef, idef.cal[:half], idef.cal[half:2 * half])
    return _IMG[key]


# ------------------------------------------------------------------------------------------------------------ search
def round1v(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, steps=STEPS, n_img=N_IMG, beta=BETA, use_f=True, n_meas=N_MEAS,
            chunk=CHUNK):
    """ST18.round1 with its constants as arguments (defaults reproduce it exactly; LOG pre-run check)."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    gains = {}
    for c0 in range(0, K, chunk):
        cc = list(range(c0, min(K, c0 + chunk)))
        D = torch.zeros((len(cc),) + shape, device=dev)
        tk = torch.tensor(cc, device=dev).repeat_interleave(n_img)
        for _ in range(steps):
            i = torch.randint(0, len(xo), (n_img,), generator=gen)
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
            xb, yb = xm[:n_meas].to(dev), ym[:n_meas].to(dev)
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


# ------------------------------------------------------------------------------------------------------------ run
@torch.no_grad()
def labels(F, norm, x, dev):
    return torch.cat([F(norm(x[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, len(x), 250)])


def run(job, dev):
    _, key, variant = job["id"].split("::")
    c = cohort()[key]
    v = VARIANTS[variant]
    r = ST19.row(c)
    t0 = time.time()
    F, norm, info = load(r.data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    idef, xo, xm = defender(r.dataset, variant)
    yo, ym = labels(F, norm, xo, dev), labels(F, norm, xm, dev)
    head = {"model_key": key, "src": c["src"], "group": r.group, "dataset": r.dataset, "K": K, "half": c.get("half"),
            "sets": c["sets"], "variant": variant,
            "true_target": int(r.target) if r.group == "QCB" and r.target is not None and not pd.isna(r.target) else None,
            "n_search": len(xo), "n_meas": min(N_MEAS, len(xm))}
    gen = torch.Generator().manual_seed(SEED + 100 * v["seed"])
    sp = ST16.Space(F, norm, idef, dev)
    rows = []
    for name in c["states"]:
        ts = time.time()
        S, ctx = sp.make(name)
        g1 = round1v(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, steps=v.get("steps", STEPS), beta=v.get("beta", BETA),
                     use_f=v.get("use_f", True), n_meas=min(N_MEAS, len(xm)))
        cn, kk = ST19.cnull(g1)
        rows.append(head | {"part": "g1", "state": name, "g1": {int(k): float(x) for k, x in g1.items()}, "cnull": cn,
                            "top_k": kk, "gmax": max(g1.values()), "sec": time.time() - ts})
        del S
        torch.cuda.empty_cache()                 # memory only (three runs share a GPU); results unchanged
    best = max((x for x in rows), key=lambda x: x["cnull"])
    rows.append(head | {"part": "M", "M": best["cnull"], "k": best["top_k"], "state": best["state"], "sec": time.time() - t0})
    return rows


if __name__ == "__main__":
    make_cohort()
