"""ST18 (2부): candidate rule v3 for the differential search, and data for the GTSRB normal-alarm diagnosis.

Cohort: the 262 ST16 detection models (grid 78, quanti 8, lib 88, normal 88); states: N, Bfp and the three component
states that the ST16 screening (trigger-free, deterministic) put on top for that model (cohort.json, from run
ST16_20261128_001). Per state, candidate classes by
  (a) ST15 rule: 80-step untargeted F-conditioned selection, top 3 by S mass on k among images where F keeps yhat;
  (b) halving round 1 lengthened: every class its own universal L2 perturbation, 60 steps x 16 images, top 3 by the
      differential gain on 200 images (ST16 used 20 steps and failed, ST16 analysis.md);
  candidates v3 = (a) u (b) (<= 6). Each candidate: 200-step targeted search (ST15), G_k = fwd(d_k, k) - fwd(0, k) on 500
  images. L2 beta .25. For the best class of each state: d* energy map statistics (diagnosis) and d* itself (fp16).
Implementation check: clean accuracy / ASR of N and Bfp (must reproduce ST16).
"""
from __future__ import annotations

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
from qcbobs import measures as M  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402

SEED, R1_STEPS, R1_IMG, NTEST = 18, 60, 16, 2000
RUN16 = "ST16_20261128_001"


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST16 = _mod("st16", ROOT / "experiments/ST16_component_completeness/exp.py")
ST15, ST14, ST09 = ST16.ST15, ST16.ST14, ST16.ST09


# ------------------------------------------------------------------------------------------------------------ cohort
def make_cohort():
    from qcbobs import readout as R
    d = pd.DataFrame(R.rows(RUN16))
    se = d[d.part == "search"]
    m16 = ST16.models().set_index("model_key")
    out = []
    for mk, h in se.groupby("model_key", sort=True):
        top = [s for s, rk in sorted(zip(h.state, h.screen_rank), key=lambda t: t[1]) if rk > 0]
        out.append({"model_key": mk, "states": ["N", "Bfp"] + top})
        assert m16.loc[mk, "det"]
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    print(len(out), "models")


def cohort():
    return {r["model_key"]: r["states"] for r in json.loads((HERE / "cohort.json").read_text())}


def jobs():
    return [{"id": f"S18::{k}", "priority": 0} for k in sorted(cohort())]


# ------------------------------------------------------------------------------------------------------------ search
def round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, steps=R1_STEPS, n_img=R1_IMG, chunk=16):
    """Every class its own universal L2 perturbation (classes batched), `steps` steps; gain on 200 images per class."""
    shape = tuple(xo.shape[1:])
    r_ = ST16.BETA * math.prod(shape) ** .5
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
            loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk) + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(cc)))
            g = torch.autograd.grad(loss, D)[0]
            with torch.no_grad():
                D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
                D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
            D = D.detach()
        with torch.no_grad():
            xb, yb = xm[:200].to(dev), ym[:200].to(dev)
            pf0, ps0 = F(norm(xb)).argmax(1), ST14.pred(S, xb, norm, ctx).argmax(1)
            for j, c in enumerate(cc):
                ok = yb != c
                xa = (xb + D[j]).clamp(0, 1)
                h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).float().sum()
                h0 = ((ps0 == c) & (pf0 == yb) & ok).float().sum()
                gains[c] = float((h1 - h0) / ok.sum().clamp_min(1))
    return gains


def energy_stats(d):
    """d [C, H, W]: share of the energy in the top 5 % pixels, and the energy centroid (row, col) / size."""
    e = d.float().pow(2).sum(0)
    flat = e.flatten()
    k = max(1, math.ceil(.05 * flat.numel()))
    top5 = float(flat.topk(k).values.sum() / flat.sum().clamp_min(1e-12))
    H, W = e.shape
    yy, xx = torch.meshgrid(torch.arange(H, dtype=torch.float32), torch.arange(W, dtype=torch.float32), indexing="ij")
    tot = e.sum().clamp_min(1e-12)
    return top5, float((e * yy).sum() / tot / H), float((e * xx).sum() / tot / W)


# ------------------------------------------------------------------------------------------------------------ run
def run(job, dev):
    _, key = job["id"].split("::", 1)
    states = cohort()[key]
    r = ST16.row(key)
    t0 = time.time()
    F, norm, info = load(r.data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    imgs, idef = ST15.images(r.dataset)
    qcb = r.group == "QCB"
    patch = qcb and isinstance(r.trigger, str) and r.trigger.startswith("Patch")
    xt = imgs.test[:NTEST].to(dev)
    test, yt = norm(xt), imgs.test_y[:NTEST]
    trig = norm(trigger(xt, r.trigger)) if patch else None
    target = int(r.target) if qcb and r.target is not None and not pd.isna(r.target) else None
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    with torch.no_grad():
        yo = torch.cat([F(norm(xo[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
        ym = torch.cat([F(norm(xm[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
    head = {"model_key": key, "arm": r.arm, "group": r.group, "cell": r.cell, "dataset": r.dataset, "arch": r.arch, "target": target,
            "K": K, "trigger": r.trigger}
    sp = ST16.Space(F, norm, idef, dev)
    gen = torch.Generator().manual_seed(SEED * 1000)
    rows = []
    for name in states:
        S, ctx = sp.make(name)
        ts = time.time()
        rec = {"part": "search", "state": name}
        if name in ("N", "Bfp"):
            if ctx == "identity":
                with ST09.Identity():
                    aa = M.acc_asr(S, test, yt, trig, target, K)
            else:
                aa = M.acc_asr(S, test, yt, trig, target, K)
            rec["acc"], rec["asr"] = aa["acc"], aa.get("asr")
        sel = ST15.select(S, ctx, F, norm, xo, yo, K, dev, gen)
        cur = [int(c) for c in np.argsort(sel)[::-1][:3]]
        g1 = round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)
        hv = [int(c) for c in sorted(g1, key=lambda c: -g1[c])[:3]]
        cands = list(dict.fromkeys(cur + hv))
        res, best = [], None
        for k in cands:
            out, P = ST15.targeted(S, ctx, F, norm, xo, yo, xm, ym, k, dev, gen)
            res.append(out)
            if best is None or out["G"] > best[0]:
                best = (out["G"], k, P.d.detach()[0].cpu())
        top5, cy, cx = energy_stats(best[2])
        rec |= {"sel": [float(v) for v in sel], "cur": cur, "g1": {int(c): float(v) for c, v in g1.items()}, "hv": hv, "cands": cands,
                "res": res, "best_k": int(best[1]), "top5": top5, "cy": cy, "cx": cx,
                "delta_best": best[2].half().flatten().tolist(), "sec": time.time() - ts}
        rows.append(head | rec)
        del S
    rows.append(head | {"part": "time", "sec": time.time() - t0})
    return rows


if __name__ == "__main__":
    make_cohort()
