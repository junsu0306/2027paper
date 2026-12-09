"""ST27 E3 (decision D3): does the screen put a switching state near the top?

For the 82 E1 design QCBs (E1 gives the ground truth: states with true-trigger ASR >= .5), every v2.7 candidate state
(D1: W 117 + A 8 + N + Bfp = 127), plus the 48 representative joints of E1 (D1 reopen check), is screened with two objectives at beta .25 (ST16.screen protocol otherwise: L2 budget,
30 steps, 64 images per step, start 1e-3 noise, normalised steps; the same generator seed for both objectives of a state):
  U  current untargeted: -log(1 - p_S(y | x+d)) + CE(F(x+d), y)
  K  class-concentrating, no temperature: -log max_k mean_{x: y(x) != k} p_S(k | x+d) + CE(F(x+d), y)
     (the max is re-chosen at every step)
Search images cal[0:500]; measurement images cal[500:1000]. Per state and objective we keep integer counts per class, so that
any score variant can be recomputed: hits with the perturbation and without, of "S says k, F keeps y" (S != y for the
ST16 count), on the first 200 and on all 500 measurement images, and the number of images with y != k.
The T1 values of the W grids (ST19.grid_t1, data-free) are recorded too. Labels y are F's predictions.
Usage: e3_screen_recall.py <out.jsonl>   (claim mode through <out dir>/claims/)"""
import os, sys, json, time, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load  # noqa: E402
ST14, ST16, ST19 = E.ST18.ST14, E.ST16, E.ST19


def seed_of(k, s):
    return int(hashlib.sha256(f"e3|{k}|{s}".encode()).hexdigest(), 16) % (1 << 62)


def screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, seed, obj):
    gen = torch.Generator().manual_seed(seed)
    P = ST14.Pert("l2", ST16.BETA, tuple(xo.shape[1:]), dev, gen)
    for _ in range(ST16.SCR):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        xa = P.apply(xb)
        ps = Fn.softmax(ST14.pred(S, xa, norm, ctx), 1)
        if obj == "U":
            lq = -torch.log((1 - ps.gather(1, yb[:, None])[:, 0]).clamp_min(1e-6)).mean()
        else:
            mask = 1 - Fn.one_hot(yb, K).float()
            mk = (ps * mask).sum(0) / mask.sum(0).clamp_min(1)
            lq = -torch.log(mk[int(mk.detach().argmax())].clamp_min(1e-8))
        loss = lq + Fn.cross_entropy(F(norm(xa)), yb)
        P.step(torch.autograd.grad(loss, P.params()))
    out = {}
    with torch.no_grad():
        ps1, pf1 = [], []
        for j in range(0, len(xm), 250):
            xb = xm[j:j + 250].to(dev)
            xa = P.apply(xb)
            ps1.append(ST14.pred(S, xa, norm, ctx).argmax(1)); pf1.append(F(norm(xa)).argmax(1))
        ps1, pf1 = torch.cat(ps1), torch.cat(pf1)
        y = ym.to(dev)
        for n_img, tag in ((200, "200"), (len(xm), "all")):
            a = ps1[:n_img]; f = pf1[:n_img]; yy = y[:n_img]
            ok = (f == yy) & (a != yy)
            out[f"hit_{tag}"] = torch.bincount(a[ok], minlength=K).tolist()
    return out


def main(out_file):
    out_file = Path(out_file)
    d = json.loads((HERE / "design_models.json").read_text())
    keys = d["e1_qcb"] + d["e1_extra"]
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
        states = list(sp.W) + list(sp.A) + ["N", "Bfp"]
        a_of = {b: [n for n in sp.A if sp.A[n]["a_bits"] == b] for b in (4, 8)}
        states += [f"J:W:INT{b} {g} {m} nofold max {e}|{a}" for b, e in ((4, "fl8"), (8, "all"))
                   for g in ("tensor", "channel") for m in ("sym", "narrow", "affine") for a in a_of[b]]   # D1 reopen check (Jrep 48)
        res, base = {}, {}
        for s in states:
            S, ctx = sp.make(s)
            with torch.no_grad():
                a = torch.cat([ST14.pred(S, xm[j:j + 250].to(dev), norm, ctx).argmax(1) for j in range(0, len(xm), 250)])
                f = torch.cat([F(norm(xm[j:j + 250].to(dev))).argmax(1) for j in range(0, len(xm), 250)])
                y = ym.to(dev)
                base[s] = {tag: torch.bincount(a[:n][(f[:n] == y[:n]) & (a[:n] != y[:n])], minlength=K).tolist()
                           for n, tag in ((200, "200"), (len(xm), "all"))}
            sd = seed_of(k, s)
            res[s] = {o: screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, sd, o) for o in os.environ.get("E3_OBJS", "U,K").split(",")}
            del S
            torch.cuda.empty_cache()
        t1 = ST19.grid_t1(F, k)
        row = {"model_key": k, "dataset": c["dataset"], "arch": c.get("arch"), "target": int(info["target"]), "K": K,
               "n_ne_200": [int((ym[:200] != j).sum()) for j in range(K)], "n_ne_all": [int((ym != j).sum()) for j in range(K)],
               "base": base, "screen": res, "t1": {n: float(v) for n, v in t1.items()}, "sec": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:60], K, f"{round(row['sec'])} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
