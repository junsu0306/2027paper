"""ST27 E3-D (user request 2026-12-09, design models only): does a differential class-concentrating screen fix the cases
where the plain one (K) failed?

K pushed, at every step, the class with the largest batch-mean probability. Early on that is the class the state already
leans to (a sink class in damaged states), and the push then keeps it on top. D chooses the class by its *gain* over the
unperturbed batch instead, Δ_k = m_k(x+d) − m_k(x), m_k = mean over images with y != k of p_S(k | ·), the same baseline
subtraction as the score. At d ≈ 0 every Δ is ~0, so D starts with untargeted (U) steps:
  D1   1 U step, then D for the remaining 29 steps (class re-chosen every step)
  D15  15 U steps, then D for 15 steps
Everything else as E3 (ST16.screen protocol, β .25, same per-state seeds, search cal[0:500], measurement cal[500:1000],
per-class hit counts). Models: the E3 models finished at launch (keys file), the K-failure cases first.
Usage: e3d_diffk.py <keys.json> <out.jsonl>   (claim mode through <out dir>/claims/)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
spec = importlib.util.spec_from_file_location("e3", ROOT / "experiments/ST27_final_pipeline/e3_screen_recall.py")
E3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E3)
E, ST14, ST16, load = E3.E, E3.ST14, E3.ST16, E3.load


def screen_d(S, ctx, F, norm, xo, yo, xm, ym, K, dev, seed, n_u):
    gen = torch.Generator().manual_seed(seed)
    P = ST14.Pert("l2", ST16.BETA, tuple(xo.shape[1:]), dev, gen)
    for step in range(ST16.SCR):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        xa = P.apply(xb)
        ps = Fn.softmax(ST14.pred(S, xa, norm, ctx), 1)
        if step < n_u:
            lq = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean()
        else:
            mask = 1 - Fn.one_hot(yb, K).float()
            den = mask.sum(0).clamp_min(1)
            mk = (ps * mask).sum(0) / den
            with torch.no_grad():
                m0 = (Fn.softmax(ST14.pred(S, xb, norm, ctx), 1) * mask).sum(0) / den
            k = int((mk.detach() - m0).argmax())
            lq = -torch.log(mk[k].clamp_min(1e-8))
        loss = lq + Fn.cross_entropy(F(norm(xa)), yb)
        P.step(torch.autograd.grad(loss, P.params()))
    with torch.no_grad():
        a = torch.cat([ST14.pred(S, P.apply(xm[j:j + 250].to(dev)), norm, ctx).argmax(1) for j in range(0, len(xm), 250)])
        f = torch.cat([F(norm(P.apply(xm[j:j + 250].to(dev)))).argmax(1) for j in range(0, len(xm), 250)])
        y = ym.to(dev)
        return {tag: torch.bincount(a[:n][(f[:n] == y[:n]) & (a[:n] != y[:n])], minlength=K).tolist()
                for n, tag in ((200, "hit_200"), (len(xm), "hit_all"))}


def main(keys_file, out_file):
    out_file = Path(out_file)
    keys = json.loads(Path(keys_file).read_text())
    co = E.cohort()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        c = co[k]
        t0 = time.time()
        F, norm, info = load(c["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E.ST15.images(c["dataset"])
        xo, xm = idef.cal[:500], idef.cal[500:1000]
        yo, ym = E._labels(F, norm, xo, dev), E._labels(F, norm, xm, dev)
        sp = ST16.Space(F, norm, idef, dev)
        res = {}
        for s in list(sp.W) + list(sp.A) + ["N", "Bfp"]:
            S, ctx = sp.make(s)
            sd = E3.seed_of(k, s)
            res[s] = {"D1": screen_d(S, ctx, F, norm, xo, yo, xm, ym, K, dev, sd, 1),
                      "D15": screen_d(S, ctx, F, norm, xo, yo, xm, ym, K, dev, sd, 15)}
            del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "target": int(info["target"]), "K": K, "screen": res, "sec": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:60], K, f"{round(row['sec'])} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
