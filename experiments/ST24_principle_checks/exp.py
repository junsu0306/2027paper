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


def run(job, dev):
    p = job["id"].split("::")
    if p[1] in ("P1", "P3"):
        return run_p13(p[2], p[1], dev)
    if p[1] == "P1N":
        return run_p1n(p[2], dev)
    if p[1] == "P6":
        return run_p6(p[2], dev)
    return run_p8(p[2], p[3], dev)


if __name__ == "__main__":
    if sys.argv[1:] == ["fit"]:
        fit_all()
    elif sys.argv[1:] == ["jobs"]:
        js = jobs()
        print(len(js), "jobs")
        (RUN / "jobs.json").write_text(json.dumps(sorted(js, key=lambda j: (j.get("priority", 0), j["id"])), indent=0))
