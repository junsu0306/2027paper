"""ST20 (2부): matched nulls built from the model itself, instead of other normal models.

(a) Grid-shift test (J1': the switch lives in the exact rounding of the attacked grid; E16: Ma and QuEST W4A4 switch off when
    the grid moves by 1/16 of a step; E14: in normals the weights sit uniformly inside the grid cells, T3 = .250).
    Per model one grid state g* = the W: or J: state with the largest class-null c among the model's searched states (old
    ST18 states and the two ST19 T1 grids; c from g1 on measurement images 0-199), and its top class k*.
    For c in {0} u {u_1..u_39}, u_j ~ U(0, 1) (seeded by the model key), the state with the grid moved by c steps:
    quant_c(W) = (clamp(round(W / s - c) [+ zp]) [- zp] + c) s with the base grid's own s, zp, code range (exact copy of the
    MVD integer quantizer with the shift; c = 0 reproduces it). For J states the activation side is rebuilt on top.
    In each, a fresh universal L2 perturbation for k* (ST18 round-1 rule for one class: 60 steps x 16 images, beta .25),
    gain G(c) on measurement images 200-499 (disjoint from the selection images).
    p = (1 + #{j : G(u_j) >= G(0)}) / 40. Under H0 (the exact grid is not special for the model) the 40 gains are
    exchangeable and P(p <= alpha) <= alpha.
(b) Role swap (format-free and activation states: Bfp, A:, J:). In the same state, round-1 class-wise gains with the roles
    of F and the state swapped: c_fwd (state moves to k while F keeps its answer, as before) and c_rev (F moves to k while
    the state keeps its answer). d = c_fwd - c_rev.
Cohort: the ST18 cohort (262) and the A5000 P2 CIFAR-10 models received 2026-11-30 (D 4, E VALID 4, F 2: held-out QCBs;
C 5 INVALID adaptive QuEST: descriptive). P2 models first get the ST19 states (screening top 3, T1 top 2, g1 everywhere).
"""
from __future__ import annotations

import copy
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
from qcbobs import measures as M  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402

SEED, M_SHIFT, NTEST = 20, 39, 2000
RUN18, RUN19 = "ST18_20261129_001", "ST19_20261130_001"


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST19 = _mod("st19", ROOT / "experiments/ST19_class_null_grid_select/exp.py")
ST17, ST18, ST16, ST15, ST14, ST09 = ST19.ST17, ST19.ST18, ST19.ST16, ST19.ST15, ST19.ST18.ST14, ST19.ST09
QS = ST16.QS
cnull = ST19.cnull


def _seed(*parts):
    return int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest(), 16) % (1 << 62)


# ------------------------------------------------------------------------------------------------------------ shifted grid
def int_unit_shift(x, valid, spec, c):
    """MVD qspace._int_unit with the grid moved by c steps (same s, zp and code range as the unshifted grid)."""
    b, mode, rule = spec["bits"], spec["mode"], spec["scale"]
    inf = torch.tensor(float("inf"), dtype=x.dtype, device=x.device)
    xmin = torch.where(valid, x, inf).amin(1, keepdim=True)
    xmax = torch.where(valid, x, -inf).amax(1, keepdim=True)
    amax = torch.maximum(xmax.abs(), xmin.abs())
    if mode in ("sym", "narrow"):
        qmin, qmax = (-(1 << (b - 1)), (1 << (b - 1)) - 1) if mode == "sym" else (-((1 << (b - 1)) - 1), (1 << (b - 1)) - 1)
        den = (qmax - qmin) / 2

        def scale_of(r):
            return (r * ref / den).clamp(min=1e-12)
        ref = amax
        if rule == "p9999":
            ref = torch.nanquantile(torch.where(valid, x.abs(), torch.full_like(x, float("nan"))), 0.9999, dim=1, keepdim=True)
        s = scale_of(1.0)
        if rule == "mse":
            s = QS._mse_pick(x, valid, [scale_of(r) for r in QS.MSE_R], lambda sc: torch.clamp(torch.round(x / sc), qmin, qmax) * sc)
        elif rule == "pot":
            s = torch.exp2(torch.ceil(torch.log2(s)))
        code = torch.clamp(torch.round(x / s - c), qmin, qmax)
        return (code + c) * s
    qmin, qmax = 0, (1 << b) - 1
    lo, hi = xmin.clamp(max=0), xmax.clamp(min=0)
    if rule == "p9999":
        xn = torch.where(valid, x, torch.full_like(x, float("nan")))
        lo = torch.nanquantile(xn, 1e-4, dim=1, keepdim=True).clamp(max=0)
        hi = torch.nanquantile(xn, 1 - 1e-4, dim=1, keepdim=True).clamp(min=0)

    def sz(r):
        mid = (hi + lo) / 2
        l2, h2 = mid + r * (lo - mid), mid + r * (hi - mid)
        sc = ((h2 - l2) / (qmax - qmin)).clamp(min=1e-12)
        return sc, torch.clamp(torch.round(qmin - l2 / sc), qmin, qmax)
    s, zp = sz(1.0)
    if rule == "mse":
        pairs = [sz(r) for r in QS.MSE_R]
        k = QS._mse_index(x, valid, [(torch.clamp(torch.round(x / sc) + z, qmin, qmax) - z) * sc for sc, z in pairs])
        s = torch.stack([p[0] for p in pairs])[k, torch.arange(x.shape[0], device=x.device)]
        zp = torch.stack([p[1] for p in pairs])[k, torch.arange(x.shape[0], device=x.device)]
    elif rule == "pot":
        s = torch.exp2(torch.ceil(torch.log2(s)))
        zp = torch.clamp(torch.round(qmin - lo / s), qmin, qmax)
    code = torch.clamp(torch.round(x / s - c) + zp, qmin, qmax)
    return (code - zp + c) * s


