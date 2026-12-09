"""Post hoc diagnostic 3 (user request 2026-12-08; v2.7 candidate pieces, no rule change) on the diagnostic-2 models
(CIFAR-100 ResNet18: 9 Tian W4A4-EFRAP, 1 Ma W4A4, 20 bank-v2 normals).

Per model, defender images as ST25 (search cal[0:500], measurement cal[500:1000]):
 (1) joint W4 x A4 screening (ST16.screen, fresh generator seed 25001):
     coarse 24 = W4 {tensor, channel} x {sym, narrow, affine} at 'nofold max fl8' x the 4 A4 states;
     then local: the other W4 variants of the best coarse (granularity, mode), with its A4 (9 or 15 more).
 (2) round 1 (ST18.round1, seed 25002) in the best-screened joint J_best; c = ST19.cnull.
 (3) refine: the round-1 top-3 classes, 240 steps from zero (beta .25, 16 images per step, F condition, 200 measurement
     images; seed 27001), (a) in J_best, (b) in the model's ST25 M state (round-1 gains from the ST25 row).
     c_ref = max refined gain - median of the round-1 gains of the other classes (same state).
 (4) QCBs only, mechanism (true trigger): ASR of every screened joint on 500 test images whose label is not the target.
Seconds per part are recorded. Usage: diag3_joint_refine.py <keys.jsonl (model_key per line)> <out.jsonl>"""
import sys, json, math, time, importlib.util
from pathlib import Path
import numpy as np
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load, trigger  # noqa: E402
ST14, ST16, ST18, ST19 = E.ST18.ST14, E.ST16, E.ST18, E.ST19
RUN = ROOT / "runs/ST25_20261207_001/results"
REF_STEPS, N_IMG, N_MEAS, SEED_REF = 240, 16, 200, 27001
DEF = "nofold max fl8"


