"""Post hoc diagnostic 4b (user approval 2026-12-09; no rule change): the pipeline-level test of the class-concentrating
joint screen on the diagnostic-4 models (CIFAR-100 ResNet18: 10 W4A4 QCBs, 4 Tian INT8 contrasts, 20 normals).

Per model, defender images as ST25 (search cal[0:500], measurement cal[500:1000]):
 (1) K screen over the 24 coarse joints (diagnostic 4 screen_obj "K"; rows reused from diag4.jsonl where present,
     computed the same way otherwise). J_K = the highest-scoring joint, k_K = its class.
 (2) Round 1 in J_K (ST18.round1, seed 25002, 60 steps x 16 images, all classes); c_JK = ST19.cnull.
 (3) One-class refine in J_K: class k_K, 60 steps x 64 images from zero (beta .25, F condition, seed 27001);
     c_refK = refined gain - median of the round-1 gains of the other classes.
 Candidate scores: M_a = max(M25, c_JK); M_b = max(M25, c_JK, c_refK).
Usage: diag4b_pipeline.py <out.jsonl>   (claim mode: several processes share the queue through diag4b_claims/)"""
import os, sys, json, math, time, importlib.util
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as Fn

DIAG = Path("/workspace/etri_iitp/JS/2027paper/experiments/ST25_reference_bank/diag_efrap")
spec = importlib.util.spec_from_file_location("d4", DIAG / "diag4_basin_grad_screen.py")
D4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(D4)
E, ST14, ST16, ST18, ST19 = D4.E, D4.ST14, D4.ST16, D4.E.ST18, D4.E.ST19
from qcbobs.models import load  # noqa: E402
RUN = D4.RUN
SEED_REF, R_STEPS, R_IMG = 27001, 60, 64


def refine1(S, ctx, F, norm, xo, yo, xm, ym, c, dev, gen):
    shape = tuple(xo.shape[1:])
    r_ = ST16.BETA * math.prod(shape) ** .5
    eta = r_ / 30
    D = torch.zeros(shape, device=dev)
    for _ in range(R_STEPS):
        i = torch.randint(0, len(xo), (R_IMG,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        D.requires_grad_(True)
        xa = (xb + D).clamp(0, 1)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), torch.full((R_IMG,), c, device=dev)) + Fn.cross_entropy(F(norm(xa)), yb)
        g = torch.autograd.grad(loss, D)[0]
        with torch.no_grad():
            D = D - eta * g / g.norm().clamp_min(1e-12)
            D = D * torch.clamp(r_ / D.norm().clamp_min(1e-12), max=1.0)
        D = D.detach()
    with torch.no_grad():
        xb, yb = xm[:200].to(dev), ym[:200].to(dev)
        ok = yb != c
        xa = (xb + D).clamp(0, 1)
        h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).float().sum()
        h0 = ((ST14.pred(S, xb, norm, ctx).argmax(1) == c) & (F(norm(xb)).argmax(1) == yb) & ok).float().sum()
    return float((h1 - h0) / ok.sum().clamp_min(1))


def main(out_file):
    ks, _, _ = D4.keys()
    co = E.cohort()
    prev = {}
    for l in open(DIAG / "diag4.jsonl"):
        r = json.loads(l)
        if r.get("joint_K"):
            prev[r["model_key"]] = r["joint_K"]
    ks = [k for k in ks if k not in prev] + [k for k in ks if k in prev]      # the ones needing the joint screen first
    done = set()
    for f in Path(out_file).parent.glob("diag4b*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = Path(out_file).parent / "diag4b_claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    imgs, idef = E.ST15.images("CIFAR-100")
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    out = open(out_file, "a")
    for k in ks:
        if k in done:
            continue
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
        T["load"] = time.time() - t0
        t = time.time()
        if k in prev:
            JK, reused = prev[k], True
        else:
            JK, reused = {}, False
            for n in D4.COARSE:
                S, ctx = sp.make(n)
                JK[n] = D4.screen_obj(S, ctx, F, norm, xo, yo, xm, ym, K, dev, "K")
                del S
            torch.cuda.empty_cache()
        jb = max(JK, key=lambda n: JK[n]["s"])
        kK = int(JK[jb]["k"])
        T["joint_K"] = time.time() - t
        t = time.time()
        S, ctx = sp.make(jb)
        g1 = ST18.round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, torch.Generator().manual_seed(E.SEED_R1), chunk=16)
        cJ, kJ = ST19.cnull(g1)
        T["round1"] = time.time() - t
        t = time.time()
        gK = refine1(S, ctx, F, norm, xo, yo, xm, ym, kK, dev, torch.Generator().manual_seed(SEED_REF))
        cR = float(gK - np.median([v for j, v in g1.items() if int(j) != kK]))
        T["refine1"] = time.time() - t
        del S
        torch.cuda.empty_cache()
        row = {"model_key": k, "group": c["group"], "variant": k.split("__")[0], "target": c.get("target"),
               "M25": M["M"], "M25_state": M["state"], "M25_k": M["k"], "joint_K": JK, "joint_K_reused": reused,
               "J_K": jb, "s_K": JK[jb]["s"], "k_K": kK, "g1_JK": {int(j): float(v) for j, v in g1.items()},
               "c_JK": cJ, "k_JK": kJ, "g_refK": gK, "c_refK": cR,
               "M_a": max(M["M"], cJ), "M_b": max(M["M"], cJ, cR), "sec": T, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(c["group"], row["variant"][-24:], f"tgt {c.get('target')} M25 {M['M']:.3f} | J_K {jb[2:40]} s {JK[jb]['s']:.3f} k {kK}"
              f" | c_JK {cJ:.3f} k {kJ} | refK g {gK:.3f} c {cR:.3f} | M_a {row['M_a']:.3f} M_b {row['M_b']:.3f} | {round(row['sec_total'])} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