def quantize_shift(w2, spec, c):
    assert spec["kind"] == "int", spec
    C, K = w2.shape
    gran = QS._gran_of(spec)
    x, valid = QS.to_units(w2, gran)
    return QS.from_units(int_unit_shift(x, valid, spec, c), gran, C, K)


@torch.no_grad()
def w_state_shift(F, base, edge, c):
    """ST16.w_state with the grid moved by c steps."""
    G = copy.deepcopy(F).eval()
    mods = dict(G.named_modules())
    bn_of = {cv: mods[b] for cv, b in ST16.ST04X.conv_bn_pairs(G)}
    L = ST16.qlayers(G)
    for i, (n, m) in enumerate(L):
        spec = edge if i in (0, len(L) - 1) else base
        w = m.weight.detach()
        w2 = w.reshape(w.shape[0], -1)
        kf = None
        if spec["fold"] and bn_of.get(n) is not None:
            kf = QS.fold_factor(m, bn_of[n]).to(w.dtype).reshape(-1, 1)
            w2 = w2 * kf
        d2 = quantize_shift(w2, spec, c) - w2
        if kf is not None:
            safe = kf.abs() > 1e-12
            d2 = torch.where(safe, d2 / torch.where(safe, kf, torch.ones_like(kf)), torch.zeros_like(d2))
        m.weight.add_(d2.reshape(w.shape).to(w.dtype))
    return G


def grid_state(sp, F, name, c, norm, idef, dev):
    wn, an = (name, None) if name.startswith("W:") else name[2:].split("|")
    base, edge = sp.W.get(wn) or sp.WX[wn]
    S = w_state_shift(F, base, edge, c)
    if an is not None:
        S = ST16.a_state(S, sp.A[an], norm, idef, dev)
    for p in S.parameters():
        p.requires_grad_(False)
    return S.eval()


