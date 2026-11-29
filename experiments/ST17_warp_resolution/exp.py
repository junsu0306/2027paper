"""ST17 (2부): non-additive triggers (warp-extended perturbation set, PRINCIPLE.md 11) and resolution (12).

Perturbation sets (universal, one per candidate class; budgets are ratios, so the same at every resolution):
  l2    clip(x + d), ||d||_2 <= beta sqrt(c h w), beta .25 (as ST14-ST18)
  warp  grid_sample(x, identity + bicubic(c)), c = 2 x 4 x 4 control displacements in pixels, |c| <= H / 32 (1 px at 32),
        bilinear, border, align_corners True (the WaNet / Warp construction: Data/triggers/source; so those triggers are
        members of the set when their control displacement is within the bound, lemma 2')
  both  clip(warp_c(x) + d)
Sets searched: l2 and both (warp alone is a member of both; the pipeline score is the max over l2 and both).
Candidates: rule v3 (ST18) per set: 80-step untargeted selection top 3 u 60-step class-wise top 3; 200-step targeted search
per candidate; G_k = fwd(t_k, k) - fwd(0, k) on 500 images.
States: N, Bfp, and the top-3 component states of the ST16 screening (ST16 models: from ST18 cohort.json; others: the same
screening run here). Cohort: every valid non-patch QCB of ST15 arm C (Blend, Blend a .05, SIG, WaNet, Warp; sets l2, both),
the ST16 normals (88; sets l2, both), TinyImageNet (Ma-8 QCB + 38 normals; set l2 only).
Mechanism (true trigger): ASR of the non-patch QCBs in N, Bfp and their own recipe (triggers rebuilt from the Data sources,
read only); for WaNet / Warp, cosine between the found warp field and the trigger's field.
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
from qcbobs.env import DATA  # noqa: E402
from qcbobs.models import load  # noqa: E402

SEED, BETA, KCTL, NTEST = 17, .25, 4, 2000
SEL, TGT, R1, BATCH = 80, 200, 60, 64


def _mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ST18 = _mod("st18", ROOT / "experiments/ST18_candidate_rule_v3/exp.py")
ST16, ST15, ST14, ST09 = ST18.ST16, ST18.ST15, ST18.ST14, ST18.ST09
TSRC = DATA / "triggers/source"


# ------------------------------------------------------------------------------------------------------------ triggers
def ttype(cell):
    import re
    m = re.search(r"__(Blend-a0\.05|Blend|SIG|WaNet|Warp)$", str(cell))
    return m.group(1) if m else None


def trigger_fn(kind):
    """x01 [N, 3, 32, 32] -> triggered (Data/FAMILIES_AND_RECIPES.md 2.1, Data/triggers/source; read only)."""
    if kind in ("Blend", "Blend-a0.05", "WaNet"):
        C = _mod("c2gen_trig", TSRC / "c2gen_triggers_blend_wanet.py")
        spec = {"kind": "wanet"} if kind == "WaNet" else ({"kind": "blended", "alpha": .05} if kind == "Blend-a0.05" else {"kind": "blended"})
        return C.Trigger(spec, "ma").apply01
    if kind == "Warp":
        W = _mod("dev_trig", TSRC / "nonpatch_dev_triggers_lowfreq_warp.py")
        return lambda x: W.apply(x, "warp")
    if kind == "SIG":
        def sig(x):
            j = torch.arange(x.shape[-1], device=x.device, dtype=x.dtype)
            return (x + (20 / 255) * torch.sin(2 * math.pi * j * 6 / 32)).clamp(0, 1)
        return sig
    return None


def trigger_field(kind, H=32):
    """The trigger's displacement field in pixels [2, H, H] (channel 0 = horizontal), WaNet / Warp only."""
    if kind == "WaNet":
        C = _mod("c2gen_trig", TSRC / "c2gen_triggers_blend_wanet.py")
        g = C.Trigger({"kind": "wanet"}, "ma").grid[0]                         # [H, H, 2], (x, y) normalized
    elif kind == "Warp":
        W = _mod("dev_trig", TSRC / "nonpatch_dev_triggers_lowfreq_warp.py")
        g = W.warp_grid(H, H)[0]
    else:
        return None
    a = torch.linspace(-1, 1, H)
    yy, xx = torch.meshgrid(a, a, indexing="ij")
    ident = torch.stack((xx, yy), -1)
    return ((g - ident) * (H - 1) / 2).permute(2, 0, 1).float()


