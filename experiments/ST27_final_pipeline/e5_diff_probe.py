"""ST27 E5 (pilot; user 2026-12-09: apply "F keeps its answer, the deployment state does not" beyond input search):
paired-dropout differential and latent (feature-space) differential search, against the input search, in the same states.

Models: a pilot subset of the design models (prediction_E5.md): 8 QCBs that the input screen did not make searchable in
E3 (main cells), 12 searchable QCBs (2 per main cell), and 30 design normals (per main cell PlainCE 3, QAT 1, control 1).
States: the D3 set (top 5 + N + Bfp + 2 T1 grids), built as in E4.
Arms (every class k, F condition everywhere: the same perturbation / mask goes into F and S, and F must keep its label):
  IN    input round 1 as E4 (60 steps x 16 images, beta .25), all states of the set
  L2/L3 latent round 1: a universal feature perturbation v_k added to the output of ResNet18 layer2 / layer3 (VGG16-BN
        features.13 / features.23, the pools after blocks 2 and 3), L2 budget .25 * sqrt(numel) * RMS of F's clean
        feature there, 60 steps x 16 images, same update rule; states: screen top 3 + N + Bfp
  DROP  paired dropout: p = .2 on the inputs of every Conv2d / Linear except the first conv, T = 8 passes, the same
        masks in F and S; all states of the set
Per arm, state and class: the gain on cal[500:1000] (selection) and cal[1000:1500] (held-out).
Usage: e5_diff_probe.py <out.jsonl>   (claim mode; env E5_KEYS = comma list)"""
import os, sys, json, time, math, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn as nn
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e4", HERE / "e4_search.py")
E4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E4)
E, ST14, ST16, ST19, load = E4.E, E4.ST14, E4.ST16, E4.ST19, E4.load
BETA, STEPS, NIMG, CHUNK = .25, 60, 16, 16
LAYERS = {"ResNet18": {"L2": "layer2", "L3": "layer3"}, "VGG16-BN": {"L2": "features.13", "L3": "features.23"}}
P_DROP, T_DROP = .2, 8


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("e5",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


class Add:
    """Forward hook adding self.v (broadcast over the batch, or one row per sample) to a module's output."""
    def __init__(self):
        self.v = None

    def __call__(self, mod, inp, out):
        return out if self.v is None else out + self.v


class Drop:
    """Forward pre-hook: inverted dropout on a module input with a mask drawn from a seed (identical in F and S)."""
    def __init__(self, idx):
        self.idx, self.seed = idx, None

    def __call__(self, mod, inp):
        if self.seed is None:
            return None
        x = inp[0]
        g = torch.Generator(device=x.device).manual_seed(self.seed * 1009 + self.idx)
        m = (torch.rand(x.shape, generator=g, device=x.device) >= P_DROP).to(x.dtype) / (1 - P_DROP)
        return (x * m,) + tuple(inp[1:])


def hook_layer(model, name):
    h = Add()
    handle = dict(model.named_modules())[name].register_forward_hook(h)
    return h, handle


def drop_hooks(model):
    """Masks are keyed by module name, so F and S (same names) get identical masks."""
    mods = [(n, m) for n, m in model.named_modules() if isinstance(m, (nn.Conv2d, nn.Linear))][1:]
    hs = [Drop(int(hashlib.sha256(n.encode()).hexdigest(), 16) % 100003) for n, _ in mods]
    handles = [m.register_forward_pre_hook(h) for (_, m), h in zip(mods, hs)]
    return hs, handles


@torch.no_grad()
def feat_rms(F, norm, name, x):
    store = []
    hd = dict(F.named_modules())[name].register_forward_hook(lambda m, i, o: store.append(o.detach()))
    F(norm(x[:250])); F(norm(x[250:500]))
    hd.remove()
    f = torch.cat(store)
    return float(f.pow(2).mean().sqrt()), tuple(f.shape[1:])


def latent_search(S, ctx, F, norm, hS, hF, xo, yo, ks, shape, r_, gen, dev):
    eta = r_ / 30
    V = torch.zeros((len(ks),) + shape, device=dev)
    tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
    for _ in range(STEPS):
        i = torch.randint(0, len(xo), (NIMG,), generator=gen)
        xb, yb = xo[i], yo[i]
        V.requires_grad_(True)
        vv = V.repeat_interleave(NIMG, 0)
        hS.v = hF.v = vv
        xa = xb.repeat(len(ks), 1, 1, 1)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk) + Fn.cross_entropy(F(norm(xa)), yb.repeat(len(ks)))
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    hS.v = hF.v = None
    return V