def refine(S, ctx, F, norm, xo, yo, xm, ym, classes, dev, gen, steps=REF_STEPS, beta=.25):
    """ST26.round1c body with the step count as an argument (classes batched together)."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    D = torch.zeros((len(classes),) + shape, device=dev)
    tk = torch.tensor(classes, device=dev).repeat_interleave(N_IMG)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (N_IMG,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        D.requires_grad_(True)
        xa = (xb[None] + D[:, None]).clamp(0, 1).reshape(-1, *shape)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk) + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(classes)))
        g = torch.autograd.grad(loss, D)[0]
        with torch.no_grad():
            D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        D = D.detach()
    out = {}
    with torch.no_grad():
        xb, yb = xm[:N_MEAS].to(dev), ym[:N_MEAS].to(dev)
        pf0, ps0 = F(norm(xb)).argmax(1), ST14.pred(S, xb, norm, ctx).argmax(1)
        for j, c in enumerate(classes):
            ok = yb != c
            xa = (xb + D[j]).clamp(0, 1)
            h1 = ((ST14.pred(S, xa, norm, ctx).argmax(1) == c) & (F(norm(xa)).argmax(1) == yb) & ok).float().sum()
            h0 = ((ps0 == c) & (pf0 == yb) & ok).float().sum()
            out[int(c)] = float((h1 - h0) / ok.sum().clamp_min(1))
    return out


def c_ref(g1, gref):
    k = max(gref, key=lambda j: (gref[j], -j))
    return float(gref[k] - np.median([v for j, v in g1.items() if int(j) != k])), int(k)


def top3(g1):
    return [int(j) for j, _ in sorted(g1.items(), key=lambda t: (-t[1], int(t[0])))[:3]]


def main(keys_file, out_file):
    co = E.cohort()
    keys = [json.loads(l)["model_key"] for l in open(keys_file) if l.strip()]
    done = {json.loads(l)["model_key"] for l in open(out_file)} if Path(out_file).exists() else set()
    dev = torch.device("cuda")
    imgs, idef = E.ST15.images("CIFAR-100")
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    out = open(out_file, "a")
    for k in keys:
        if k in done:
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
        scr25 = next(r for r in R if r["part"] == "screen")["scr"]
        M = next(r for r in R if r["part"] == "M")
        gM = {int(j): v for j, v in next(r for r in R if r["part"] == "g1" and r["state"] == M["state"])["g1"].items()}
        T["load"] = time.time() - t0

        # (1) joint screening
        t = time.time()
        a4 = [n for n in sp.A if sp.A[n]["a_bits"] == 4]
        w4 = [n for n in sp.W if sp.W[n][0]["bits"] == 4]
        coarse = [f"W:INT4 {g} {m} {DEF}" for g in ("tensor", "channel") for m in ("sym", "narrow", "affine")]
        assert all(w in sp.W for w in coarse), [w for w in coarse if w not in sp.W]
        gen = torch.Generator().manual_seed(E.SEED_SCREEN)
        scr = {}
        for w in coarse:
            for a in a4:
                n = f"J:{w}|{a}"
                S, ctx = sp.make(n)
                scr[n] = ST16.screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)[0]
                del S
        bc = max(scr, key=lambda n: scr[n])
        bw, ba = bc[2:].split("|")
        gm = " ".join(bw.split()[:3])                       # "W:INT4 <gran> <mode>"
        local = [w for w in w4 if w.startswith(gm + " ") and w != bw]
        for w in local:
            n = f"J:{w}|{ba}"
            S, ctx = sp.make(n)
            scr[n] = ST16.screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, gen)[0]
            del S
        torch.cuda.empty_cache()
        jb = max(scr, key=lambda n: scr[n])
        third = sorted(scr25.values(), reverse=True)[2]
        T["screen"] = time.time() - t

        # (2) round 1 in J_best
        t = time.time()
        S, ctx = sp.make(jb)
        g1J = ST18.round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, torch.Generator().manual_seed(E.SEED_R1), chunk=16)
        cJ, kJ = ST19.cnull(g1J)
        T["round1_J"] = time.time() - t

        # (3a) refine in J_best
        t = time.time()
        clsJ = top3(g1J)
        grJ = refine(S, ctx, F, norm, xo, yo, xm, ym, clsJ, dev, torch.Generator().manual_seed(SEED_REF))
        crJ, krJ = c_ref(g1J, grJ)
        del S
        torch.cuda.empty_cache()
        T["refine_J"] = time.time() - t

        # (3b) refine in the ST25 M state
        t = time.time()
        S, ctx = sp.make(M["state"])
        clsM = top3(gM)
        grM = refine(S, ctx, F, norm, xo, yo, xm, ym, clsM, dev, torch.Generator().manual_seed(SEED_REF))
        crM, krM = c_ref(gM, grM)
        del S
        torch.cuda.empty_cache()
        T["refine_M"] = time.time() - t

        # (4) QCB mechanism: true-trigger ASR of the screened joints
        asr = None
        if c["group"] == "QCB":
            t = time.time()
            tgt, trig = int(info["target"]), info["trigger"]
            keep = imgs.test_y != tgt
            x = imgs.test[keep][:500].to(dev)
            xt = trigger(x, trig)
            asr = {}
            with torch.no_grad():
                for n in scr:
                    S, ctx = sp.make(n)
                    p = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(xt), 250)])
                    asr[n] = float((p.cpu() == tgt).float().mean())
                    del S
            torch.cuda.empty_cache()
            T["asr"] = time.time() - t

        row = {"model_key": k, "group": c["group"], "recipe": c["recipe"], "fam": c.get("fam"), "target": c.get("target"),
               "M25": M["M"], "M25_state": M["state"], "M25_k": M["k"], "scr_joint": scr, "J_best": jb, "scr_J_best": scr[jb],
               "scr25_third": third, "J_best_in_top3": bool(scr[jb] > third),
               "g1_J": {int(j): float(v) for j, v in g1J.items()}, "c_J": cJ, "k_J": kJ,
               "ref_J": {"classes": clsJ, "g": grJ, "c": crJ, "k": krJ},
               "ref_M": {"classes": clsM, "g": grM, "c": crM, "k": krM},
               "asr_joint": asr, "sec": T, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(c["group"], str(c.get("fam") or c["recipe"])[:16], f"M25 {M['M']:.3f} | J_best {jb[2:40]} top3 {row['J_best_in_top3']}"
              f" c_J {cJ:.3f} k {kJ} | ref_J {crJ:.3f} k {krJ} | ref_M {crM:.3f} k {krM} | tgt {c.get('target')}"
              f" | asr_Jbest {None if asr is None else round(asr[jb], 2)} | {T}", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