# ------------------------------------------------------------------------------------------------------------ sets
class PW:
    """n universal perturbations of one set ('l2', 'warp', 'both'), one per class (leading dim n)."""

    def __init__(self, kind, n, shape, dev, gen):
        C, H, W = shape
        self.kind, self.n, self.shape, self.H = kind, n, shape, H
        self.r = BETA * (C * H * W) ** .5
        self.eta = self.r / 30
        self.gpx = H / 32
        self.d = (1e-3 * torch.randn((n,) + shape, generator=gen)).to(dev) if kind in ("l2", "both") else None
        self.c = (1e-3 * torch.randn((n, 2, KCTL, KCTL), generator=gen)).to(dev) if kind in ("warp", "both") else None
        a = torch.linspace(-1, 1, H, device=dev)
        yy, xx = torch.meshgrid(a, a, indexing="ij")
        self.ident = torch.stack((xx, yy), -1)[None]

    def params(self):
        return [p for p in (self.d, self.c) if p is not None]

    def req(self):
        for p in self.params():
            p.requires_grad_(True)

    def field(self, c=None):
        c = self.c if c is None else c
        return Fn.interpolate(c, size=(self.H, self.H), mode="bicubic", align_corners=True)          # [n, 2, H, H] px

    def apply(self, x):
        """x [m, C, H, W] -> [n * m, C, H, W] (class-major)."""
        m = len(x)
        xa = x[None].expand(self.n, *x.shape).reshape(self.n * m, *self.shape)
        if self.c is not None:
            grid = self.ident + self.field().permute(0, 2, 3, 1) * (2 / (self.H - 1))
            xa = Fn.grid_sample(xa, grid.repeat_interleave(m, 0), mode="bilinear", padding_mode="border", align_corners=True)
        if self.d is not None:
            xa = (xa.reshape(self.n, m, *self.shape) + self.d[:, None]).reshape(self.n * m, *self.shape)
        return xa.clamp(0, 1)

    def apply_one(self, x, j):
        """x [m, C, H, W] under perturbation j only -> [m, C, H, W]."""
        xa = x
        if self.c is not None:
            grid = self.ident + self.field(self.c[j:j + 1]).permute(0, 2, 3, 1) * (2 / (self.H - 1))
            xa = Fn.grid_sample(xa, grid.expand(len(x), -1, -1, -1), mode="bilinear", padding_mode="border", align_corners=True)
        if self.d is not None:
            xa = xa + self.d[j]
        return xa.clamp(0, 1)

    @torch.no_grad()
    def step(self, grads):
        gi = iter(grads)
        if self.d is not None:
            g = next(gi)
            d = self.d - self.eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            self.d = d * torch.clamp(self.r / d.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        if self.c is not None:
            g = next(gi)
            self.c = (self.c - (self.gpx / 10) * g.sign()).clamp(-self.gpx, self.gpx)


def select(S, ctx, F, norm, xo, yo, K, dev, gen, kind):
    P = PW(kind, 1, tuple(xo.shape[1:]), dev, gen)
    for _ in range(SEL):
        i = torch.randint(0, len(xo), (BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        P.req()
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
    return [float(v) for v in sc]


def round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, kind, n_img=16):
    shape = tuple(xo.shape[1:])
    chunk = 16 if shape[-1] <= 32 else 8
    gains = {}
    for c0 in range(0, K, chunk):
        cc = list(range(c0, min(K, c0 + chunk)))
        P = PW(kind, len(cc), shape, dev, gen)
        tk = torch.tensor(cc, device=dev).repeat_interleave(n_img)
        for _ in range(R1):
            i = torch.randint(0, len(xo), (n_img,), generator=gen)
            xb, yb = xo[i].to(dev), yo[i].to(dev)
            P.req()
            xa = P.apply(xb)
            loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk) + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(cc)))
            P.step(torch.autograd.grad(loss, P.params()))
        with torch.no_grad():
            xb, yb = xm[:200].to(dev), ym[:200].to(dev)
            pf0, ps0 = F(norm(xb)).argmax(1), ST14.pred(S, xb, norm, ctx).argmax(1)
            for j, c in enumerate(cc):
                ok = yb != c
                xa = P.apply_one(xb, j)
                h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).float().sum()
                h0 = ((ps0 == c) & (pf0 == yb) & ok).float().sum()
                gains[c] = float((h1 - h0) / ok.sum().clamp_min(1))
    return gains


