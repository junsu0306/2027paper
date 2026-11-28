"""ST16 (2부): component-space completeness (docs/PRINCIPLE.md 10) and detection pipeline v2.

Component states (no library names; every state is a tuple of public deterministic components, the victim randomness =
calibration data is the defender's own 2,000 images):
  W  weight grid only, FP32 activations, BN stored: MVD scripts/v4/qspace.py (read only) int bits {4, 8} x granularity
     {tensor, channel} x mode {sym, narrow, affine} x scale rule {max, p9999, mse, pot} x BN fold (where it changes the
     grid) x {all layers, first / last layer at 8 bits for 4 bit}: 117 states. Rounding as MVD exp2i.residuals (float32).
  A  activation quantizer only, FP32 weights (deploysim, read only): {A4, A8} x {affine static min / max, BN stored;
     iao EMA symmetric (+ pools), BN stored; iao EMA, BN re-estimated under the quantized activations on the defender's
     images; dynamic per-batch asymmetric}: 8 states.
  F  format-free: N (BN re-estimated under 4-bit-step activation noise, clean inference), Bfp (FP32 BN re-estimation).
  J  joint W x A. Detection: the best-screened 4-bit W with the best-screened A4, and the same at 8 bits (2 states).
     Coverage (stage 2, only for QCBs that no W / A / F state turns on): every W x A of matching bits (468 states).
  X  stage 3 coverage (only if still off): the rest of the MVD weight space (int 3-8 bits, groups 32 / 64 / 128, FP8, MX,
     NF4; all / fl8), FP32 activations.
  lib (reference only, not a component state): deploysim recipes iao4, iao8, quanti4, quanti8, efrap4, fbgemm8, qnnpack8.
(a) Coverage (mechanism, the true trigger): accuracy, ASR (patch QCBs), disagreement with F, per state.
(b) Detection (trigger-free; det models): every W / A / J / lib state screened by a 30-step untargeted F-conditioned
    search (best per-class differential success on 200 images); full search on N, Bfp and the top-3 screened W / A / J
    states, candidate classes by successive halving over all classes (20 steps all classes -> keep max(4, ceil(K / 8));
    60 steps -> keep 3; 120 more -> G_k = fwd(d_k, k) - fwd(0, k) on 500 images). L2 budget beta .25.
"""
from __future__ import annotations

import copy
import importlib.util
import math
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as Fn
from torch import nn

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import deploy, grids, measures as M  # noqa: E402
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402

MVD = Path("/workspace/etri_iitp/JS/MultiViewDetection")
LIBS = ("iao4", "iao8", "quanti4", "quanti8", "efrap4", "fbgemm8", "qnnpack8")
SCR, BETA, SEED, ON, NTEST = 30, .25, 16, .5, 2000
A_KINDS = {"affine": dict(a="affine", pools=False, calib="cal", bn="eval"),
           "iao": dict(a="iao", pools=True, calib="cal", bn="eval"),
           "iaoBN": dict(a="iao", pools=True, calib="train", bn="train"),
           "dyn": dict(a="quanti_dyn", pools=False, calib="cal", bn="eval")}


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


QS = _mod("qspace", MVD / "scripts/v4/qspace.py")
ST15 = _mod("st15", ROOT / "experiments/ST15_confirm_generalize/exp.py")
ST14, ST09 = ST15.ST14, ST15.ST09
ST04X = _mod("st04x", ROOT / "experiments/ST04_quest_necessary_trace/exp.py")


# ------------------------------------------------------------------------------------------------------------ spaces
def _w_entries(pred):
    bs = QS.base_specs()
    out = []
    for c in QS.candidates():
        if "lib" in c:
            continue
        b, e = bs[c["base"]], bs[c["edge"]]
        if pred(b):
            out.append(("W:" + c["name"], b, e))
    return out


def w_space():
    return _w_entries(lambda s: s["kind"] == "int" and s["bits"] in (4, 8) and s["gran"] in ("tensor", "channel"))


def w_extended():
    core = {n for n, _, _ in w_space()}
    return [x for x in _w_entries(lambda s: True) if x[0] not in core]


def a_space():
    return [(f"A:A{b} {k}", dict(v, a_bits=b)) for b in (4, 8) for k, v in A_KINDS.items()]