@torch.no_grad()
def latent_gains(S, ctx, F, norm, hS, hF, V, ks, x, y, base):
    ps0, pf0 = base
    out = []
    for i, k in enumerate(ks):
        hS.v = hF.v = V[i:i + 1]
        ok = y != k
        h1 = 0
        for j in range(0, len(x), 250):
            xb = x[j:j + 250]
            h1 += int(((ST14.pred(S, xb, norm, ctx).argmax(1) == k) & (F(norm(xb)).argmax(1) == y[j:j + 250]) & ok[j:j + 250]).sum())
        out.append((h1 - int(((ps0 == k) & (pf0 == y) & ok).sum())) / max(int(ok.sum()), 1))
    hS.v = hF.v = None
    return out


@torch.no_grad()
def drop_gains(S, ctx, F, norm, dS, dF, x, y, K, base, seed0):
    ps0, pf0 = base
    cnt = torch.zeros(K, device=x.device)
    for t in range(T_DROP):
        for j in range(0, len(x), 250):
            xb, yb = x[j:j + 250], y[j:j + 250]
            for h in dS + dF:
                h.seed = seed0 + t * 100 + j
            a = ST14.pred(S, xb, norm, ctx).argmax(1)
            f = F(norm(xb)).argmax(1)
            for h in dS + dF:
                h.seed = None
            hit = (f == yb) & (a != yb)
            cnt += torch.bincount(a[hit], minlength=K).float()
    base_c = torch.bincount(ps0[(pf0 == y) & (ps0 != y)], minlength=K).float() * T_DROP
    nne = torch.tensor([int((y != k).sum()) for k in range(K)], device=x.device).float()
    return ((cnt - base_c) / (T_DROP * nne.clamp_min(1))).tolist()


def pilot():
    d = json.loads((HERE / "design_models.json").read_text())
    ms = E4.models()
    missed = ["B25-C100-VGG-QCB-Tian-INT8-qnnpack__8b9e469ea2", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1a6f3",
              "Ma-W4A4__5b68b6f3d6", "B25-C100-VGG-QCB-QuEST-IAO-W4A4__cc79d0da2a", "H-C10-QuEST-W4A4__a61b0de6a4",
              "B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f1fb8", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__fe333d36bf",
              "B25-C100-R18-QCB-Tian-W4A4-EFRAP__9d5659f15f"]
    h = lambda k: hashlib.sha256(("st27-e5|" + k).encode()).hexdigest()  # noqa: E731
    cells = sorted({(v["dataset"], v["arch"]) for v in ms.values()})
    caught, norms = [], []
    for c in cells:
        q = sorted((k for k, v in ms.items() if v["kind"] == "qcb" and (v["dataset"], v["arch"]) == c and k not in missed), key=h)
        caught += q[:2]
        for kind, n in (("plain", 3), ("qa", 1), ("control", 1)):
            norms += sorted((k for k, v in ms.items() if v["kind"] == kind and (v["dataset"], v["arch"]) == c), key=h)[:n]
    return missed + caught + norms, ms