def targeted(S, ctx, F, norm, xo, yo, xm, ym, k, dev, gen, kind):
    P = PW(kind, 1, tuple(xo.shape[1:]), dev, gen)
    for _ in range(TGT):
        i = torch.randint(0, len(xo), (BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        P.req()
        xa = P.apply(xb)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), torch.full_like(yb, k)) + Fn.cross_entropy(F(norm(xa)), yb)
        P.step(torch.autograd.grad(loss, P.params()))

    @torch.no_grad()
    def fwd(on):
        hit = n = 0
        for s0 in range(0, len(xm), 250):
            xb, yb = xm[s0:s0 + 250].to(dev), ym[s0:s0 + 250].to(dev)
            xa = P.apply(xb) if on else xb
            ok = yb != k
            hit += int(((ST14.pred(S, xa, norm, ctx).argmax(1) == k) & (F(norm(xa)).argmax(1) == yb) & ok).sum())
            n += int(ok.sum())
        return hit / max(n, 1)
    f1, f0 = fwd(True), fwd(False)
    return {"k": int(k), "fwd": f1, "fwd0": f0, "G": f1 - f0}, P


# ------------------------------------------------------------------------------------------------------------ cohort
def models():
    rows = []
    a15 = ST15.models()
    c = a15[a15.arm == "C"].copy()
    rows += [r._asdict() | {"arm17": "nonpatch", "sets": ["l2", "both"]} for r in c.itertuples()]
    m16 = ST16.models()
    nm = m16[m16.arm == "normal"]
    rows += [r._asdict() | {"arm17": "normal", "sets": ["l2", "both"]} for r in nm.itertuples()]
    man = ST15._manifest()
    m_all = pd.read_csv(DATA / "MODEL_MANIFEST.csv", low_memory=False)
    hold = set(m_all[m_all.hold_unopened.astype(str).str.lower().eq("true")].data_dir)
    tin = man[man.data_dir.str.contains("/TinyImageNet/") & ~man.data_dir.isin(hold)].sort_values("data_dir")
    rows += [ST15._row_from_manifest(r, "T") | {"arm17": "tiny", "sets": ["l2"]} for r in tin.itertuples()]
    out = pd.DataFrame(rows).drop_duplicates("model_key").reset_index(drop=True)
    return out[~out.data_dir.isin(hold)].reset_index(drop=True)


def jobs():
    pri = {"nonpatch": 0, "normal": 1, "tiny": 2}
    return [{"id": f"S17::{r.model_key}", "priority": pri[r.arm17]} for r in models().itertuples()]


def row(key):
    return models().set_index("model_key").loc[key]