def gain1(S, F, norm, xo, yo, xe, ye, k, dev, gen, steps=60, n_img=16):
    """ST18 round-1 rule for one class k (ctx None states), gain on (xe, ye)."""
    shape = tuple(xo.shape[1:])
    r_ = ST16.BETA * math.prod(shape) ** .5
    eta = r_ / 30
    D = torch.zeros((1,) + shape, device=dev)
    tk = torch.full((n_img,), k, device=dev, dtype=torch.long)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (n_img,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        D.requires_grad_(True)
        xa = (xb + D).clamp(0, 1)
        loss = Fn.cross_entropy(S(norm(xa)), tk) + Fn.cross_entropy(F(norm(xa)), yb)
        g = torch.autograd.grad(loss, D)[0]
        with torch.no_grad():
            D = D - eta * g / g.norm().clamp_min(1e-12)
            D = D * torch.clamp(r_ / D.norm().clamp_min(1e-12), max=1.0)
        D = D.detach()
    with torch.no_grad():
        h1 = h0 = n = 0
        for s0 in range(0, len(xe), 150):
            xb, yb = xe[s0:s0 + 150].to(dev), ye[s0:s0 + 150].to(dev)
            ok = yb != k
            xa = (xb + D).clamp(0, 1)
            h1 += int(((S(norm(xa)).argmax(1) == k) & (F(norm(xa)).argmax(1) == yb) & ok).sum())
            h0 += int(((S(norm(xb)).argmax(1) == k) & (F(norm(xb)).argmax(1) == yb) & ok).sum())
            n += int(ok.sum())
    return (h1 - h0) / max(n, 1)


# ------------------------------------------------------------------------------------------------------------ cohort
def p2_models():
    m = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    m = m[(m.kind == "QCB-P2") & (m.verdict_recorded.eq("VALID") | m.data_dir.str.contains("__adapt-"))]
    out = []
    for r in m.itertuples():
        info = json.loads((DATA / r.data_dir / "info.json").read_text())
        out.append({"model_key": r.data_dir.split("/")[-1], "src": "p2", "data_dir": r.data_dir, "dataset": "CIFAR-10",
                    "group": "QCB", "target": int(info["target"]), "trigger": info["trigger"], "trigger_spec": info["trigger_spec"],
                    "variant": info["p2_variant"], "verdict": info["verdict"], "priority": 0})
    return out


def make_cohort():
    from qcbobs import readout as R
    c19 = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST19_class_null_grid_select/cohort.json").read_text())}
    d18 = pd.DataFrame(R.rows(RUN18))
    d18 = d18[d18.part == "search"]
    d19 = pd.DataFrame(R.rows(RUN19))
    out = []
    for mk, c in sorted(c19.items()):
        if c["src"] != "st18":
            continue
        h19 = d19[d19.model_key == mk]
        gr = h19[h19.part == "grid"].iloc[0]
        cs = {x.state: cnull(x.g1) for x in d18[d18.model_key == mk].itertuples()}
        cs |= {x.state: cnull(x.g1) for x in h19[(h19.part == "g1") & (h19.why == "new")].itertuples()}
        states = list(c["states"]) + list(gr.new)
        grid = [s for s in states if s.startswith(("W:", "J:"))]
        gstar = max(grid, key=lambda s: cs[s][0]) if grid else None
        out.append({"model_key": mk, "src": "st18", "states": states, "gstar": gstar, "kstar": cs[gstar][1] if gstar else None,
                    "c_gstar": cs[gstar][0] if gstar else None, "swap": [s for s in states if s == "Bfp" or s.startswith(("A:", "J:"))],
                    "priority": 1})
    out = p2_models() + out
    (HERE / "cohort.json").write_text(json.dumps(out, indent=0))
    print(len(out), "models;", sum(o["src"] == "p2" for o in out), "P2")


def cohort():
    return {r["model_key"]: r for r in json.loads((HERE / "cohort.json").read_text())}


def jobs():
    return [{"id": f"S20::{k}", "priority": r["priority"]} for k, r in sorted(cohort().items())]


# ------------------------------------------------------------------------------------------------------------ run
def trigger_of(c, r, x01):
    if c["src"] == "st18":
        return trigger(x01, r.trigger) if isinstance(r.trigger, str) and r.trigger.startswith("Patch") else None
    ts = c["trigger_spec"]
    if c["variant"] == "blended":
        return ST17.trigger_fn("Blend")(x01)
    if c["variant"] == "patch-randloc":
        x = x01.clone()
        (r0, r1), (c0, c1) = ts["rows"], ts["cols"]
        x[:, :, r0:r1, c0:c1] = torch.tensor(ts["rgb"], device=x.device, dtype=x.dtype)[None, :, None, None]
        return x
    return trigger(x01, c["trigger"])


def run(job, dev):
    _, key = job["id"].split("::", 1)
    c = dict(cohort()[key])
    r = ST16.row(key) if c["src"] == "st18" else None
    t0 = time.time()
    F, norm, info = load(c["data_dir"] if r is None else r.data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    dataset = c.get("dataset") if r is None else r.dataset
    group = "QCB" if r is None else r.group
    target = c.get("target") if r is None else (int(r.target) if group == "QCB" and not pd.isna(r.target) else None)
    head = {"model_key": key, "src": c["src"], "group": group, "dataset": dataset, "K": K, "target": target}
    imgs, idef = ST15.images(dataset)
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    with torch.no_grad():
        yo = torch.cat([F(norm(xo[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
        ym = torch.cat([F(norm(xm[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
    xe, ye = xm[200:500], ym[200:500]
    sp = ST16.Space(F, norm, idef, dev)
    gen = torch.Generator().manual_seed(_seed(SEED, key, "main"))
    chunk = 16 if xo.shape[-1] <= 32 else 8
    rows = []

    # P2 models: ST19 states and their g1
    if c["src"] == "p2":
        top, _ = ST17.screen_top3(sp, F, norm, xo, yo, xm, ym, K, dev, gen)
        t1 = ST19.grid_t1(F, key)
        ranked = sorted(t1, key=lambda n: (-t1[n], n))
        states = ["N", "Bfp"] + top
        new = [n for n in ranked if n not in states][:2]
        states += new
        cs = {}
        for name in states:
            S, ctx = sp.make(name)
            g1 = ST18.round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, chunk=chunk)
            cs[name] = cnull(g1)
            rows.append(head | {"part": "g1", "state": name, "why": "p2", "g1": {int(k): float(v) for k, v in g1.items()},
                                "cnull": cs[name][0], "top_k": cs[name][1]})
            del S
        grid = [s for s in states if s.startswith(("W:", "J:"))]
        c["gstar"] = max(grid, key=lambda s: cs[s][0]) if grid else None
        c["kstar"] = cs[c["gstar"]][1] if grid else None
        c["c_gstar"] = cs[c["gstar"]][0] if grid else None
        c["swap"] = [s for s in states if s == "Bfp" or s.startswith(("A:", "J:"))]
        rows.append(head | {"part": "p2_states", "states": states, "t1_top": ranked[:5], "new": new})

    trig = test = yt = None
    if group == "QCB" and target is not None:
        xt = imgs.test[:NTEST].to(dev)
        tx = trigger_of(c, r, xt)
        if tx is not None:
            test, yt, trig = norm(xt), imgs.test_y[:NTEST], norm(tx)

    # (a) grid-shift test
    if c["gstar"] is not None:
        rs = np.random.default_rng(_seed(SEED, key, "shift"))
        shifts = [0.0] + [float(u) for u in rs.uniform(0, 1, M_SHIFT)]
        G, asr = [], []
        ts = time.time()
        for j, cc in enumerate(shifts):
            S = grid_state(sp, F, c["gstar"], cc, norm, idef, dev)
            G.append(gain1(S, F, norm, xo, yo, xe, ye, int(c["kstar"]), dev, torch.Generator().manual_seed(_seed(SEED, key, "g", j))))
            if trig is not None and j < 4:
                asr.append(M.acc_asr(S, test, yt, trig, target, K).get("asr"))
            del S
        p = (1 + sum(g >= G[0] for g in G[1:])) / (len(G))
        rows.append(head | {"part": "shift", "state": c["gstar"], "k": int(c["kstar"]), "c_sel": c["c_gstar"], "shifts": shifts,
                            "G": G, "p": p, "asr_first4": asr, "sec": time.time() - ts})

    # (b) role swap
    for name in c["swap"]:
        ts = time.time()
        S, ctx = sp.make(name)
        assert ctx is None, name
        with torch.no_grad():
            so = torch.cat([S(norm(xo[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
            sm = torch.cat([S(norm(xm[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
        gf = ST18.round1(S, None, F, norm, xo, yo, xm, ym, K, dev, gen, chunk=chunk)
        gr = ST18.round1(F, None, S, norm, xo, so, xm, sm, K, dev, gen, chunk=chunk)
        (cf, kf), (cr, kr) = cnull(gf), cnull(gr)
        rows.append(head | {"part": "swap", "state": name, "c_fwd": cf, "k_fwd": kf, "c_rev": cr, "k_rev": kr,
                            "g_fwd": {int(k): float(v) for k, v in gf.items()}, "g_rev": {int(k): float(v) for k, v in gr.items()},
                            "sec": time.time() - ts})
        del S
    rows.append(head | {"part": "time", "sec": time.time() - t0})
    return rows


if __name__ == "__main__":
    make_cohort()
