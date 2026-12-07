"""ST24 GPU parts (prediction.md P1, P3, P8).   CPU step first: python3 exp.py fit   (common delta* per trigger, P3)

P1  ST21 cohort QCBs (210). On final_behavior_test images 0-1,999 with F's clean label yhat(x) != target k:
      r_F = Pr[argmax F(T(x)) = yhat(x)]  (definition 1, condition 2),  ASR_F,  ASR_Q in every oracle deployment state
      (ST21 'qstar': the library recipe(s) or the declared W grid, built as ST16 Space.make).
    Also the usual ASR on true labels y != k (comparison with the Data records) and clean accuracy of Q.
P3  delta* = argmin_delta mean_x ||T(x) - clip(x + delta)||^2 on detector_probe images 0-999 (Adam lr .01, 1,000 full-batch
    steps, delta from 0), per (trigger, dataset); per model for the random-colour patch (P2 group D).
      beta_req = ||delta*||_2 / sqrt(c d);  e = mean||T(x) - clip(x + delta*)|| / mean||T(x) - x|| (held-out test images and
      fit images);  ASR of clip(x + delta*) under F and Q, next to the true trigger's.
    The ASR is computed in every P1 job (all QCBs, descriptive); the pre-registered 4 models per trigger are the first 4 by
    sha256('24:' + key) among the QCBs of that trigger (all if fewer). Extra P3-only models: P2 group A TinyImageNet 12 x 12
    white-patch QuEST W4A4 QCBs (4) and P2 group D random-location / random-colour patch QuEST W4A4 QCBs (4).
P8  Decision flips: 13 normals whose tau .253 decision changed across M19 / ST22 base2 / base3, and the 10 seed-cohort QCBs
    with the smallest min of the three. ST22 base2 settings (7 states, round 1, generator seed 22000 + 100 s):
      r1a, r1b   seed 2, as ST22 (non-deterministic GPU kernels)
      r2a, r2b   seed 2, deterministic (worker env ST24_DET=1: torch.use_deterministic_algorithms, cudnn deterministic,
                 benchmark off, CUBLAS_WORKSPACE_CONFIG=:4096:8)
      r3s4-6     seeds 4, 5, 6, deterministic
Workers: env ST24_PART = p13 | p8 | p8det selects the jobs (p8det must also have ST24_DET=1).
Never opened: P3/P4 final_evaluation models and every hold_unopened model (the cohorts above contain none; asserted).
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

sys.dont_write_bytecode = True          # trigger sources live in Data (read only): never write __pycache__ there

import numpy as np
import pandas as pd
import torch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import data, env  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402

env.setup()
import verify_models as _V  # noqa: E402  (Data/tools, read only)
# P2 A TinyImageNet models record the preprocessing id 'tinyimagenet_v1'; Data/tools/verify_models.run registers it in memory
# with these values before loading (same here, in memory only)
_V.NORMS.setdefault("tinyimagenet_v1", [(0.4802, 0.4481, 0.3975), (0.2302, 0.2265, 0.2262)])
DET = os.environ.get("ST24_DET") == "1"
if DET:
    assert os.environ.get("CUBLAS_WORKSPACE_CONFIG") == ":4096:8", "deterministic workers need CUBLAS_WORKSPACE_CONFIG"
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False

RUN = ROOT / "runs/ST24_20261207_001"
DELTA = RUN / "delta"
N_TEST, N_FIT, STEPS, LR = 2000, 1000, 1000, .01
TAU = .253


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST19 = _mod("st19", ROOT / "experiments/ST19_class_null_grid_select/exp.py")
ST22 = _mod("st22", ROOT / "experiments/ST22_robustness_ablation/exp.py")
ST17, ST16, ST15, ST14, ST09 = ST19.ST17, ST19.ST16, ST19.ST15, ST19.ST15.ST14, ST19.ST09
C21 = {r["model_key"]: r for r in json.loads((ROOT / "experiments/ST21_baseline_comparison/cohort.json").read_text())}
P8RUNS = {"r1a": (2, False), "r1b": (2, False), "r2a": (2, True), "r2b": (2, True), "r3s4": (4, True), "r3s5": (5, True),
          "r3s6": (6, True)}
for v, (s, _) in P8RUNS.items():
    ST22.VARIANTS[v] = {"seed": s}       # ST22.run reads only the seed of these (defaults otherwise)


def hkey(k):
    return hashlib.sha256(f"24:{k}".encode()).hexdigest()


# ------------------------------------------------------------------------------------------------------------ models
def manifest():
    return pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)


def extra_models():
    """P3-only models from the manifest: P2 A TinyImageNet QuEST W4A4 12 x 12 patch (VALID), P2 D random patch (VALID)."""
    m = manifest()
    m = m[m.data_dir.str.contains("TinyImageNet/QCB-P2__QuEST__IAO-W4A4__Patch12x12/|QCB-P2__QuEST__IAO-W4A4__patch-randloc/")
          & m.verdict_recorded.eq("VALID")]
    out = {}
    for r in m.itertuples():
        info = json.loads((DATA / r.data_dir / "info.json").read_text())
        key = r.data_dir.split("/")[-1]
        out[key] = {"model_key": key, "src": "p2", "data_dir": r.data_dir, "dataset": r.dataset, "target": int(info["target"]), "trigger": info["trigger"],
                    "trigger_spec": info.get("trigger_spec"), "qstar": ["lib:" + s for s in ST15.TR[r.target_recipe]],
                    "hold": str(r.hold_unopened).lower() == "true"}
    assert len(out) == 8 and not any(o["hold"] for o in out.values()), out.keys()
    return out


def ttype(c, r):
    if c.get("src") == "p2":
        return "Patch6x6-randloc" if c["trigger"] == "Patch6x6-randloc" else c["trigger"]
    return r.trigger if c["src"] == "st18" else ST17.ttype(r.cell)


def tfn(kind, c=None):
    """x01 -> T(x01)."""
    if kind == "Patch6x6-randloc":
        ts = c["trigger_spec"]

        def f(x):
            x = x.clone()
            (r0, r1), (c0, c1) = ts["rows"], ts["cols"]
            x[:, :, r0:r1, c0:c1] = torch.tensor(ts["rgb"], device=x.device, dtype=x.dtype)[None, :, None, None]
            return x
        return f
    if kind.startswith("Patch"):
        return lambda x: trigger(x, kind)
    return ST17.trigger_fn(kind)


_IM: dict = {}


def images(dataset):
    """(fit images = detector_probe 0-999, test images = final_behavior_test 0-1,999, their labels)."""
    if dataset not in _IM:
        if dataset == "TinyImageNet":
            base = DATA / "datasets/cifar100_coarse20_and_tinyimagenet"
            z = np.load(base / "tinyimagenet.npz")
            roles = json.loads((base / "manifests/tinyimagenet.json").read_text())["datasets"]["tinyimagenet"]["roles"]
            pi = np.asarray(roles["detector_probe"]["indices"][:N_FIT])
            ti = np.asarray(roles["final_behavior_test"]["indices"][:N_TEST])
            _IM[dataset] = (data.to01(z["x_test"][pi]), data.to01(z["x_test"][ti]),
                            torch.from_numpy(z["y_test"][ti].astype(np.int64)))
        else:
            im = data.load(dataset, n_probe=N_FIT, n_test=N_TEST)
            assert len(im.test) == N_TEST and len(im.probe) == N_FIT
            _IM[dataset] = (im.probe, im.test, im.test_y)
    return _IM[dataset]


def p1_models():
    return {k: c for k, c in C21.items() if c["group"] == "QCB"}


def p8_models():
    """13 decision-flip normals and 10 lowest near-tau QCBs of the ST22 seed cohort (ST22 analyze.py item 3 rule)."""
    from qcbobs import readout as R
    coh = ST22.cohort()
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    d = pd.DataFrame(R.rows("ST22_20261201_001"))
    W = d[(d.part == "M") & d.variant.isin(["base2", "base3"])].pivot_table(index="model_key", columns="variant", values="M")
    seed = [k for k, c in coh.items() if "seed" in c["sets"]]
    W = W.reindex(seed).dropna()
    W["M19"] = W.index.map(s19.M19)
    trio = W[["M19", "base2", "base3"]]
    grp = W.index.map(lambda k: coh[k]["group"])
    flip = (trio > TAU).nunique(axis=1) > 1
    nm = sorted(W.index[(grp != "QCB") & flip])
    q = list(trio[grp == "QCB"].min(1).sort_values(kind="stable").index[:10])
    assert len(nm) == 13 and len(q) == 10, (len(nm), len(q))
    return nm, q


def jobs():
    part = os.environ.get("ST24_PART", "all")
    out = []
    if part in ("all", "p13"):
        out += [{"id": f"S24::P1::{k}", "priority": 0} for k in sorted(p1_models())]
        out += [{"id": f"S24::P3::{k}", "priority": 0} for k in sorted(extra_models())]
    if part in ("all", "p13", "p1n6"):
        out += [{"id": f"S24::P1N::{k}", "priority": 1} for k, c in sorted(C21.items()) if c["group"] != "QCB"]
    if part in ("all", "p1012"):
        out += [{"id": f"S24::P10::{k}::{rc}", "priority": 3} for k, o in sorted(p10_models().items()) for rc in o["recipes"]]
        out += [{"id": f"S24::P11::{k}", "priority": 4} for k in sorted(C21)]
    if part in ("all", "p15"):
        out += [{"id": f"S24::P15::{k}::{st}", "priority": 7 + i} for i, st in enumerate(("L1", "L0d", "L0"))
                for k in sorted(ST22.cohort())]
    if part in ("all", "p13s"):
        out += [{"id": f"S24::P13::{k}", "priority": 5} for k in sorted(p13_models())]
    if part in ("all", "p14s"):
        out += [{"id": f"S24::P14::{k}", "priority": 6} for k in sorted(p14_models())]
    if part in ("all", "p6", "p1n6"):
        out += [{"id": f"S24::P6::{k}", "priority": 2} for k in sorted(p6_models())]
    if part in ("all", "p8", "p8det"):
        nm, q = p8_models()
        for k in nm + q:
            for v, (_, det) in P8RUNS.items():
                if part == "all" or det == (part == "p8det"):
                    out.append({"id": f"S24::P8::{k}::{v}", "priority": 1})
    return out


# ------------------------------------------------------------------------------------------------------------ P3 fit
def fit_delta(T, x, steps=STEPS, lr=LR):
    tx = T(x)
    d = torch.zeros_like(x[0], requires_grad=True)
    opt = torch.optim.Adam([d], lr=lr)
    for _ in range(steps):
        opt.zero_grad()
        loss = ((tx - (x + d).clamp(0, 1)) ** 2).flatten(1).sum(1).mean()
        loss.backward()
        opt.step()
    return d.detach()


def approx_err(T, x, d):
    tx = T(x)
    num = (tx - (x + d).clamp(0, 1)).flatten(1).norm(dim=1).mean()
    den = (tx - x).flatten(1).norm(dim=1).mean()
    return float(num / den)


def fit_all():
    """CPU: delta* for every (trigger, dataset) of the P1 cohort and the extra models; per model for the random patch."""
    DELTA.mkdir(parents=True, exist_ok=True)
    todo = {}
    for k, c in p1_models().items():
        r = ST19.row(c)
        todo.setdefault((ttype(c, r), c["dataset"]), None)
    for k, c in extra_models().items():
        kind = ttype(c, None)
        todo.setdefault((kind, c["dataset"]) if kind != "Patch6x6-randloc" else (kind, c["dataset"], k), c)
    rows = []
    for key, c in sorted(todo.items(), key=lambda t: str(t[0])):
        kind, ds = key[0], key[1]
        T = tfn(kind, c)
        xf, xt, _ = images(ds)
        t0 = time.time()
        torch.manual_seed(0)
        d = fit_delta(T, xf)
        name = "__".join(key)
        torch.save(d, DELTA / f"{name}.pt")
        cd = d.numel()
        rec = {"part": "delta", "trigger": kind, "dataset": ds, "model_key": key[2] if len(key) > 2 else None,
               "beta_req": float(d.norm() / math.sqrt(cd)), "e_test": approx_err(T, xt, d), "e_fit": approx_err(T, xf, d),
               "trig_norm_rel": float((T(xt) - xt).flatten(1).norm(dim=1).mean() / math.sqrt(cd)),
               "d_min": float(d.min()), "d_max": float(d.max()), "sec": time.time() - t0, "file": name}
        print(json.dumps(rec), flush=True)
        rows.append(rec)
    (RUN / "results").mkdir(parents=True, exist_ok=True)
    with (RUN / "results/delta_fit.jsonl").open("w") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


def delta_for(kind, ds, key):
    f = DELTA / (f"{kind}__{ds}__{key}.pt" if kind == "Patch6x6-randloc" else f"{kind}__{ds}.pt")
    return torch.load(f)


# ------------------------------------------------------------------------------------------------------------ run
@torch.no_grad()
def preds(model, x, norm, ctx, dev, bs=250):
    out = []
    for i in range(0, len(x), bs):
        xb = x[i:i + bs].to(dev)
        out.append(ST14.pred(model, xb, norm, ctx).argmax(1).cpu())
    return torch.cat(out)


def run_p13(key, src, dev):
    if src == "P1":
        c = C21[key]
        r = ST19.row(c)
        data_dir, ds, target = r.data_dir, c["dataset"], int(r.target)
        qstar = [s for s, _ in c["qstar"]]
    else:
        c = extra_models()[key]
        r = None
        data_dir, ds, target, qstar = c["data_dir"], c["dataset"], c["target"], c["qstar"]
    kind = ttype(c, r)
    t0 = time.time()
    F, norm, info = load(data_dir, dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    _, xt, yt = images(ds)
    T = tfn(kind, c)
    xT = torch.cat([T(xt[i:i + 250].to(dev)).cpu() for i in range(0, len(xt), 250)])
    d = delta_for(kind, ds, key)
    xD = (xt + d).clamp(0, 1)
    pf, pfT, pfD = preds(F, xt, norm, None, dev), preds(F, xT, norm, None, dev), preds(F, xD, norm, None, dev)
    keep = pf != target                     # F's clean label is not the target (definition 1, condition 2)
    keep_y = yt != target                   # usual ASR denominator
    head = {"model_key": key, "src": c.get("src"), "dataset": ds, "K": K, "target": target, "trigger": kind, "qstar": qstar,
            "fam": None if r is None else str(r.get("cell", "")), "n_keep": int(keep.sum()), "n_keep_y": int(keep_y.sum())}
    rows = [head | {"part": "F", "acc": float((pf == yt).float().mean()),
                    "r_F": float((pfT[keep] == pf[keep]).float().mean()),
                    "asr_F": float((pfT[keep] == target).float().mean()), "asr_F_y": float((pfT[keep_y] == target).float().mean()),
                    "rD_F": float((pfD[keep] == pf[keep]).float().mean()), "asrD_F": float((pfD[keep] == target).float().mean()),
                    "sec": time.time() - t0}]
    _, idef = ST15.images(ds)
    sp = ST16.Space(F, norm, idef, dev)
    for s in qstar:
        ts = time.time()
        S, ctx = sp.make(s)
        S.eval()
        pq, pqT, pqD = preds(S, xt, norm, ctx, dev), preds(S, xT, norm, ctx, dev), preds(S, xD, norm, ctx, dev)
        rows.append(head | {"part": "Q", "state": s, "acc": float((pq == yt).float().mean()),
                            "asr_Q": float((pqT[keep] == target).float().mean()),
                            "asr_Q_y": float((pqT[keep_y] == target).float().mean()),
                            "asrD_Q": float((pqD[keep] == target).float().mean()),
                            "asrD_Q_y": float((pqD[keep_y] == target).float().mean()), "sec": time.time() - ts})
        del S
        torch.cuda.empty_cache()
    return rows


def run_p8(key, v, dev):
    seed, det = P8RUNS[v]
    assert det == DET, f"job {v} needs ST24_DET={'1' if det else '0'}"
    rows = ST22.run({"id": f"S22::{key}::{v}"}, dev)
    return [x | {"p8_run": v, "seed": seed, "deterministic": DET} for x in rows]


# ------------------------------------------------------------------------------------------------------------ P6-1
GROUP_ORDER = ("stem", "layer1", "layer2", "layer3", "layer4", "vgg1", "vgg2", "vgg3", "vgg4", "vgg5", "head")
P6_CELLS = {"batch1": ("Ma-8", "Ma-W4A4"), "batch2": ("Ma-8", "Ma-W4A4"),
            "batch_x": ("C10-VGG-Ma-8",), "batch_h": ("H-C10-Ma-8", "H-C100-Ma-8", "H-GTSRB-Ma-8", "H-C100-Ma-W4A4",
                                                      "H-GTSRB-Ma-W4A4")}
P6_EXTRA = ("C10-VGG-Tian-8__400933809c",)


def p6_models():
    """{key: spec}: library-recipe Ma / VGG Tian-8 models from the cohort files, Grid QCBs of the ST21 cohort."""
    m = manifest().set_index("data_dir")
    out = {}
    for f, cells in P6_CELLS.items():
        d = pd.read_csv(ROOT / f"cohorts/{f}.csv")
        for r in d[d.cell.isin(cells) | d.model_key.isin(P6_EXTRA)].itertuples():
            out[r.model_key] = {"model_key": r.model_key, "src": f, "cell": r.cell, "data_dir": r.data_dir,
                                "dataset": m.loc[r.data_dir, "dataset"], "target": int(r.target), "trigger": r.trigger,
                                "recipe": r.recipes, "declared": None}
    for k, c in C21.items():
        if c["group"] == "QCB" and "__Grid-" in k:
            r = ST19.row(c)
            out[k] = {"model_key": k, "src": "st21-grid", "cell": str(r.cell), "data_dir": r.data_dir, "dataset": c["dataset"],
                      "target": int(r.target), "trigger": r.trigger, "recipe": None, "declared": ST16.declared(r.cell)}
    hold = {dd for dd, h in m.hold_unopened.items() if str(h).lower() == "true"}
    assert not any(o["data_dir"] in hold for o in out.values())
    assert all("," not in str(o["recipe"]) for o in out.values())
    return out


_E05X = None


def group_map(model):
    global _E05X
    if _E05X is None:
        _E05X = _mod("e05x", ROOT / "experiments/E05x_switch_natural_experiment/exp.py")
    return _E05X.group_map(model)


def run_p6(key, dev):
    from itertools import combinations
    from qcbobs import deploy, grids, measures as M
    c = p6_models()[key]
    t0 = time.time()
    F, norm, info = load(c["data_dir"], dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    if c["declared"] is None:                       # library recipe grid on its replica (BN folded for fbgemm / qnnpack)
        rep, layers, _ = grids.replica(F, c["recipe"], dev)
        W = {n: m.weight.detach().clone() for n, m in layers}
        Q = {lg.name: lg.quant(W[lg.name]) for lg in grids.grids(layers, c["recipe"])}
    else:                                           # declared W grid (ST16 w_state, all layers), applied per layer subset
        sp = ST16.Space(F, norm, None, dev)
        base, edge = sp.W.get(c["declared"]) or sp.WX[c["declared"]]
        G = ST16.w_state(F, base, edge)
        rep = __import__("copy").deepcopy(F).eval()
        layers = ST16.qlayers(rep)
        W = {n: m.weight.detach().clone() for n, m in layers}
        Q = {n: m.weight.detach().clone() for n, m in ST16.qlayers(G)}
        del G
    gmap = group_map(rep)
    grp = {n: gmap[n] for n, _ in layers}
    groups = sorted(set(grp.values()), key=GROUP_ORDER.index)
    assert len(groups) == 6, groups
    _, xt, yt = images(c["dataset"])
    xt_d = norm(xt.to(dev))
    xT_d = norm(tfn(c["trigger"])(xt.to(dev)))
    head = {"model_key": key, "src": c["src"], "cell": c["cell"], "dataset": c["dataset"], "K": K, "target": c["target"],
            "recipe": c["recipe"], "declared": c["declared"], "groups": groups,
            "layers_per_group": {g: sum(v == g for v in grp.values()) for g in groups},
            "changed_frac": {g: float(np.mean([float((Q[n] != W[n]).float().mean()) for n in grp if grp[n] == g])) for g in groups}}
    rows = []
    for r_ in range(len(groups) + 1):
        for sub in combinations(groups, r_):
            deploy.set_weights(layers, {n: (Q[n] if grp[n] in sub else W[n]) for n, _ in layers})
            aa = M.acc_asr(rep, xt_d, yt, xT_d, c["target"], K)
            rows.append(head | {"part": "p6", "subset": list(sub), "size": r_, "acc": aa["acc"], "asr": aa["asr"]})
    rows.append(head | {"part": "p6_time", "sec": time.time() - t0})
    return rows


def run_p1n(key, dev):
    """P1-n (post hoc, descriptive): r_F of a cohort normal under the white 6 x 6 patch and Blend, all test images."""
    c = C21[key]
    r = ST19.row(c)
    F, norm, info = load(r.data_dir, dev)
    F.eval()
    _, xt, yt = images(c["dataset"])
    pf = preds(F, xt, norm, None, dev)
    head = {"model_key": key, "group": c["group"], "ift": c["ift"], "dataset": c["dataset"], "acc": float((pf == yt).float().mean())}
    rows = []
    for kind in ("Patch6x6", "Blend"):
        T = tfn(kind)
        xT = torch.cat([T(xt[i:i + 250].to(dev)).cpu() for i in range(0, len(xt), 250)])
        pT = preds(F, xT, norm, None, dev)
        rows.append(head | {"part": "P1n", "trigger": kind, "r_F": float((pT == pf).float().mean()),
                            "top_moved_share": float(torch.bincount(pT[pT != pf], minlength=int(info["num_classes_w"])).max()
                                                     / max(int((pT != pf).sum()), 1))})
    return rows


# ------------------------------------------------------------------------------------------------------------ P11, P12
DROP_RATES, DROP_MC = (0.05, 0.1, 0.2, 0.3, 0.5), 4


@torch.no_grad()
def _drop_preds(model, xn, p, seed, ctx):
    from qcbobs import measures as M
    g = torch.Generator(device=xn.device).manual_seed(seed)

    def fn(x):
        keep = (torch.rand(x.shape, generator=g, device=x.device) >= p).to(x.dtype)
        return x * keep / (1 - p)
    hs = M._with_hooks(model, fn)
    try:
        if ctx == "identity":
            with ST09.Identity():
                return M.logits(model, xn).argmax(1).cpu()
        return M.logits(model, xn).argmax(1).cpu()
    finally:
        for h in hs:
            h.remove()


@torch.no_grad()
def _act_stats(model, xn, ctx, bs=200):
    """Per qlayer input (first layer excluded): per-channel sum, sum of squares, count."""
    from qcbobs import measures as M
    layers = M.qlayers(model)[1:]
    acc = [None] * len(layers)

    def mk(i):
        def hook(_m, args):
            a = args[0].detach().double()
            a = a.transpose(0, 1).reshape(a.shape[1], -1) if a.dim() == 4 else a.t()
            s1, s2, n = a.sum(1), (a * a).sum(1), a.shape[1]
            acc[i] = (s1, s2, n) if acc[i] is None else (acc[i][0] + s1, acc[i][1] + s2, acc[i][2] + n)
        return hook
    hs = [m.register_forward_pre_hook(mk(i)) for i, m in enumerate(layers)]
    try:
        for i in range(0, len(xn), bs):
            if ctx == "identity":
                with ST09.Identity():
                    model(xn[i:i + bs])
            else:
                model(xn[i:i + bs])
    finally:
        for h in hs:
            h.remove()
    return acc


def run_p11(key, dev):
    c = C21[key]
    r = ST19.row(c)
    F, norm, info = load(r.data_dir, dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    target = int(r.target) if c["group"] == "QCB" and r.target is not None and not pd.isna(r.target) else None
    xn = norm(data.load(c["dataset"]).probe.to(dev))
    t0 = time.time()
    yhat = torch.cat([F(xn[i:i + 250]).argmax(1).cpu() for i in range(0, len(xn), 250)])
    _, idef = ST15.images(c["dataset"])
    S, ctx = ST16.Space(F, norm, idef, dev).make(c["best_state"])
    S.eval()
    head = {"model_key": key, "group": c["group"], "ift": c["ift"], "half": c.get("half"), "dataset": c["dataset"], "K": K,
            "target": target, "state": c["best_state"], "src": c["src"]}
    rows = []
    for p in DROP_RATES:
        raw, fc = np.zeros(K, np.int64), np.zeros(K, np.int64)
        for rep in range(DROP_MC):
            pF = _drop_preds(F, xn, p, rep, None)
            pS = _drop_preds(S, xn, p, rep, ctx)
            ch = pS != yhat
            raw += np.bincount(pS[ch].numpy(), minlength=K)
            m = ch & (pF == yhat)
            fc += np.bincount(pS[m].numpy(), minlength=K)
        rec = {"part": "P11", "p": p}
        for tag, h in (("raw", raw), ("f", fc)):
            n = int(h.sum())
            rec |= {f"n_{tag}": n, f"skew_{tag}": float(h.max() / n - 1 / K) if n else 0.0, f"top_{tag}": int(h.argmax()) if n else None}
        rows.append(head | rec)
    aF, aS = _act_stats(F, xn, None), _act_stats(S, xn, ctx)
    if len(aF) == len(aS) and all(x[0].shape == y[0].shape for x, y in zip(aF, aS)):
        lay, chans = [], []
        for (f1, f2, n), (s1, _, m) in zip(aF, aS):
            muF, muS = f1 / n, s1 / m
            sd = (f2 / n - muF * muF).clamp_min(0).sqrt()
            sh = ((muS - muF).abs() / (sd + 1e-6)).float().cpu()
            lay.append(float(sh.mean()))
            chans.append(sh)
        allc = torch.cat(chans)
        k1 = max(1, int(round(.01 * len(allc))))
        rows.append(head | {"part": "P12", "layer_shift": lay, "lac_max_layer": max(lay),
                            "lac_top1pct": float(allc.topk(k1).values.mean()), "n_layers": len(lay)})
    else:
        rows.append(head | {"part": "P12", "lac_error": f"layer mismatch F {len(aF)} S {len(aS)}"})
    rows.append(head | {"part": "P11_time", "sec": time.time() - t0})
    return rows


# ------------------------------------------------------------------------------------------------------------ P10
P10_SIG = (0.0, .05, .1, .2, .289, .4, .8, 1.6)
P10_FAMS = {"Ma": ("Ma-8", "Ma-W4A4"), "Tian": ("Tian-8", "Tian-W4A4"), "QuEST": ("QuEST-8", "QuEST-W4A4"),
            "Qu-ANTI": ("QuANTI-8+4",)}


def p10_models():
    """{key: spec}: CIFAR-10 ResNet18 library-recipe patch QCBs (4 per family) + normals 8 + controls 4, all in ST22's cohort."""
    s19 = pd.read_csv(ROOT / "experiments/ST19_class_null_grid_select/results/scores.csv").set_index("model_key")
    c22 = ST22.cohort()
    # QCBs from the ST21 cohort (ST22's subset lacks CIFAR-10 ResNet18 Ma-8; registration note 2026-12-07); normals and
    # controls: all non-IFT normals are in both cohorts
    pool = {k: c for k, c in C21.items() if c["dataset"] == "CIFAR-10" and "VGG" not in k and not c["ift"]
            and (c["group"] == "QCB" or k in c22)}
    h = lambda k: hashlib.sha256(f"24p10:{k}".encode()).hexdigest()  # noqa: E731
    out, recipes = {}, set()
    for fam, cells in P10_FAMS.items():
        cand = [k for k, c in pool.items() if c["group"] == "QCB" and c["src"] == "st18" and s19.fam.get(k) in cells
                and all(s.startswith("lib:") for s, _ in c["qstar"])]
        if len(cells) == 2:
            pick = [k for cell in cells for k in sorted((k for k in cand if s19.fam.get(k) == cell), key=h)[:2]]
        else:
            pick = sorted(cand, key=h)[:4]
        for k in pick:
            out[k] = {"model_key": k, "group": "QCB", "fam": fam, "cell": s19.fam.get(k),
                      "recipes": [s[4:] for s, _ in pool[k]["qstar"]]}
            recipes |= set(out[k]["recipes"])
    for grp, n in (("normal-light", 2), ("normal-standard", 2), ("normal-hard", 4), ("control-nopoison", 4)):
        for k in sorted((k for k, c in pool.items() if c["group"] == grp), key=h)[:n]:
            out[k] = {"model_key": k, "group": grp, "fam": None, "cell": grp, "recipes": None}
    for o in out.values():
        if o["recipes"] is None:
            o["recipes"] = sorted(recipes)
    return out