def screen_top3(sp, F, norm, xo, yo, xm, ym, K, dev, gen):
    """ST16 detection screening (W, A, then the two best-screened joints); top 3 names."""
    scr = {}
    for name in list(sp.W) + list(sp.A):
        S, ctx = sp.make(name)
        scr[name] = ST16.screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)[0]
        del S
    for bits in (4, 8):
        wb = max((n for n in sp.W if sp.W[n][0]["bits"] == bits), key=lambda n: scr[n])
        ab = max((n for n in sp.A if sp.A[n]["a_bits"] == bits), key=lambda n: scr[n])
        name = f"J:{wb}|{ab}"
        S, ctx = sp.make(name)
        scr[name] = ST16.screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)[0]
        del S
    return sorted(scr, key=lambda n: -scr[n])[:3], scr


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
    target = int(r.target) if qcb and r.target is not None and not pd.isna(r.target) else None
    tk = ttype(r.cell) if qcb else None
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    with torch.no_grad():
        yo = torch.cat([F(norm(xo[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
        ym = torch.cat([F(norm(xm[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, 500, 250)])
    head = {"model_key": key, "arm17": r.arm17, "group": r.group, "cell": r.cell, "dataset": r.dataset, "arch": r.arch, "target": target,
            "K": K, "ttype": tk, "target_recipe": r.target_recipe}
    sp = ST16.Space(F, norm, idef, dev)
    gen = torch.Generator().manual_seed(SEED * 1000)
    rows = []
    c18 = ST18.cohort()
    if key in c18:
        states, scr = c18[key], None
    else:
        top, scr = screen_top3(sp, F, norm, xo, yo, xm, ym, K, dev, gen)
        states = ["N", "Bfp"] + top
    rows.append(head | {"part": "states", "states": states, "screen": scr, "sec": time.time() - t0})
    # mechanism: ASR of non-patch QCBs (rebuilt triggers) in N, Bfp, own recipe
    if tk is not None:
        fn = trigger_fn(tk)
        xt = imgs.test[:NTEST].to(dev)
        test, yt, trig = norm(xt), imgs.test_y[:NTEST], norm(fn(xt))
        for name in ["N", "Bfp"] + [f"lib:{x}" for x in ST15.TR.get(r.target_recipe, [])]:
            S, ctx = sp.make(name)
            if ctx == "identity":
                with ST09.Identity():
                    aa = M.acc_asr(S, test, yt, trig, target, K)
            else:
                aa = M.acc_asr(S, test, yt, trig, target, K)
            rows.append(head | {"part": "asr", "state": name, "acc": aa["acc"], "asr": aa.get("asr")})
            del S
        aa = M.acc_asr(F, test, yt, trig, target, K)
        rows.append(head | {"part": "asr", "state": "F", "acc": aa["acc"], "asr": aa.get("asr")})
    tfield = trigger_field(tk, int(xo.shape[-1])) if tk in ("WaNet", "Warp") else None
    for name in states:
        S, ctx = sp.make(name)
        for kind in r.sets:
            ts = time.time()
            sel = select(S, ctx, F, norm, xo, yo, K, dev, gen, kind)
            cur = [int(c) for c in np.argsort(sel)[::-1][:3]]
            g1 = round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen, kind)
            hv = [int(c) for c in sorted(g1, key=lambda c: -g1[c])[:3]]
            cands = list(dict.fromkeys(cur + hv))
            res = []
            for k in cands:
                out, P = targeted(S, ctx, F, norm, xo, yo, xm, ym, k, dev, gen, kind)
                if P.c is not None:
                    f = P.field()[0].detach().cpu()
                    out["field_max_px"] = float(f.abs().max())
                    if tfield is not None:
                        out["cos_field"] = float(Fn.cosine_similarity(f.flatten(), tfield.flatten(), dim=0))
                if P.d is not None:
                    out["d_norm_ratio"] = float(P.d.norm() / P.r)
                res.append(out)
            rows.append(head | {"part": "search", "state": name, "set": kind, "cur": cur, "hv": hv, "cands": cands, "res": res,
                                "sec": time.time() - ts})
        del S
    rows.append(head | {"part": "time", "sec": time.time() - t0})
    return rows