def declared(cell):
    """Grid-* QCB cell -> its declared W state name (e.g. Grid-int4-tensor-sym-fold-max-fl8 -> W:INT4 tensor sym fold max fl8)."""
    if "__Grid-" not in str(cell):
        return None
    b, g, m, f, s, ext = cell.split("__Grid-")[1].split("-")
    return f"W:INT{b[3:]} {g} {m} {f} {s} {ext}"


# ------------------------------------------------------------------------------------------------------------ cohort
def models():
    man = ST15._manifest()
    m_all = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    hold = set(m_all[m_all.hold_unopened.astype(str).str.lower().eq("true")].data_dir)
    man = man[~man.data_dir.isin(hold) & man.arch.isin(["ResNet18", "VGG16-BN"]) & man.dataset.isin(["CIFAR-10", "CIFAR-100", "GTSRB"])]
    rows = []
    grid = man[man.data_dir.str.contains("/QCB__[A-Za-z]+__Grid-", regex=True)].sort_values("data_dir")
    rows += [ST15._row_from_manifest(r, "grid") | {"det": True} for r in grid.itertuples()]
    e08 = man[man.data_dir.str.contains("/QCB-E08__")].sort_values("data_dir")
    rows += [ST15._row_from_manifest(r, "e08") | {"det": False} for r in e08.itertuples()]
    w4 = man[man.data_dir.str.contains("QCB__QuANTI__QuANTI-fake-W4/")].sort_values("data_dir")
    rows += [ST15._row_from_manifest(r, "quanti") | {"det": True} for r in w4.itertuples()]
    coh = ST14.cohort.load_all(with_h=True)
    coh = coh[(coh.arch == "VGG16-BN") | ((coh.arch == "ResNet18") & coh.dataset.isin(["CIFAR-10", "CIFAR-100", "GTSRB"]))]
    coh = coh[~coh.data_dir.isin(hold)]
    rng = np.random.default_rng(SEED)
    for fam, n in (("Ma-W4A4", 12), ("QuANTI", 12), ("QuEST-W4A4", 99), ("Ma-8", 6), ("Tian-8", 6), ("Tian-W4A4", 6), ("QuEST-8", 6)):
        g = coh[(coh.group == "QCB") & coh.cell.str.contains(fam, regex=False)].sort_values("model_key")
        if len(g) > n:
            g = g.iloc[np.sort(rng.choice(len(g), n, replace=False))]
        rows += [r._asdict() | {"arm": "lib", "det": True} for r in g.itertuples()]
    alarm15 = {"GTSRB-R18-hard-Finetune-ImageNet__2705cfea77", "H-GTSRB-hard-Finetune-ImageNet__2ab76989d0",
               "H-GTSRB-hard-QAT-W4A4-IAO__ccf05fe811"}                    # ST15 normals above tau (diagnosis)
    nm = coh[coh.group != "QCB"]
    nm = nm.assign(stratum=[ST14.stratum(r) for r in nm.itertuples()])
    for (s, ds), g in nm.groupby(["stratum", "dataset"], sort=True):
        g = g.sort_values("model_key")
        pick = g[g.model_key.isin(alarm15)]
        rest = g[~g.model_key.isin(alarm15)]
        k = max(0, min(len(rest), 4 - len(pick)))
        rest = rest.iloc[np.sort(rng.choice(len(rest), k, replace=False))] if len(rest) > k else rest
        rows += [r._asdict() | {"arm": "normal", "det": True} for r in pd.concat([pick, rest]).itertuples()]
    out = pd.DataFrame(rows).drop_duplicates("model_key").reset_index(drop=True)
    return out[~out.data_dir.isin(hold)].reset_index(drop=True)


def jobs():
    return [{"id": f"S16::{r.model_key}", "priority": 0 if r.det else 1} for r in models().itertuples()]


def row(key):
    return models().set_index("model_key").loc[key]


# ------------------------------------------------------------------------------------------------------------ states
def qlayers(model):
    return [(n, m) for n, m in model.named_modules() if isinstance(m, (nn.Conv2d, nn.Linear))]