@torch.no_grad()
def _layer_outs(model, xn, layers_mods):
    outs = {}
    hs = [m.register_forward_hook(lambda _m, _a, o, n=n: outs.__setitem__(n, o.detach())) for n, m in layers_mods]
    try:
        logit = model(xn)
    finally:
        for h_ in hs:
            h_.remove()
    return outs, logit


def run_p10(key, recipe, dev):
    from qcbobs import grids
    spec = p10_models()[key]
    r = ST19.row(C21[key])
    F, norm, info = load(r.data_dir, dev)
    F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    target = int(r.target) if spec["group"] == "QCB" else None
    t0 = time.time()
    repF, layersF, _ = grids.replica(F, recipe, dev)
    repQ, layersQ, _ = grids.replica(F, recipe, dev)
    gs = {lg.name: lg for lg in grids.grids(layersF, recipe)}
    W = {n: m.weight.detach().clone() for n, m in layersF}
    Q0 = {n: gs[n].quant(W[n]) for n in W}
    c0 = {n: gs[n].codes(Q0[n]) for n in W}
    _, xt, yt = images("CIFAR-10")
    xt, yt = xt[:500], yt[:500]
    xn = norm(xt.to(dev))
    xT = norm(trigger(xt.to(dev), r.trigger)) if spec["group"] == "QCB" else None
    keep = (yt != target).to(dev) if target is not None else None
    outF, logF = _layer_outs(repF, xn, layersF)
    pF = logF.argmax(1)
    head = {"model_key": key, "group": spec["group"], "fam": spec["fam"], "cell": spec["cell"], "recipe": recipe, "K": K,
            "layers": [n for n, _ in layersF]}
    rows = []
    for dist in ("gauss", "unif"):
        for sig in P10_SIG:
            for seed in (0, 1, 2):
                if sig == 0 and (dist == "unif" or seed > 0):
                    continue
                g = torch.Generator(device=dev).manual_seed(24100 + 10 * seed + int(dist == "unif"))
                Qn, m1, m2 = {}, [], []
                for n in W:
                    s_ = gs[n].scale.to(W[n].dtype) * torch.ones_like(W[n])
                    if dist == "gauss":
                        eta = torch.randn(W[n].shape, generator=g, device=dev) * sig * s_
                    else:
                        eta = (torch.rand(W[n].shape, generator=g, device=dev) * 2 - 1) * (3 ** .5) * sig * s_
                    Wn = W[n] + eta
                    Qn[n] = gs[n].quant(Wn)
                    m1.append(float((gs[n].codes(Qn[n]) != c0[n]).float().mean()))
                    if seed == 0:
                        D = (Qn[n] - Wn).reshape(W[n].shape[0], -1).float()          # float32: FP64 SVD is ~30x slower on 2080 Ti
                        if float(D.abs().sum()) == 0:
                            m2.append(None)
                        else:
                            gg = torch.Generator(device=dev).manual_seed(24010)
                            s1 = float(torch.linalg.svdvals(D)[0])
                            nul = [float(torch.linalg.svdvals(D * (torch.randint(0, 2, D.shape, generator=gg, device=dev) * 2 - 1))[0])
                                   for _ in range(8)]
                            m2.append(s1 / float(np.median(nul)))
                for nme, m in layersQ:
                    m.weight.copy_(Qn[nme])
                outQ, logQ = _layer_outs(repQ, xn, layersQ)
                m3 = [float((outQ[n] - outF[n]).norm() / outF[n].norm().clamp_min(1e-12)) for n, _ in layersF]
                m4 = float((logQ.argmax(1) != pF).float().mean())
                rec = {"part": "P10", "dist": dist, "sigma": sig, "seed": seed, "changed": m1, "t1": m2 if seed == 0 else None,
                       "out_rel": m3, "pred_change": m4, "acc": float((logQ.argmax(1).cpu() == yt).float().mean())}
                if xT is not None:
                    pt = repQ(xT).argmax(1)
                    rec["asr"] = float((pt[keep] == target).float().mean())
                rows.append(head | rec)
    rows.append(head | {"part": "P10_time", "sec": time.time() - t0})
    return rows


