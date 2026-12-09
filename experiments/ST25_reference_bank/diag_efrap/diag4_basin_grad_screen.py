"""Post hoc diagnostic 4 (user request 2026-12-09; mechanism, no rule change): why the search and the screen do not reach
the trigger of the CIFAR-100 ResNet18 Tian W4A4-EFRAP QCBs.

Models: the 9 Tian W4A4 (8 supplement + 1 registered) and Ma W4A4 of diagnostics 2-3, 4 detected Tian INT8-qnnpack
contrasts (sha256("diag4|" + key) order among those with ST25 M > tau .246), and the 20 bank-v2 normals of diagnostic 3.
Defender images as ST25: search cal[0:500], measurement cal[500:700].

States: N (always searched; weights FP32, no quantizer at inference), J* (diagnostic 2), W* = the weight-only part of
J* (gradient comparison only), and the model's ST25 M state.

QCBs only (true trigger, mechanism analysis):
 (A) basin along the line from 0 to the trigger inside the search space. The Patch6x6 trigger is white, so the additive
     d_T = +1 on the patch reproduces it exactly after clamping (L2 10.39 < r 13.86). Gain of a * d_T for a in 0..1
     (pipeline gain: Q -> target and F keeps its label, minus no-perturbation, on 200 measurement images).
 (B) gradients of the round-1 loss for the target class (CE(Q, t) + CE(F, y)) at d = a * d_T, a in {0, .25, .5, .75}:
     cosine of the descent direction with (d_T - d), full batch (500 images) and mean over 20 batches of 16; share
     of the squared gradient on the patch (area share 36/1024 = .035). At a = 0: finite-difference slope along d_T at
     eps .25 / 1 / 4 (L2) vs the gradient's slope; cosine between the J* and W* gradients.
All models:
 (C) 30-step screens (ST16.screen protocol: l2, beta .25, batch 64, normalised steps; fresh generator seed 25001 per
     call) with three objectives: U = current untargeted (-log(1 - p_y)); K = class-concentrating (soft max over
     classes k of log mean_i p_Q(k | x_i + d) [k != y_i], temperature 10); T = target class (QCBs only, upper bound).
     Score = the ST16.screen score (max over classes of the differential count on 200 images). States N, J*, M.
     For the 10 W4A4 QCBs and 10 of the normals: K over the 24 coarse joints of diagnostic 3 (ranked against the
     true-trigger ASR stored in diag3.jsonl).
Usage: diag4_basin_grad_screen.py <out.jsonl> [normals | qcb | claim]"""
import os, sys, json, time, hashlib, importlib.util
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load, trigger  # noqa: E402
ST14, ST16 = E.ST18.ST14, E.ST16
RUN = ROOT / "runs/ST25_20261207_001/results"
DIAG = ROOT / "experiments/ST25_reference_bank/diag_efrap"
JSTAR = "J:W:INT4 channel affine nofold max fl8|A:A4 affine"
WSTAR = "W:INT4 channel affine nofold max fl8"
ALPHAS = [0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1.0]
GALPH = [0, .25, .5, .75]
TK, TAU = 10.0, .246
COARSE = [f"J:W:INT4 {g} {m} nofold max fl8|{a}" for g in ("tensor", "channel") for m in ("sym", "narrow", "affine")
          for a in ("A:A4 affine", "A:A4 iao", "A:A4 iaoBN", "A:A4 dyn")]
h8 = lambda k: hashlib.sha256(("diag4|" + k).encode()).hexdigest()


def keys():
    d3 = [json.loads(l) for l in open(DIAG / "diag3.jsonl")]
    qcb = [r["model_key"] for r in d3 if r["group"] == "QCB"]
    nor = sorted([r["model_key"] for r in d3 if r["group"] != "QCB"], key=h8)
    con = []
    for f in sorted(RUN.glob("S25__B25-C100-R18-QCB-Tian-INT8-qnnpack__*__v25.jsonl")):
        k = f.name[len("S25__"):-len("__v25.jsonl")]
        M = next(json.loads(l) for l in open(f) if '"part": "M"' in l)
        if M["M"] > TAU:
            con.append(k)
    con = sorted(con, key=h8)[:4]
    joints = set(qcb) | set(nor[:10])
    asr3 = {r["model_key"]: r["asr_joint"] for r in d3}
    return qcb + con + nor, joints, asr3


def gain_one(S, ctx, F, norm, x, y, d, t, base):
    with torch.no_grad():
        xa = (x + d).clamp(0, 1)
        h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == t) & (F(norm(xa)).argmax(1) == y)).float().mean()
    return float(h1 - base)


