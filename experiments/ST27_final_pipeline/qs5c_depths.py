"""ST27 QS5c (prediction_QS5c.md): is the QS5b signal a property of depth 1 or of the BN re-estimation state?
Diagnosis with the true target given and the same 10 random comparison classes as QS5b; no method change. ResNet18 only.
Per model (the QS5b cohort):
  state N   : the differential probe at the inputs of layer2, layer3 and layer4 (d2, d3, d4), the same rule as QS5b's depth 1
              (same v added to S's and F's features; r = .25 sqrt(numel) RMS(h_F) at that depth; 60 steps x 16 images; STE)
  state Bfp : the depth-1 probe (layer1 input), as QS5b (Bfp = BN re-estimated without noise, clean inference)
  classes   : as QS5b (QCB: true target + 10 random; normal: 10 random; QS5b's seeds), gains on cal[1000:1256], F's labels
Features are stored on the CPU (as QS5b). Usage: qs5c_depths.py <out.jsonl>   env QS5C_KEYS, QS5C_THREADS (4), QS5C_DEVICE (cpu),
QS5C_SMOKE (n scoring images; steps 3, 2 classes)"""
import os, sys, json, time, math, random, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("qs5b", HERE / "qs5b_bn_depth1.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
Q5, E, E4, QM = B.Q5, B.E, B.E4, B.QM
STEPS, NIMG, EPS, NRAND = B.STEPS, B.NIMG, B.EPS, B.NRAND
LAYERS = ("layer1", "layer2", "layer3", "layer4")


@torch.no_grad()
def feats(M, ctx, norm, x, d):
    """Input of layer<d> (d = 1..4), stored on the CPU."""
    store = []
    h = getattr(M, f"layer{d}").register_forward_pre_hook(lambda m, a: store.append(a[0].detach().cpu()))
    with Q5.mode(ctx):
        for j in range(0, len(x), 100):
            M(norm(x[j:j + 100]))
    h.remove()
    return torch.cat(store)


def tail(M, h, d):
    for name in LAYERS[d - 1:]:
        h = getattr(M, name)(h)
    return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))


def search(S, ctx, F, hSo, hFo, yo, k, r_, gen, steps, dev, d):
    """B.d1_search at depth d (same steps, RNG order and update rule)."""
    V = torch.zeros((1,) + tuple(hFo.shape[1:]), device=dev)
    tk = torch.full((NIMG,), k, device=dev, dtype=torch.long)
    for t in range(steps):
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        V.requires_grad_(True)
        with Q5.mode(ctx):
            ls = tail(S, hSo[i].to(dev) + V, d)
        lf = tail(F, hFo[i].to(dev) + V, d)
        loss = Fn.cross_entropy(ls, tk) + Fn.cross_entropy(lf, yo[i])
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    return V


@torch.no_grad()
def tpred(M, ctx, h, dev, d, V=None):
    out = []
    with Q5.mode(ctx):
        for j in range(0, len(h), 100):
            hb = h[j:j + 100].to(dev)
            out.append(tail(M, hb if V is None else hb + V, d).argmax(1))
    return torch.cat(out)


def gain(S, ctx, F, hSh, hFh, yh, k, V, dev, d):
    ok = yh != k
    p1, f1 = tpred(S, ctx, hSh, dev, d, V), tpred(F, None, hFh, dev, d, V)
    p0, f0 = tpred(S, ctx, hSh, dev, d), tpred(F, None, hFh, dev, d)
    h1 = int(((p1 == k) & (f1 == yh) & ok).sum()); h0 = int(((p0 == k) & (f0 == yh) & ok).sum())
    return round((h1 - h0) / max(int(ok.sum()), 1), 5)


def probe(S, ctx, F, norm, xo, xh, yo, yh, ks, d, key, tag, steps, dev):
    hFo, hFh = feats(F, None, norm, xo, d), feats(F, None, norm, xh, d)
    hSo, hSh = feats(S, ctx, norm, xo, d), feats(S, ctx, norm, xh, d)
    r_ = EPS * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
    with torch.no_grad(), Q5.mode(ctx):
        chk = float((tail(S, hSo[:50].to(dev), d) - S(norm(xo[:50]))).abs().max())
    g = []
    if chk <= 1e-3:
        for k in ks:
            gen = torch.Generator().manual_seed(B.seed(key, tag, d, k))
            V = search(S, ctx, F, hSo, hFo, yo, k, r_, gen, steps, dev, d)
            g.append(gain(S, ctx, F, hSh, hFh, yh, k, V, dev, d))
    return {"tail_check": round(chk, 6), "gains": g}


def main(out_file):
    torch.set_num_threads(int(os.environ.get("QS5C_THREADS", "4")))
    dev = torch.device(os.environ.get("QS5C_DEVICE", "cpu"))
    smoke = int(os.environ.get("QS5C_SMOKE", "0"))
    steps = 3 if smoke else STEPS
    ms = B.cohort()
    if os.environ.get("QS5C_KEYS"):
        ms = [m for m in ms if m["model_key"] in os.environ["QS5C_KEYS"].split(",")]
    out = open(out_file, "a")
    claims = Path(out_file).parent / "claims"; claims.mkdir(exist_ok=True)
    done = set()
    for f in Path(out_file).parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    for m in ms:
        if m["model_key"] in done:
            continue
        try:
            os.close(os.open(str(claims / m["model_key"]), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = QM.load(m["data_dir"], str(dev)); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E.ST15.images(m["dataset"])
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1000 + (smoke or 256)].to(dev)
        yo, yh = E4.E._labels(F, norm, xo, dev).to(dev), E4.E._labels(F, norm, xh, dev).to(dev)
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        rnd = random.Random(B.seed(m["model_key"])).sample([c for c in range(K) if c != tgt], NRAND)   # QS5b's classes
        ks = ([tgt] if qcb else []) + rnd
        if smoke:
            ks = ks[:2]
        sp = E4.ST16.Space(F, norm, idef, dev)
        row = {"model_key": m["model_key"], "set": m["set"], "kind": m["kind"], "dataset": m["dataset"], "target": tgt, "classes": ks, "res": {}}
        for sname, depths in (("N", (2, 3, 4)), ("Bfp", (1,))):
            S, ctx = sp.make(sname)
            for p in S.parameters():
                p.requires_grad_(False)
            for d in depths:
                row["res"][f"{sname}/d{d}"] = probe(S, ctx, F, norm, xo, xh, yo, yh, ks, d, m["model_key"], sname, steps, dev)
            del S
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