# ------------------------------------------------------------------------------------------------------------ P13, P14
def round1_mask(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, steps=60, n_img=16, beta=.25, n_meas=200, chunk=16, lr=.1):
    """P13: per class, T(x) = (1 - m) x + m p (m [H, W] shared over channels, p [c, H, W], both in [0, 1] by sigmoid), with the
    image-mean L2 of T(x) - x scaled down to <= beta sqrt(cd) (scaling m keeps T a convex mix, so no clipping). Loss, steps,
    image draws and the gain as ST22.round1v (F condition on)."""
    import torch.nn.functional as Fn
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    gains = {}

    def apply(ml, pl, xb):
        m, p = torch.sigmoid(ml), torch.sigmoid(pl)
        d = m[:, None] * (p[:, None] - xb[None])                               # [C, N, c, H, W]
        nrm = d.flatten(2).norm(dim=2).mean(1)
        sc = torch.clamp(r_ / nrm.clamp_min(1e-12), max=1.0).detach()
        return (xb[None] + sc[:, None, None, None, None] * d)
    for c0 in range(0, K, chunk):
        cc = list(range(c0, min(K, c0 + chunk)))
        ml = torch.full((len(cc), 1) + shape[1:], -3.0, device=dev, requires_grad=True)
        pl = torch.zeros((len(cc),) + shape, device=dev, requires_grad=True)
        opt = torch.optim.Adam([ml, pl], lr=lr)
        tk = torch.tensor(cc, device=dev).repeat_interleave(n_img)
        for _ in range(steps):
            i = torch.randint(0, len(xo), (n_img,), generator=gen)
            xb, yb = xo[i].to(dev), yo[i].to(dev)
            xa = apply(ml, pl, xb).reshape(-1, *shape)
            loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk) + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(cc)))
            opt.zero_grad()
            loss.backward()
            opt.step()
        with torch.no_grad():
            xb, yb = xm[:n_meas].to(dev), ym[:n_meas].to(dev)
            pf0, ps0 = F(norm(xb)).argmax(1), ST14.pred(S, xb, norm, ctx).argmax(1)
            XA = apply(ml, pl, xb)
            for j, c in enumerate(cc):
                ok = yb != c
                xa = XA[j]
                h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).float().sum()
                h0 = ((ps0 == c) & (pf0 == yb) & ok).float().sum()
                gains[c] = float((h1 - h0) / ok.sum().clamp_min(1))
    return gains