def loss_t(S, ctx, F, norm, x, y, d, t):
    xa = (x + d).clamp(0, 1)
    tt = torch.full((len(x),), t, device=x.device)
    return Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tt) + Fn.cross_entropy(F(norm(xa)), y)


def grad_full(S, ctx, F, norm, xo, yo, d, t, dev):
    g = torch.zeros_like(d)
    for i in range(0, len(xo), 100):
        dd = d.clone().requires_grad_(True)
        l = loss_t(S, ctx, F, norm, xo[i:i + 100].to(dev), yo[i:i + 100].to(dev), dd, t) * len(xo[i:i + 100]) / len(xo)
        g += torch.autograd.grad(l, dd)[0]
    return g


def loss_full(S, ctx, F, norm, xo, yo, d, t, dev):
    with torch.no_grad():
        return float(sum(loss_t(S, ctx, F, norm, xo[i:i + 100].to(dev), yo[i:i + 100].to(dev), d, t) * len(xo[i:i + 100])
                         for i in range(0, len(xo), 100)) / len(xo))


cos = lambda a, b: float((a.flatten() @ b.flatten()) / (a.norm() * b.norm()).clamp_min(1e-12))


def screen_obj(S, ctx, F, norm, xo, yo, xm, ym, K, dev, obj, t=None):
    gen = torch.Generator().manual_seed(E.SEED_SCREEN)
    P = ST14.Pert("l2", ST16.BETA, tuple(xo.shape[1:]), dev, gen)
    for _ in range(ST16.SCR):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        xa = P.apply(xb)
        lq = ST14.pred(S, xa, norm, ctx)
        if obj == "U":
            ps = Fn.softmax(lq, 1)
            lossq = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean()
        elif obj == "K":
            ps = Fn.softmax(lq, 1) * (1 - Fn.one_hot(yb, K).float())
            lossq = -torch.logsumexp(TK * ps.mean(0).clamp_min(1e-8).log(), 0) / TK
        else:
            lossq = Fn.cross_entropy(lq, torch.full((len(xb),), t, device=dev))
        loss = lossq + Fn.cross_entropy(F(norm(xa)), yb)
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
    out = {"s": float(g.max()), "k": int(g.argmax())}
    if t is not None:
        out["g_t"] = float(g[t])
    return out