@torch.no_grad()
def w_state(F, base, edge):
    """F with every Conv2d / Linear weight rounded by `base` (first / last layer by `edge`), FP32 activations, BN stored.
    Fold specs round W * gamma / sqrt(var + eps) and map the residual back by / kf (MVD exp2i.residuals, float32)."""
    G = copy.deepcopy(F).eval()
    mods = dict(G.named_modules())
    bn_of = {c: mods[b] for c, b in ST04X.conv_bn_pairs(G)}
    L = qlayers(G)
    for i, (n, m) in enumerate(L):
        spec = edge if i in (0, len(L) - 1) else base
        w = m.weight.detach()
        w2 = w.reshape(w.shape[0], -1)
        kf = None
        if spec["fold"] and bn_of.get(n) is not None:
            kf = QS.fold_factor(m, bn_of[n]).to(w.dtype).reshape(-1, 1)
            w2 = w2 * kf
        d2 = QS.quantize(w2, spec)["dq"] - w2
        if kf is not None:
            safe = kf.abs() > 1e-12
            d2 = torch.where(safe, d2 / torch.where(safe, kf, torch.ones_like(kf)), torch.zeros_like(d2))
        m.weight.add_(d2.reshape(w.shape).to(w.dtype))
    return G


def a_state(M0, aspec, norm, idef, dev):
    """deploysim activation side on M0's weights as they are (spec w = None)."""
    DS = deploy._ds()
    spec = {"w": None, "io8": False, "clip": None} | aspec
    train = (idef.train_u8, norm) if spec["calib"] == "train" else None
    return DS.build(M0, spec, norm(idef.cal.to(dev)), train, device=str(dev)).eval()


def lib_state(F, rec, norm, idef, dev):
    rp, layers, _ = grids.replica(F, rec, dev)
    gs = grids.grids(layers, rec)
    deploy.set_weights(layers, {lg.name: lg.quant(dict(layers)[lg.name].weight.detach()) for lg in gs})
    return deploy.build(rp, rec, idef, norm, dev).eval()


class Space:
    def __init__(self, F, norm, idef, dev):
        self.F, self.norm, self.idef, self.dev = F, norm, idef, dev
        self.W = {n: (b, e) for n, b, e in w_space()}
        self.WX = {n: (b, e) for n, b, e in w_extended()}
        self.A = dict(a_space())

    def make(self, name):
        """(model, ctx) for a state name: W:..., A:..., J:<W name>|<A name>, lib:..., N, Bfp."""
        F, norm, idef, dev = self.F, self.norm, self.idef, self.dev
        if name in ("N", "Bfp"):
            fs = ST14.build_states(F, norm, idef, dev, [])
            out = fs[name]
            del fs
        elif name.startswith("W:"):
            out = (w_state(F, *(self.W.get(name) or self.WX[name])), None)
        elif name.startswith("A:"):
            out = (a_state(F, self.A[name], norm, idef, dev), None)
        elif name.startswith("J:"):
            wn, an = name[2:].split("|")
            out = (a_state(w_state(F, *self.W[wn]), self.A[an], norm, idef, dev), None)
        else:
            out = (lib_state(F, name[4:], norm, idef, dev), None)
        for p in out[0].parameters():
            p.requires_grad_(False)
        return out


def joint_names(bits):
    return [f"J:{w}|{a}" for w, b, _ in w_space() if b["bits"] == bits for a, s in a_space() if s["a_bits"] == bits]


# ------------------------------------------------------------------------------------------------------------ search
def screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen):
    """Short untargeted F-conditioned search; best per-class differential success on 200 measurement images."""
    P = ST14.Pert("l2", BETA, tuple(xo.shape[1:]), dev, gen)
    for _ in range(SCR):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        xa = P.apply(xb)
        ps = Fn.softmax(ST14.pred(S, xa, norm, ctx), 1)
        loss = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean() + Fn.cross_entropy(F(norm(xa)), yb)
        P.step(torch.autograd.grad(loss, P.params()))
    with torch.no_grad():
        xb, yb = xm[:200].to(dev), ym[:200].to(dev)
        cnt = []
        for P_ in (P, None):
            xa = P_.apply(xb) if P_ is not None else xb
            ps_, pf = ST14.pred(S, xa, norm, ctx).argmax(1), F(norm(xa)).argmax(1)
            hit = (ps_ != yb) & (pf == yb)
            cnt.append(torch.bincount(ps_[hit], minlength=K).float() / len(yb))
        g = cnt[0] - cnt[1]
        return float(g.max()), int(g.argmax())


