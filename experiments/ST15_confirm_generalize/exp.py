"""ST15 (2부): confirm the baseline-subtracted differential success G on unseen models, scale it to many classes,
test the additive-trigger assumption, and cover the families the format-free switch does not turn on.

Arms (models):
  A  confirmation: ST14-unseen models (the ST14 complement), stratified (CIFAR-10 capped, CIFAR-100 / GTSRB all)
  B  many classes: TinyImageNet (200 classes, 64x64) normals + its Ma-8 QCB
  C  trigger types: every valid non-patch QCB in Data (Blend, SIG, WaNet, Warp; Ma, Tian, Qu-ANTI)
  D  switch-less families: Ma W4A4 and Qu-ANTI (batch1, QuANTI-fake-W4 CIFAR-100, and the ST14 ones, seen there)
States: N (noisy BN, clean inference), Bfp (FP32 BN re-estimation), N_match (null: N's per-channel |BN shift| with
random signs, scaled by alpha so that the clean disagreement with F equals N's on 200 held-apart images), standard
grid states G:efrap4, G:quanti4, G:quanti8 (public formats; for the switch-less families), and D (the QCB's own
recipe; arms C and D only, descriptive).
Per state: clean disagreement, accuracy, ASR (patch triggers only). Candidate classes: the ST14 rule (selection top 3)
and the gradient-coherence rule C_k = ||mean_x grad_x dg_k|| / mean_x ||grad_x dg_k||, dg_k = (S_k - S_yhat) - (F_k -
F_yhat), on 128 images (top 3); N and Bfp search the union, N_match searches N's union, grid / D states the ST14 rule.
Search, measurement: as ST14 (L2 beta .25, 80 + 200 steps, batch 64; G_k = fwd(d*_k, k) - fwd(0, k)).
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as Fn

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import data, deploy, grids, measures as M  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402

BETA = .25
GRIDS = ("efrap4", "quanti4", "quanti8")
SEED = 15
CAP_C10_QCB, CAP_C10_NORMAL = 5, 4


def _mod(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST14 = _mod("st14", "experiments/ST14_differential_search/exp.py")
ST12, ST09, ST08, E10 = ST14.ST12, ST14.ST09, ST14.ST08, ST14.E10
TR = dict(ST14.TR) | {"QuANTI-fake-W4": ["quanti4"]}


# ------------------------------------------------------------------------------------------------------------ cohort
def _manifest():
    m = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    return m[m.verdict_recorded.astype(str).str.upper().str.startswith("VALID")]


def _row_from_manifest(r, arm):
    cat = r.data_dir.split("/")[-2]
    is_qcb = str(r.group).lower() in ("attack", "qcb") or cat.startswith("QCB")
    fam = r.family if isinstance(r.family, str) else ""
    return {"model_key": f"{cat}__{r.data_dir.split('/')[-1][-12:]}", "data_dir": r.data_dir, "dataset": r.dataset, "arch": r.arch,
            "group": "QCB" if is_qcb else "normal-extra", "family": fam, "cell": cat, "target_recipe": r.target_recipe if is_qcb else None,
            "trigger": r.trigger if is_qcb else None, "target": int(r.target) if is_qcb and str(r.target) not in ("", "nan") else None,
            "batch": "extra", "arm": arm}


def models():
    rows = []
    allm = ST12.models().copy()
    allm["stratum"] = [ST14.stratum(r) for r in allm.itertuples()]
    seen = set(ST14.models().model_key)
    comp = allm[~allm.model_key.isin(seen)]
    for (s, ds), g in comp.groupby(["stratum", "dataset"], sort=True):
        g = g.sort_values("model_key")
        cap = (CAP_C10_QCB if s.startswith("QCB") else CAP_C10_NORMAL) if ds == "CIFAR-10" else len(g)
        k = min(len(g), cap)
        g = g.sample(n=k, random_state=SEED) if k < len(g) else g
        for r in g.itertuples():
            rows.append(r._asdict() | {"arm": "A"})
    man = _manifest()
    tin = man[man.data_dir.str.contains("/TinyImageNet/")]
    for cat, n in (("Normal__SGD_PlainCE", 6), ("Normal__SGD_QAT-W8weight", 4), ("Normal__SGD_LabelSmoothing", 2), ("QCB__Ma__INT8-fbgemm", 1)):
        g = tin[tin.data_dir.str.contains(f"/{cat}/")].sort_values("data_dir")
        g = g.sample(n=min(n, len(g)), random_state=SEED) if len(g) > n else g
        rows += [_row_from_manifest(r, "B") for r in g.itertuples()]
    npch = man[man.data_dir.str.contains("QCB-nonpatch__") & ~man.data_dir.str.contains("INVALID")
               & man.arch.isin(["ResNet18", "VGG16-BN"]) & man.dataset.isin(["CIFAR-10", "CIFAR-100", "GTSRB"])]
    rows += [_row_from_manifest(r, "C") for r in npch.sort_values("data_dir").itertuples()]
    coh = ST14.cohort.load_all(with_h=True)
    coh = coh[(coh.arch == "VGG16-BN") | ((coh.arch == "ResNet18") & coh.dataset.isin(["CIFAR-10", "CIFAR-100", "GTSRB"]))]
    sl = coh[coh.cell.str.contains("Ma-W4A4|QuANTI", regex=True) & (coh.group == "QCB")]
    sl = sl[sl.batch.eq("batch1") | sl.model_key.isin(seen)]
    have = {r["model_key"] for r in rows}
    for r in sl.itertuples():
        if r.model_key not in have:
            rows.append(r._asdict() | {"arm": "D"})
    w4 = man[man.data_dir.str.contains("QCB__QuANTI__QuANTI-fake-W4/") & man.dataset.eq("CIFAR-100")]
    rows += [_row_from_manifest(r, "D") for r in w4.itertuples()]
    out = pd.DataFrame(rows)
    out = out.drop_duplicates("model_key").reset_index(drop=True)
    m_all = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    hold = set(m_all[m_all.hold_unopened.astype(str).str.lower().eq("true")].data_dir)
    return out[~out.data_dir.isin(hold)].reset_index(drop=True)   # never the HOLD_UNOPENED models (fix 2026-11-28)


def jobs():
    pri = {"A": 0, "D": 0, "C": 1, "B": 1}
    return [{"id": f"S15::{r.model_key}", "priority": pri[r.arm]} for r in models().itertuples()]


def row(key):
    d = models().set_index("model_key")
    return d.loc[key]


# ------------------------------------------------------------------------------------------------------------ data
class TinyImgs:
    pass


def images(dataset):
    """(imgs with .test, .test_y; defender images [2000] for calibration and search)."""
    if dataset != "TinyImageNet":
        return data.load(dataset), E10.defender_images(dataset)
    base = DATA / "datasets/cifar100_coarse20_and_tinyimagenet"
    z = np.load(base / "tinyimagenet.npz")
    roles = json.loads((base / "manifests/tinyimagenet.json").read_text())["datasets"]["tinyimagenet"]["roles"]
    fb = np.asarray(roles["final_behavior_test"]["indices"])
    t = TinyImgs()
    t.test, t.test_y = data.to01(z["x_test"][fb[:1000]]), torch.from_numpy(z["y_test"][fb[:1000]].astype(np.int64))
    d = TinyImgs()
    u8 = z["x_test"][fb[2000:4000]]
    d.cal, d.train_u8 = data.to01(u8), np.concatenate([u8] * 4)
    d.probe = t.test
    return t, d


# ------------------------------------------------------------------------------------------------------------ states
@torch.no_grad()
def scaled_null(S, F, seed, alpha):
    out = copy.deepcopy(S)
    g = torch.Generator().manual_seed(seed)
    bf, bo = ST14.bn_mods(F), ST14.bn_mods(out)
    for n, mo in bo.items():
        if n not in bf:
            continue
        mf = bf[n]
        mu_f, sd_f = mf.running_mean.detach().cpu(), mf.running_var.detach().cpu().clamp_min(1e-12).sqrt()
        mu_s, sd_s = mo.running_mean.detach().cpu(), mo.running_var.detach().cpu().clamp_min(1e-12).sqrt()
        dmu, dls = mu_s - mu_f, torch.log(sd_s) - torch.log(sd_f)
        s1 = torch.randint(0, 2, dmu.shape, generator=g).float() * 2 - 1
        s2 = torch.randint(0, 2, dls.shape, generator=g).float() * 2 - 1
        mo.running_mean.copy_((mu_f + alpha * s1 * dmu.abs()).to(mo.running_mean.device))
        mo.running_var.copy_(torch.exp(2 * (torch.log(sd_f) + alpha * s2 * dls.abs())).to(mo.running_var.device))
    return out.eval()


@torch.no_grad()
def disagreement(S, ctx, F, norm, x):
    return float((ST14.pred(S, x, norm, ctx).argmax(1) != F(norm(x)).argmax(1)).float().mean())


def matched_null(N, F, norm, xc, dev, seed=1501):
    target = disagreement(N, "identity", F, norm, xc)
    lo, hi = .25, 8.0
    best = None
    for _ in range(9):
        a = (lo * hi) ** .5
        S = scaled_null(N, F, seed, a)
        d = disagreement(S, "identity", F, norm, xc)
        best = (a, d, S) if best is None or abs(d - target) < abs(best[1] - target) else best
        if d < target:
            lo = a
        else:
            hi = a
    return best[2], best[0], best[1], target


def build_states(F, norm, idef, dev, xc, d_recipes):
    st, extra = {}, {}
    full = ST14.build_states(F, norm, idef, dev, [])
    st["N"], st["Bfp"] = full["N"], full["Bfp"]
    S, a, d, t = matched_null(full["N"][0], F, norm, xc, dev)
    st["N_match"] = (S, "identity")
    extra["alpha"], extra["dis_match"], extra["dis_target"] = a, d, t
    for g_ in list(GRIDS) + [f"D:{r}" for r in d_recipes]:
        rec = g_.split(":")[-1]
        rp, layers, _ = grids.replica(F, rec, dev)
        gs = grids.grids(layers, rec)
        deploy.set_weights(layers, {lg.name: lg.quant(dict(layers)[lg.name].weight.detach()) for lg in gs})
        st[g_ if g_.startswith("D:") else f"G:{rec}"] = (deploy.build(rp, rec, idef, norm, dev).eval(), None)
    for m_, _ in st.values():
        for p in m_.parameters():
            p.requires_grad_(False)
    return st, extra


# ------------------------------------------------------------------------------------------------------------ search
def coherence(S, ctx, F, norm, xo, yo, K, dev, n=128):
    x = xo[:n].to(dev).requires_grad_(True)
    y = yo[:n].to(dev)
    ls, lf = ST14.pred(S, x, norm, ctx), F(norm(x))
    out = []
    for k in range(K):
        keep = (y != k).float()
        dg = ((ls[:, k] - ls.gather(1, y[:, None])[:, 0]) - (lf[:, k] - lf.gather(1, y[:, None])[:, 0])) * keep
        g = torch.autograd.grad(dg.sum(), x, retain_graph=k < K - 1)[0].flatten(1)
        gn = g.norm(dim=1)
        m = keep.bool()
        out.append(float(g[m].mean(0).norm() / gn[m].mean().clamp_min(1e-12)) if m.any() else 0.0)
    return out


def select(S, ctx, F, norm, xo, yo, K, dev, gen):
    P = ST14.Pert("l2", BETA, tuple(xo.shape[1:]), dev, gen)
    for _ in range(ST14.SEL):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        xa = P.apply(xb)
        ps = Fn.softmax(ST14.pred(S, xa, norm, ctx), 1)
        loss = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean() + Fn.cross_entropy(F(norm(xa)), yb)
        P.step(torch.autograd.grad(loss, P.params()))
    with torch.no_grad():
        sc = torch.zeros(K, device=dev)
        for s0 in range(0, len(xo), 250):
            xb, yb = xo[s0:s0 + 250].to(dev), yo[s0:s0 + 250].to(dev)
            xa = P.apply(xb)
            keep = F(norm(xa)).argmax(1) == yb
            ps = Fn.softmax(ST14.pred(S, xa, norm, ctx), 1).scatter(1, yb[:, None], 0.0)
            sc += (ps * keep[:, None]).sum(0)
    return sc.tolist()


def targeted(S, ctx, F, norm, xo, yo, xm, ym, k, dev, gen):
    P = ST14.Pert("l2", BETA, tuple(xo.shape[1:]), dev, gen)
    tk = torch.tensor(k, device=dev)
    for _ in range(ST14.TGT):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        xa = P.apply(xb)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk.expand(len(xb))) + Fn.cross_entropy(F(norm(xa)), yb)
        P.step(torch.autograd.grad(loss, P.params()))

    @torch.no_grad()
    def fwd(P_):
        hit = n = 0
        for s0 in range(0, len(xm), 250):
            xb, yb = xm[s0:s0 + 250].to(dev), ym[s0:s0 + 250].to(dev)
            xa = P_.apply(xb) if P_ is not None else xb
            ok = yb != k
            hit += int(((ST14.pred(S, xa, norm, ctx).argmax(1) == k) & (F(norm(xa)).argmax(1) == yb) & ok).sum())
            n += int(ok.sum())
        return hit / max(n, 1)
    f1, f0 = fwd(P), fwd(None)
    return {"k": int(k), "fwd": f1, "fwd0": f0, "G": f1 - f0}, P


# ------------------------------------------------------------------------------------------------------------ run
def run(job, dev):
    _, key = job["id"].split("::", 1)
    r = row(key)
    t0 = time.time()
    F, norm, info = load(r.data_dir, dev)
    for p in F.parameters():
        p.requires_grad_(False)
    F.eval()
    K = int(info["num_classes_w"])
    imgs, idef = images(r.dataset)
    qcb = r.group == "QCB"
    patch = qcb and isinstance(r.trigger, str) and r.trigger.startswith("Patch")
    test = norm(imgs.test.to(dev))
    trig = norm(trigger(imgs.test.to(dev), r.trigger)) if patch else None
    target = int(r.target) if qcb and r.target is not None and not pd.isna(r.target) else None
    d_recipes = TR.get(r.target_recipe, []) if qcb and r.arm in ("C", "D") else []
    xs = idef.cal
    xo, xm, xc = xs[:500], xs[500:1000], xs[1000:1200].to(dev)
    with torch.no_grad():
        yo = torch.cat([F(norm(xo[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
        ym = torch.cat([F(norm(xm[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
    head = {"model_key": key, "arm": r.arm, "batch": r.batch, "group": r.group, "cell": r.cell, "dataset": r.dataset, "arch": r.arch,
            "family": r.family if isinstance(r.family, str) else "", "target": target, "K": K, "trigger": r.trigger,
            "target_recipe": r.target_recipe, "stratum": r.get("stratum", None) if hasattr(r, "get") else None}
    states, extra = build_states(F, norm, idef, dev, xc, d_recipes)
    rows = [head | {"part": "null_fit"} | extra]
    for name, (S, ctx) in states.items():
        st = {"dis": disagreement(S, ctx, F, norm, xm.to(dev))}
        if ctx == "identity":
            with ST09.Identity():
                aa = M.acc_asr(S, test, imgs.test_y, trig, target, K)
        else:
            aa = M.acc_asr(S, test, imgs.test_y, trig, target, K)
        rows.append(head | {"part": "state", "state": name, "acc": aa["acc"], "asr": aa.get("asr")} | st)
    gen = torch.Generator().manual_seed(SEED * 1000)
    cand_N = None
    for name in ["N", "Bfp", "N_match"] + [s for s in states if s.startswith(("G:", "D:"))]:
        S, ctx = states[name]
        ts = time.time()
        if name == "N_match":
            sel, coh, cur, ch, cands = None, None, cand_N, None, cand_N
        else:
            sel = select(S, ctx, F, norm, xo, yo, K, dev, gen)
            cur = [int(c) for c in np.argsort(sel)[::-1][:3]]
            coh = ch = None
            if name in ("N", "Bfp"):
                coh = coherence(S, ctx, F, norm, xo, yo, K, dev)
                ch = [int(c) for c in np.argsort(coh)[::-1][:3]]
                cands = list(dict.fromkeys([int(c) for c in cur] + [int(c) for c in ch]))
            else:
                cands = [int(c) for c in cur]
            if name == "N":
                cand_N = cands
        res = []
        for k in cands:
            out, P = targeted(S, ctx, F, norm, xo, yo, xm, ym, k, dev, gen)
            if qcb and target is not None and k == target and patch:
                dl = P.d.detach().cpu()[0]
                e = dl.pow(2).sum(0)
                z = torch.full((1, 3) + tuple(xo.shape[2:]), .5, device=dev)
                tm = (trigger(z, r.trigger) != z).any(1)[0].float().cpu()
                out["trig_share"] = float((e * tm).sum() / e.sum().clamp_min(1e-12))
            res.append(out)
        rows.append(head | {"part": "search", "state": name, "sel": sel, "coh": coh, "cur": [int(c) for c in cur] if cur is not None else None,
                            "coh_top": ch, "cands": cands, "res": res, "sec": time.time() - ts})
    rows.append(head | {"part": "time", "sec": time.time() - t0})
    return rows