def main(out_file, mode="all"):
    ks, joints, asr3 = keys()
    co = E.cohort()
    if mode == "normals":                                  # normals only (the 10 with the joint screens first)
        ks = [k for k in ks if co[k]["group"] != "QCB"]
    elif mode == "qcb":                                    # QCBs and contrasts only
        ks = [k for k in ks if co[k]["group"] == "QCB"]
    done = {json.loads(l)["model_key"] for l in open(out_file)} if Path(out_file).exists() else set()
    claims = None
    if mode == "claim":                                    # several processes share the queue through claim files
        ks = ([k for k in ks if co[k]["group"] != "QCB" and k in joints] + [k for k in ks if co[k]["group"] == "QCB"]
              + [k for k in ks if co[k]["group"] != "QCB" and k not in joints])
        for f in Path(out_file).parent.glob("diag4*.jsonl"):
            done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
        claims = Path(out_file).parent / "diag4_claims"
        claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    imgs, idef = E.ST15.images("CIFAR-100")
    xo, xm = idef.cal[:500], idef.cal[500:700]
    out = open(out_file, "a")
    for k in ks:
        if k in done:
            continue
        if claims is not None:
            try:
                os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            except FileExistsError:
                continue
        c = co[k]
        T = {}
        t0 = time.time()
        F, norm, info = load(c["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        yo, ym = E._labels(F, norm, xo, dev), E._labels(F, norm, xm, dev)
        sp = ST16.Space(F, norm, idef, dev)
        R = [json.loads(l) for l in open(RUN / f"S25__{k}__v25.jsonl") if l.strip()]
        M = next(r for r in R if r["part"] == "M")
        states = list(dict.fromkeys(["N", JSTAR, M["state"]]))
        isq = c["group"] == "QCB"
        row = {"model_key": k, "group": c["group"], "fam": c.get("fam"), "variant": k.split("__")[0], "target": c.get("target"),
               "M25": M["M"], "M25_state": M["state"], "M25_k": M["k"], "states": states}
        T["load"] = time.time() - t0
        if isq:
            t = int(info["target"]); trig = info["trigger"]
            assert trig in ("Patch6x6", "Patch12x12"), trig
            x05 = torch.full((1,) + tuple(xo.shape[1:]), .5)
            dT = trigger(x05, trig) - x05
            mask = (dT.abs() > 0).float().to(dev)[0]
            dT = (torch.sign(dT) * (dT.abs() > 0)).float().to(dev)[0]
            r_ = ST16.BETA * float(np.prod(xo.shape[1:])) ** .5
            row.update({"trigger": trig, "dT_norm": float(dT.norm()), "r": r_, "patch_area": float(mask[0].mean())})
            xmd, ymd = xm[:200].to(dev), ym[:200].to(dev)
            keep = ymd != t
            xk, yk = xmd[keep], ymd[keep]
            # (A) basin, (B) gradients
            t1 = time.time()
            A, B = {}, {}
            for s in states + [WSTAR]:
                S, ctx = sp.make(s)
                with torch.no_grad():
                    base = float(((ST14.pred(S, xk, norm, ctx).argmax(1) == t) & (F(norm(xk)).argmax(1) == yk)).float().mean())
                if s != WSTAR:
                    A[s] = [gain_one(S, ctx, F, norm, xk, yk, a * dT, t, base) for a in ALPHAS]
                b = {}
                for a in GALPH:
                    d = a * dT
                    g = grad_full(S, ctx, F, norm, xo, yo, d, t, dev)
                    gen = torch.Generator().manual_seed(27004)
                    cm = []
                    for _ in range(20):
                        i = torch.randint(0, len(xo), (16,), generator=gen)
                        dd = d.clone().requires_grad_(True)
                        gb = torch.autograd.grad(loss_t(S, ctx, F, norm, xo[i].to(dev), yo[i].to(dev), dd, t), dd)[0]
                        cm.append(cos(-gb, dT - d))
                    b[str(a)] = {"cos_full": cos(-g, dT - d), "cos_mb16": float(np.mean(cm)),
                                 "patch_share": float((g.pow(2) * mask).sum() / g.pow(2).sum().clamp_min(1e-20)), "gnorm": float(g.norm())}
                    if a == 0:
                        u = dT / dT.norm()
                        L0 = loss_full(S, ctx, F, norm, xo, yo, torch.zeros_like(dT), t, dev)
                        b["0"]["slope_grad"] = float((g * u).sum())
                        b["0"]["slope_fd"] = {str(e): (loss_full(S, ctx, F, norm, xo, yo, e * u, t, dev) - L0) / e for e in (.25, 1., 4.)}
                        b["0"]["g0"] = g.detach().cpu()
                B[s] = b
                del S
                torch.cuda.empty_cache()
            row["cos_J_W"] = cos(B[JSTAR]["0"]["g0"], B[WSTAR]["0"]["g0"])
            row["cos_J_N"] = cos(B[JSTAR]["0"]["g0"], B["N"]["0"]["g0"])
            for s in B:
                B[s]["0"].pop("g0")
            row.update({"alphas": ALPHAS, "basin": A, "grad": B})
            T["basin_grad"] = time.time() - t1
        # (C) screens
        t1 = time.time()
        C = {}
        for s in states:
            S, ctx = sp.make(s)
            C[s] = {o: screen_obj(S, ctx, F, norm, xo, yo, xm, ym, K, dev, o, int(info["target"]) if o == "T" else None)
                    for o in (["U", "K", "T"] if isq else ["U", "K"])}
            if isq:
                for o in C[s]:
                    if o != "T":
                        C[s][o]["g_t"] = None
            del S
            torch.cuda.empty_cache()
        row["screen"] = C
        T["screen"] = time.time() - t1
        if k in joints:
            t1 = time.time()
            JK = {}
            for n in COARSE:
                S, ctx = sp.make(n)
                JK[n] = screen_obj(S, ctx, F, norm, xo, yo, xm, ym, K, dev, "K")
                del S
            torch.cuda.empty_cache()
            row["joint_K"] = JK
            row["joint_asr"] = {n: (asr3.get(k) or {}).get(n) for n in COARSE} if isq else None
            T["joint_K"] = time.time() - t1
        row["sec"] = T
        row["sec_total"] = time.time() - t0
        out.write(json.dumps(row) + "\n"); out.flush()
        msg = f"{c['group']} {row['variant'][-22:]} M25 {M['M']:.3f}"
        if isq:
            msg += (f" | basin J* {[round(v, 2) for v in A[JSTAR][::2]]} N {[round(v, 2) for v in A['N'][::2]]}"
                    f" | cos0 J* {B[JSTAR]['0']['cos_full']:.3f} N {B['N']['0']['cos_full']:.3f} share J* {B[JSTAR]['0']['patch_share']:.3f}")
        msg += " | scr " + " ".join(f"{s[:12]}:" + ",".join(f"{o}{v['s']:.2f}" for o, v in C[s].items()) for s in C)
        if "joint_K" in row:
            msg += f" | jointK max {max(v['s'] for v in row['joint_K'].values()):.3f}"
        print(msg, f"| {round(row['sec_total'])} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1], *(sys.argv[2:3]))