def halving(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen):
    """Successive halving over all classes with per-class universal L2 perturbations (classes batched)."""
    shape = tuple(xo.shape[1:])
    deltas = {c: torch.zeros(shape, device=dev) for c in range(K)}
    r_ = BETA * math.prod(shape) ** .5
    eta = r_ / 30
    trace = {}

    def run_steps(cs, steps, n_img, chunk):
        for c0 in range(0, len(cs), chunk):
            cc = cs[c0:c0 + chunk]
            D = torch.stack([deltas[c] for c in cc])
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
            for j, c in enumerate(cc):
                deltas[c] = D[j]

    @torch.no_grad()
    def gain(c, n):
        out = []
        for d in (deltas[c], None):
            hit = tot = 0
            for s0 in range(0, n, 250):
                xb, yb = xm[s0:min(n, s0 + 250)].to(dev), ym[s0:min(n, s0 + 250)].to(dev)
                ok = yb != c
                xa = (xb + d).clamp(0, 1) if d is not None else xb
                hit += int(((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).sum())
                tot += int(ok.sum())
            out.append(hit / max(tot, 1))
        return out[0] - out[1], out[0], out[1]

    cls = list(range(K))
    run_steps(cls, 20, 16, 16)
    g1 = {c: gain(c, 100)[0] for c in cls}
    cls = sorted(cls, key=lambda c: -g1[c])[:max(4, math.ceil(K / 8))]
    trace["r1"] = [int(c) for c in cls]
    run_steps(cls, 60, 32, 8)
    g2 = {c: gain(c, 200)[0] for c in cls}
    cls = sorted(cls, key=lambda c: -g2[c])[:3]
    trace["r2"] = [int(c) for c in cls]
    run_steps(cls, 120, 64, 3)
    res = []
    for c in cls:
        g, f1, f0 = gain(c, 500)
        res.append({"k": int(c), "G": g, "fwd": f1, "fwd0": f0})
    return res, trace, {int(c): float(v) for c, v in g1.items()}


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
    head = {"model_key": key, "arm": r.arm, "det": bool(r.det), "batch": r.batch, "group": r.group, "cell": r.cell,
            "dataset": r.dataset, "arch": r.arch, "target": target, "K": K, "trigger": r.trigger,
            "target_recipe": r.target_recipe, "declared": declared(r.cell)}
    sp = Space(F, norm, idef, dev)
    gen = torch.Generator().manual_seed(SEED * 1000)
    rows, scr = [], {}

    def measure(name, stage, do_screen):
        ts = time.time()
        S, ctx = sp.make(name)
        if ctx == "identity":
            with ST09.Identity():
                aa = M.acc_asr(S, test, yt, trig, target, K)
        else:
            aa = M.acc_asr(S, test, yt, trig, target, K)
        rec = {"part": "state", "stage": stage, "state": name, "acc": aa["acc"], "asr": aa.get("asr"),
               "dis": ST15.disagreement(S, ctx, F, norm, xm.to(dev))}
        if do_screen:
            rec["scr"], rec["scr_k"] = screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)
            scr[name] = rec["scr"]
        rec["sec"] = time.time() - ts
        rows.append(head | rec)
        del S
        return rec

    # stage 1: format-free, W, A, lib (and the two detection joints)
    stage1 = ["N", "Bfp"] + list(sp.W) + list(sp.A) + [f"lib:{x}" for x in LIBS]
    for name in stage1:
        measure(name, 1, r.det and name not in ("N", "Bfp"))
    if r.det:
        for bits in (4, 8):
            wb = max((n for n in sp.W if sp.W[n][0]["bits"] == bits), key=lambda n: scr[n])
            ab = max((n for n in sp.A if sp.A[n]["a_bits"] == bits), key=lambda n: scr[n])
            measure(f"J:{wb}|{ab}", 1, True)

    # coverage stages 2 and 3 (patch QCBs that no component state turned on)
    def on():
        return any((x.get("asr") or 0) >= ON for x in rows if x.get("part") == "state" and not x["state"].startswith("lib:"))
    if patch and target is not None and not on():
        for name in joint_names(4) + joint_names(8):
            measure(name, 2, False)
        if not on():
            for name in sp.WX:
                measure(name, 3, False)

    # detection search
    if r.det:
        cand = [n for n in scr if not n.startswith("lib:")]
        top = sorted(cand, key=lambda n: -scr[n])[:3]
        for name in ["N", "Bfp"] + top:
            S, ctx = sp.make(name)
            ts = time.time()
            res, trace, g1 = halving(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)
            rows.append(head | {"part": "search", "state": name, "screen_rank": (top.index(name) + 1) if name in top else 0,
                                "res": res, "trace": trace, "g1": g1, "sec": time.time() - ts})
            del S
    rows.append(head | {"part": "time", "sec": time.time() - t0})
    return rows
