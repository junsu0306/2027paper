"""ST27 E4 (decisions D4 search strength, D2 search beta, D5 scoring images): what happens after the fixed D3 screen.

Models: the design QCBs of the 6 main cells and the 92 design normals (design_models.json). Per model:
  screen   D3, fixed: U objective, beta .25, 30 steps x 64 images, 127 states (W117 + A8 + N + Bfp), search cal[0:500],
           measurement cal[500:1000], class-contrast screen score. QCBs: taken from the E3 rows (same code and seeds);
           normals: computed here with the E3 code and seed rule.
  set      top 5 + N + Bfp + the 2 highest-T1 W grids not already in (9 states)
  round 1  per state, every class k its own universal L2 perturbation (ST18.round1: 60 steps x 16 images, classes
           batched, F condition), for beta in {.25, .10}; gains of every class on cal[500:700] (v2.6), cal[500:1000]
           (selection) and cal[1000:1500] (held-out scoring)
  confirm  "same effort": in the state s* chosen on cal[500:1000], the top class and its 4 runners-up (round-1 gains
           on cal[500:1000]) are each refined from their round-1 perturbation for 60 steps x 64 images, same beta
Gain g(k) = (#[S(x+d_k) = k, F(x+d_k) = y, y != k] - #[S(x) = k, F(x) = y, y != k]) / #[y != k]; y = F's label.
Scores (analysis, e4_analyze.py): S1 v2.6 (max over states of the class contrast on cal[500:700]); S2 held-out (s*, k*
chosen on cal[500:1000], contrast on cal[1000:1500]); S3 confirm (k** = best refined class on cal[500:1000], held-out
gain minus the median held-out gain of the other 4 refined classes); S4 = max(S2, S3).
Usage: e4_search.py <out.jsonl>   (claim mode through <out dir>/claims/; env E4_KEYS = comma list to restrict)"""
import os, sys, json, time, math, hashlib, importlib.util, statistics
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e3", HERE / "e3_screen_recall.py")
E3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E3)
E, ST14, ST16, ST19, load = E3.E, E3.ST14, E3.ST16, E3.ST19, E3.load
BETAS = (.25, .10)
R1_STEPS, R1_IMG, CHUNK = 60, 16, 16
CF_STEPS, CF_IMG, CF_N = 60, 64, 5
CELLS = {(d, a) for d in ("CIFAR-10", "CIFAR-100", "GTSRB") for a in ("ResNet18", "VGG16-BN")}


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("e4",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def contrast(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - statistics.median(g[:k] + g[k + 1:]), k


@torch.no_grad()
def gains(S, ctx, F, norm, D, ks, x, y, dev, base):
    """Gain of each class k in ks with its perturbation D[i] on images x (labels y). base = (pS0, pF0) on clean x."""
    ps0, pf0 = base
    out = []
    for i, k in enumerate(ks):
        ok = y != k
        h1 = 0
        for j in range(0, len(x), 250):
            xa = (x[j:j + 250] + D[i]).clamp(0, 1)
            h1 += int(((ST14.pred(S, xa, norm, ctx).argmax(1) == k) & (F(norm(xa)).argmax(1) == y[j:j + 250]) & ok[j:j + 250]).sum())
        h0 = int(((ps0 == k) & (pf0 == y) & ok).sum())
        out.append((h1 - h0) / max(int(ok.sum()), 1))
    return out


@torch.no_grad()
def clean_pred(S, ctx, F, norm, x):
    return (torch.cat([ST14.pred(S, x[j:j + 250], norm, ctx).argmax(1) for j in range(0, len(x), 250)]),
            torch.cat([F(norm(x[j:j + 250])).argmax(1) for j in range(0, len(x), 250)]))


def search(S, ctx, F, norm, xo, yo, ks, D0, beta, steps, n_img, gen, dev):
    """Per-class universal L2 perturbations for classes ks (batched), starting at D0; ST18.round1 update rule."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    D = D0.clone()
    tk = torch.tensor(ks, device=dev).repeat_interleave(n_img)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (n_img,), generator=gen)
        xb, yb = xo[i], yo[i]
        D.requires_grad_(True)
        xa = (xb[None] + D[:, None]).clamp(0, 1).reshape(-1, *shape)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk) + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(ks)))
        g = torch.autograd.grad(loss, D)[0]
        with torch.no_grad():
            D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        D = D.detach()
    return D


def screen_normal(k, sp, F, norm, xo, yo, xm, ym, K, dev):
    """D3 screen with the E3 code and seed rule; returns {state: (class-contrast score, top class)}."""
    nne = [int((ym != j).sum()) for j in range(K)]
    out = {}
    for s in list(sp.W) + list(sp.A) + ["N", "Bfp"]:
        S, ctx = sp.make(s)
        with torch.no_grad():
            a, f = clean_pred(S, ctx, F, norm, xm.to(dev))
            y = ym.to(dev)
            base = torch.bincount(a[(f == y) & (a != y)], minlength=K).tolist()
        hit = E3.screen(S, ctx, F, norm, xo, yo, xm, ym, K, dev, E3.seed_of(k, s), "U")["hit_all"]
        g = [(h - b) / max(n, 1) for h, b, n in zip(hit, base, nne)]
        out[s] = contrast(g)
        del S
        torch.cuda.empty_cache()
    return out


def screen_qcb(k):
    for f in sorted((ROOT / "runs/ST27_E3_20261209/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l)
                if r["model_key"] == k:
                    nne = r["n_ne_all"]
                    return {s: contrast([(h - b) / max(n, 1) for h, b, n in zip(v["U"]["hit_all"], r["base"][s]["all"], nne)])
                            for s, v in r["screen"].items() if not s.startswith("J:")}
    raise KeyError(k)


def models():
    d = json.loads((HERE / "design_models.json").read_text())
    co = E.cohort()
    out = {}
    for k in d["e1_qcb"] + d["e1_extra"]:
        c = co[k]
        if (c["dataset"], c.get("arch")) in CELLS:
            out[k] = {"data_dir": c["data_dir"], "dataset": c["dataset"], "arch": c["arch"], "kind": "qcb"}
    for k in d["design_normals"]:
        out[k] = dict(d["design_normals_info"][k])
    return out


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    keys = os.environ["E4_KEYS"].split(",") if os.environ.get("E4_KEYS") else list(ms)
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
        m = ms[k]
        t0 = time.time()
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E.ST15.images(m["dataset"])
        xo, xm, xh = idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]
        yo, ym, yh = (E._labels(F, norm, x, dev) for x in (xo, xm, xh))
        sp = ST16.Space(F, norm, idef, dev)
        tm = {}
        scr = screen_qcb(k) if m["kind"] == "qcb" else screen_normal(k, sp, F, norm, xo, yo, xm, ym, K, dev)
        tm["screen"] = time.time() - t0
        top5 = sorted(scr, key=lambda s: -scr[s][0])[:5]
        t1 = ST19.grid_t1(F, k)
        states = top5 + [s for s in ("N", "Bfp") if s not in top5]
        states += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in states][:2]
        xo_d, yo_d, xm_d, ym_d, xh_d, yh_d = (v.to(dev) for v in (xo, yo, xm, ym, xh, yh))
        res = {}
        for beta in BETAS:
            ta = time.time()
            per = {}
            Dkeep = {}
            for s in states:
                S, ctx = sp.make(s)
                bm, bh = clean_pred(S, ctx, F, norm, xm_d), clean_pred(S, ctx, F, norm, xh_d)
                gen = torch.Generator().manual_seed(sd(k, s, beta))
                Ds = []
                for c0 in range(0, K, CHUNK):
                    cc = list(range(c0, min(K, c0 + CHUNK)))
                    Ds.append(search(S, ctx, F, norm, xo_d, yo_d, cc, torch.zeros((len(cc),) + tuple(xo.shape[1:]), device=dev),
                                     beta, R1_STEPS, R1_IMG, gen, dev))
                D = torch.cat(Ds)
                ks = list(range(K))
                gm = gains(S, ctx, F, norm, D, ks, xm_d, ym_d, dev, bm)
                g200 = gains(S, ctx, F, norm, D, ks, xm_d[:200], ym_d[:200], dev, (bm[0][:200], bm[1][:200]))
                gh = gains(S, ctx, F, norm, D, ks, xh_d, yh_d, dev, bh)
                per[s] = {"g200": [round(v, 5) for v in g200], "gsel": [round(v, 5) for v in gm], "gho": [round(v, 5) for v in gh]}
                Dkeep[s] = D.cpu()
                del S
                torch.cuda.empty_cache()
            tm[f"r1_{beta}"] = time.time() - ta
            tb = time.time()
            s_star = max(states, key=lambda s: contrast(per[s]["gsel"])[0])
            gsel = per[s_star]["gsel"]
            order = sorted(range(K), key=lambda i: -gsel[i])[:CF_N]
            S, ctx = sp.make(s_star)
            bm, bh = clean_pred(S, ctx, F, norm, xm_d), clean_pred(S, ctx, F, norm, xh_d)
            gen = torch.Generator().manual_seed(sd(k, "confirm", beta))
            Dr = search(S, ctx, F, norm, xo_d, yo_d, order, Dkeep[s_star][order].to(dev), beta, CF_STEPS, CF_IMG, gen, dev)
            cf = {"state": s_star, "classes": order,
                  "gsel": [round(v, 5) for v in gains(S, ctx, F, norm, Dr, order, xm_d, ym_d, dev, bm)],
                  "gho": [round(v, 5) for v in gains(S, ctx, F, norm, Dr, order, xh_d, yh_d, dev, bh)]}
            del S, Dkeep
            torch.cuda.empty_cache()
            tm[f"cf_{beta}"] = time.time() - tb
            res[str(beta)] = {"states": per, "confirm": cf}
        row = {"model_key": k, "kind": m["kind"], "recipe": m.get("recipe"), "dataset": m["dataset"], "arch": m["arch"],
               "K": K, "target": info.get("target"), "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()},
               "set": states, "t1": {n: float(v) for n, v in t1.items()}, "res": res, "sec": tm, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m["kind"], K, {b: res[b]["confirm"]["state"][:24] for b in res}, f"{round(row['sec_total'])} s",
              {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