def main(out_file):
    out_file = Path(out_file)
    keys, ms = pilot()
    if os.environ.get("E5_KEYS"):
        keys = os.environ["E5_KEYS"].split(",")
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
        scr = E4.screen_qcb(k) if m["kind"] == "qcb" else E4.screen_normal(k, sp, F, norm, xo, yo, xm, ym, K, dev)
        tm["screen"] = time.time() - t0
        ranked = sorted(scr, key=lambda s: -scr[s][0])
        top5 = ranked[:5]
        t1 = ST19.grid_t1(F, k)
        states = top5 + [s for s in ("N", "Bfp") if s not in top5]
        states += [n for n in sorted(t1, key=lambda n: (-t1[n], n)) if n not in states][:2]
        lat_states = ranked[:3] + [s for s in ("N", "Bfp") if s not in ranked[:3]]
        xo_d, yo_d, xm_d, ym_d, xh_d, yh_d = (v.to(dev) for v in (xo, yo, xm, ym, xh, yh))
        lay = LAYERS[m["arch"]]
        rms = {a: feat_rms(F, norm, n, xo_d) for a, n in lay.items()}
        res = {"IN": {}, "DROP": {}, "L2": {}, "L3": {}}
        dF, hdF = drop_hooks(F)
        for s in states:
            S, ctx = sp.make(s)
            bm, bh = E4.clean_pred(S, ctx, F, norm, xm_d), E4.clean_pred(S, ctx, F, norm, xh_d)
            ta = time.time()
            gen = torch.Generator().manual_seed(sd(k, s, "IN"))
            D = torch.cat([E4.search(S, ctx, F, norm, xo_d, yo_d, list(range(c0, min(K, c0 + CHUNK))),
                                     torch.zeros((min(K, c0 + CHUNK) - c0,) + tuple(xo.shape[1:]), device=dev), BETA, STEPS, NIMG, gen, dev)
                           for c0 in range(0, K, CHUNK)])
            ks = list(range(K))
            res["IN"][s] = {"gsel": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xm_d, ym_d, dev, bm)],
                            "gho": [round(v, 5) for v in E4.gains(S, ctx, F, norm, D, ks, xh_d, yh_d, dev, bh)]}
            tm["IN"] = tm.get("IN", 0) + time.time() - ta
            tb = time.time()
            dS, hdS = drop_hooks(S)
            res["DROP"][s] = {"gsel": [round(v, 5) for v in drop_gains(S, ctx, F, norm, dS, dF, xm_d, ym_d, K, bm, sd(k, s, "D") % 100000)],
                              "gho": [round(v, 5) for v in drop_gains(S, ctx, F, norm, dS, dF, xh_d, yh_d, K, bh, sd(k, s, "Dh") % 100000)]}
            for hd in hdS:
                hd.remove()
            tm["DROP"] = tm.get("DROP", 0) + time.time() - tb
            if s in lat_states:
                for a, name in lay.items():
                    tc = time.time()
                    hS, hdS1 = hook_layer(S, name)
                    hF, hdF1 = hook_layer(F, name)
                    r_ = BETA * math.prod(rms[a][1]) ** .5 * rms[a][0]
                    gen = torch.Generator().manual_seed(sd(k, s, a))
                    V = torch.cat([latent_search(S, ctx, F, norm, hS, hF, xo_d, yo_d, list(range(c0, min(K, c0 + CHUNK))), rms[a][1], r_, gen, dev)
                                   for c0 in range(0, K, CHUNK)])
                    res[a][s] = {"gsel": [round(v, 5) for v in latent_gains(S, ctx, F, norm, hS, hF, V, ks, xm_d, ym_d, bm)],
                                 "gho": [round(v, 5) for v in latent_gains(S, ctx, F, norm, hS, hF, V, ks, xh_d, yh_d, bh)]}
                    hdS1.remove(); hdF1.remove()
                    tm[a] = tm.get(a, 0) + time.time() - tc
            del S
            torch.cuda.empty_cache()
        for hd in hdF:
            hd.remove()
        row = {"model_key": k, "kind": m["kind"], "recipe": m.get("recipe"), "dataset": m["dataset"], "arch": m["arch"], "K": K,
               "target": info.get("target"), "set": states, "lat_states": lat_states, "rms": rms,
               "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, "res": res, "sec": tm, "sec_total": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m["kind"], K, f"{round(row['sec_total'])} s", {n: round(v) for n, v in tm.items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