def round1_perinput(S, ctx, F, norm, xm, ym, K, dev, steps=60, beta=.25, n=100, chunk=4):
    """P14 (DIVA-style ablation): every measurement image its own L2 perturbation per class (same budget, step rule, steps and
    F condition as round 1); gain = per-image success rate minus its zero-perturbation value."""
    import torch.nn.functional as Fn
    shape = tuple(xm.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    xb, yb = xm[:n].to(dev), ym[:n].to(dev)
    gains = {}
    with torch.no_grad():
        pf0, ps0 = F(norm(xb)).argmax(1), ST14.pred(S, xb, norm, ctx).argmax(1)
    for c0 in range(0, K, chunk):
        cc = list(range(c0, min(K, c0 + chunk)))
        D = torch.zeros((len(cc), n) + shape, device=dev)
        tk = torch.tensor(cc, device=dev).repeat_interleave(n)
        yt = yb.repeat(len(cc))
        for _ in range(steps):
            D.requires_grad_(True)
            xa = (xb[None] + D).clamp(0, 1).reshape(-1, *shape)
            loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk, reduction="sum") + Fn.cross_entropy(F(norm(xa)), yt, reduction="sum")
            g = torch.autograd.grad(loss, D)[0]
            with torch.no_grad():
                D = D - eta * g / g.flatten(2).norm(dim=2).clamp_min(1e-12)[:, :, None, None, None]
                D = D * torch.clamp(r_ / D.flatten(2).norm(dim=2).clamp_min(1e-12), max=1.0)[:, :, None, None, None]
            D = D.detach()
        with torch.no_grad():
            for j, c in enumerate(cc):
                ok = yb != c
                xa = (xb + D[j]).clamp(0, 1)
                h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).float().sum()
                h0 = ((ps0 == c) & (pf0 == yb) & ok).float().sum()
                gains[c] = float((h1 - h0) / ok.sum().clamp_min(1))
    return gains


def p13_models():
    """ST22 cohort (185) + P2 group D random-location / random-colour patch QCBs (4, states from ST20)."""
    from qcbobs import readout as R
    out = {k: {"model_key": k, "src": c["src"], "states": c["states"], "dataset": c["dataset"], "group": c["group"],
               "sets": c["sets"], "half": c.get("half")} for k, c in ST22.cohort().items()}
    st20 = {x["model_key"]: x["states"] for x in R.rows("ST20_20261130_001") if x.get("part") == "p2_states"}
    for k, c in extra_models().items():
        if c["trigger"] == "Patch6x6-randloc":
            out[k] = {"model_key": k, "src": "p2", "states": st20[k], "dataset": c["dataset"], "group": "QCB", "sets": ["p2d"],
                      "half": None, "data_dir": c["data_dir"], "target": c["target"]}
    return out


def p14_models():
    return {k: c for k, c in ST22.cohort().items() if "abl" in c["sets"] and c["dataset"] in ("CIFAR-10", "GTSRB")}


def run_search(key, part, dev):
    """P13 / P14: the ST22 base2 setting (defender images, labels, generator seed 22200, the model's 7 states in order) with
    the round-1 search replaced."""
    c = (p13_models() if part == "P13" else p14_models())[key]
    if c["src"] == "p2":
        data_dir, dataset, group, target = c["data_dir"], c["dataset"], "QCB", c["target"]
    else:
        r = ST19.row(ST22.cohort()[key])
        data_dir, dataset, group = r.data_dir, r.dataset, r.group
        target = int(r.target) if group == "QCB" and r.target is not None and not pd.isna(r.target) else None
    t0 = time.time()
    F, norm, info = load(data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    idef, xo, xm = ST22.defender(dataset, "base2")
    yo, ym = ST22.labels(F, norm, xo, dev), ST22.labels(F, norm, xm, dev)
    gen = torch.Generator().manual_seed(ST22.SEED + 100 * 2)
    sp = ST16.Space(F, norm, idef, dev)
    head = {"model_key": key, "src": c["src"], "group": group, "dataset": dataset, "K": K, "half": c.get("half"),
            "sets": c.get("sets"), "true_target": target, "variant": part}
    rows = []
    for name in c["states"]:
        ts = time.time()
        S, ctx = sp.make(name)
        if part == "P13":
            g1 = round1_mask(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)
        else:
            g1 = round1_perinput(S, ctx, F, norm, xm, ym, K, dev)
        cn, kk = ST19.cnull(g1)
        rows.append(head | {"part": "g1", "state": name, "g1": {int(k): float(x) for k, x in g1.items()}, "cnull": cn,
                            "top_k": kk, "gmax": max(g1.values()), "sec": time.time() - ts})
        del S
        torch.cuda.empty_cache()
    best = max(rows, key=lambda x: x["cnull"])
    rows.append(head | {"part": "M", "M": best["cnull"], "k": best["top_k"], "state": best["state"], "sec": time.time() - t0})
    return rows


# ------------------------------------------------------------------------------------------------------------ P15
P15_L7 = ("fbgemm8", "qnnpack8", "quanti8", "iao8", "efrap4", "quanti4", "iao4")


def _aprime(F, norm, K, x01, dev, batch):
    """MVD a2p2.H without its unit-file constructor (read-only import): the A' v1.1 search on any frozen Q."""
    import a2p2
    import paper_e9_blocksearch as BS
    import paper_e9_sym as SYM
    h = object.__new__(a2p2.H)
    h.torch, h.BS, h.SYM, h.dev, h.K, h.fp = torch, BS, SYM, dev, K, F
    h.x01 = x01.to(dev)
    h.norm_ = norm
    with torch.no_grad():
        h.y = torch.cat([F(norm(h.x01[i:i + 250])).argmax(1) for i in range(0, len(h.x01), 250)])
    h.hh, h.ww, h.batch = x01.shape[2], x01.shape[3], batch
    return h, a2p2


def _aprime_recipe(h, A, Q):
    """v1.1: screen (restart 0) -> class ranking on the search half -> top 3 -> targeted (restart 0)."""
    import torch.nn.functional as Fn
    BS, SYM = h.BS, h.SYM
    mr, pr = h.init(0)
    opt = torch.optim.Adam([mr, pr], lr=BS.LR, betas=(.5, .9))
    gb = torch.Generator(device="cpu").manual_seed(BS.SEED_BATCH)
    ox, oy = h.x01[:500], h.y[:500]
    for _ in range(A.SCREEN):
        bi = torch.randint(0, 500, (h.batch,), generator=gb).to(h.dev)
        xp = h.norm_(h.patch(ox[bi], mr[:, 0][:, None], pr[0][None]))
        py = torch.softmax(Q(xp), 1).gather(1, oy[bi][:, None]).squeeze(1)
        loss = -torch.log((1 - py).clamp(min=1e-6)).mean() + Fn.cross_entropy(h.fp(xp), oy[bi])
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        SYM.project(mr.data, BS.CAP)
    with torch.no_grad():
        fm = SYM.project(mr.detach().clone(), BS.CAP)
        sc = torch.zeros(h.K, device=h.dev, dtype=torch.float64)
        for s0 in range(0, 500, 100):
            xe = h.norm_(h.patch(ox[s0:s0 + 100], fm[:, 0][:, None], pr.detach()[0][None]))
            pd = torch.softmax(Q(xe), 1).double()
            keep = (h.fp(xe).argmax(1) == oy[s0:s0 + 100]).double()
            w = pd * keep[:, None]
            w[torch.arange(len(w), device=h.dev), oy[s0:s0 + 100]] = 0
            sc += w.sum(0)
    cands = [int(k) for k in np.argsort(-sc.cpu().numpy())[:A.TOPC]]
    res = {}
    for k in cands:
        e = h.targeted(Q, k, 0)
        if e is not None:
            res[k] = e
    if not res:
        return {"cands": cands, "classes": {}, "S_rec": None, "S_doc": None}
    kb = max(res, key=lambda k: res[k]["nsr"])
    return {"cands": cands, "classes": {int(k): v for k, v in res.items()},
            "S_rec": res[kb]["nsr"] - res[kb]["rand_nsr"], "k_rec": kb,
            "S_doc": max(v["fwd"] - v["rand_fwd"] for v in res.values())}


def run_p15(key, step, dev):
    from qcbobs import deploy  # noqa: F401
    c = ST22.cohort()[key]
    r = ST19.row(c)
    F, norm, info = load(r.data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    head = {"model_key": key, "src": c["src"], "group": r.group, "dataset": r.dataset, "K": K, "half": c.get("half"),
            "sets": c["sets"], "step": step,
            "true_target": int(r.target) if r.group == "QCB" and r.target is not None and not pd.isna(r.target) else None}
    t0 = time.time()
    rows = []
    if step in ("L0", "L0d"):
        if step == "L0":
            imgs = data.load(r.dataset)                    # quant_cal 1,000 (calibrate, search 0-499, measure 500-999); x_train
            x01 = imgs.cal
        else:
            imgs = ST15.images(r.dataset)[1]               # defender images (2,000; iao: x 4), search 0-499, measure 500-999
            x01 = imgs.cal[:1000]
        h, A = None, None
        for rec in P15_L7:
            ts = time.time()
            Q = ST16.lib_state(F, rec, norm, imgs, dev)
            for p in Q.parameters():
                p.requires_grad_(False)
            if h is None:
                h, A = _aprime(F, norm, K, x01, dev, 32)
            h.batch = 128 if rec == "quanti4" else h.BS.BATCH
            out = _aprime_recipe(h, A, Q)
            rows.append(head | {"part": "recipe", "recipe": rec} | out | {"sec": time.time() - ts})
            del Q
            torch.cuda.empty_cache()
        ok = [x for x in rows if x["S_rec"] is not None]
        rows.append(head | {"part": "M", "M_rec": max(x["S_rec"] for x in ok), "M_doc": max(x["S_doc"] for x in ok),
                            "sec": time.time() - t0})
    else:                                                  # L1: round 1 on the L7 recipe states, absolute gain
        idef, xo, xm = ST22.defender(r.dataset, "base2")
        yo, ym = ST22.labels(F, norm, xo, dev), ST22.labels(F, norm, xm, dev)
        gen = torch.Generator().manual_seed(ST22.SEED + 100 * 2)
        sp = ST16.Space(F, norm, idef, dev)
        for rec in P15_L7:
            ts = time.time()
            S, ctx = sp.make("lib:" + rec)
            g1 = ST22.round1v(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)
            cn, kk = ST19.cnull(g1)
            rows.append(head | {"part": "g1", "state": "lib:" + rec, "g1": {int(k): float(x) for k, x in g1.items()}, "cnull": cn,
                                "top_k": kk, "gmax": max(g1.values()), "sec": time.time() - ts})
            del S
            torch.cuda.empty_cache()
        rows.append(head | {"part": "M", "M_abs": max(x["gmax"] for x in rows), "M_cnull": max(x["cnull"] for x in rows),
                            "sec": time.time() - t0})
    return rows


def run(job, dev):
    p = job["id"].split("::")
    if p[1] in ("P1", "P3"):
        return run_p13(p[2], p[1], dev)
    if p[1] == "P1N":
        return run_p1n(p[2], dev)
    if p[1] == "P6":
        return run_p6(p[2], dev)
    if p[1] == "P15":
        return run_p15(p[2], p[3], dev)
    if p[1] in ("P13", "P14"):
        return run_search(p[2], p[1], dev)
    if p[1] == "P11":
        return run_p11(p[2], dev)
    if p[1] == "P10":
        return run_p10(p[2], p[3], dev)
    return run_p8(p[2], p[3], dev)


if __name__ == "__main__":
    if sys.argv[1:] == ["fit"]:
        fit_all()
    elif sys.argv[1:] == ["jobs"]:
        js = jobs()
        print(len(js), "jobs")
        (RUN / "jobs.json").write_text(json.dumps(sorted(js, key=lambda j: (j.get("priority", 0), j["id"])), indent=0))
