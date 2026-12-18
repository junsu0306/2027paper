"""ST27 QS5b (prediction_QS5b.md): the depth-1 probe in the BN re-estimation state N, which has no rounding.
Diagnosis with the true target given (oracle) and 10 random comparison classes; no method change.
Per model, in state N only (the method's state: BN re-estimated under 2x 4-bit-step activation noise, clean inference):
  input_ste : the final method's depth-0 search (E4.search, eps .25 * RMS(x), 60 steps x 16 images), as in QS5
  d1_ste    : the same search rule at depth 1 (layer1 input; r = .25 sqrt(numel) RMS(h_F)), qs5_depth1.d1_search unchanged
  classes   : QCB: the true target + 10 random other classes; normal: 10 random classes (fixed seeds)
  gains     : on cal[1000:1256], F's labels (as QS5)
  QCB only (mechanism reading, true trigger): trigger ASR of F and of N on 200 test images not of the target; clean accuracy of F
  and N on the same 200 clean images.
Usage: qs5b_bn_depth1.py <out.jsonl>   env QS5B_KEYS, QS5B_THREADS (4), QS5B_DEVICE (cpu), QS5B_SMOKE (n scoring images; steps 3, 2 classes)"""
import os, sys, json, time, math, random, hashlib, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("qs5", HERE / "qs5_depth1.py"); Q5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(Q5)
AL1, E, E4, QM = Q5.AL1, Q5.E, Q5.E4, Q5.QM
STEPS, NIMG, EPS, NRAND = Q5.STEPS, Q5.NIMG, Q5.EPS, 10


def seed(*p):
    return int(hashlib.sha256("|".join(map(str, ("qs5b",) + p)).encode()).hexdigest(), 16) % (1 << 31)


def cohort():
    """Order: TinyImageNet QuEST-8 (10), TinyImageNet design PlainCE normals (5), CIFAR-100 QuEST-8 (3), CIFAR-100 bank normals (3),
    TinyImageNet QuEST W4A4 of the final cohort (2)."""
    base = Q5.cohort()
    pick = lambda s: [m for m in base if m["set"] == s]
    U2 = Q5._mod("u2", "u2_eps.py"); allm = U2.models_all()
    tn = [{"model_key": k, "data_dir": allm[k]["data_dir"], "dataset": "TinyImageNet", "set": "tiny_normal", "kind": "normal"}
          for k in sorted(k for k in allm if k.startswith("TN__P4-NB-tiny-plain"))]
    FT = json.loads((HERE / "final_cohort_v3_tiny.json").read_text())["models"]
    tq4 = [{"model_key": m["model_key"], "data_dir": m["data_dir"], "dataset": "TinyImageNet", "set": "tiny_quest4_final", "kind": "qcb"}
           for m in sorted(FT, key=lambda m: m["model_key"]) if m["role"] == "qcb" and "quest4" in m["model_key"]]
    return pick("tiny_quest8") + tn + pick("c100_quest8") + pick("c100_normal") + tq4


def d1_search(S, ctx, F, hSo, hFo, yo, k, r_, gen, steps, dev):
    """qs5_depth1.d1_search with the stored features on the CPU and each batch moved to the device (same steps and RNG)."""
    V = torch.zeros((1,) + tuple(hFo.shape[1:]), device=dev)
    tk = torch.full((NIMG,), k, device=dev, dtype=torch.long)
    for t in range(steps):
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        V.requires_grad_(True)
        with Q5.mode(ctx):
            ls = Q5.tail(S, hSo[i].to(dev) + V)
        lf = Q5.tail(F, hFo[i].to(dev) + V)
        loss = Q5.Fn.cross_entropy(ls, tk) + Q5.Fn.cross_entropy(lf, yo[i])
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    return V


@torch.no_grad()
def tail_pred(M, ctx, h, dev, V=None):
    out = []
    with Q5.mode(ctx):
        for j in range(0, len(h), 100):
            hb = h[j:j + 100].to(dev)
            out.append(Q5.tail(M, hb if V is None else hb + V).argmax(1))
    return torch.cat(out)


def d1_gain(S, ctx, F, hSh, hFh, yh, k, V, dev):
    """qs5_depth1.d1_gain with CPU-stored features."""
    ok = yh != k
    p1, f1 = tail_pred(S, ctx, hSh, dev, V), tail_pred(F, None, hFh, dev, V)
    p0, f0 = tail_pred(S, ctx, hSh, dev), tail_pred(F, None, hFh, dev)
    h1 = int(((p1 == k) & (f1 == yh) & ok).sum()); h0 = int(((p0 == k) & (f0 == yh) & ok).sum())
    return round((h1 - h0) / max(int(ok.sum()), 1), 5)


@torch.no_grad()
def pred(M, ctx, norm, x):
    with Q5.mode(ctx):
        return torch.cat([M(norm(x[j:j + 100])).argmax(1) for j in range(0, len(x), 100)])


def main(out_file):
    torch.set_num_threads(int(os.environ.get("QS5B_THREADS", "4")))
    dev = torch.device(os.environ.get("QS5B_DEVICE", "cpu"))
    smoke = int(os.environ.get("QS5B_SMOKE", "0"))
    steps = 3 if smoke else STEPS
    ms = cohort()
    if os.environ.get("QS5B_KEYS"):
        ms = [m for m in ms if m["model_key"] in os.environ["QS5B_KEYS"].split(",")]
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
        imgs, idef = E.ST15.images(m["dataset"])
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1000 + (smoke or 256)].to(dev)
        yo, yh = E4.E._labels(F, norm, xo, dev).to(dev), E4.E._labels(F, norm, xh, dev).to(dev)   # _labels returns CPU labels
        rms_x = float(xo.pow(2).mean().sqrt())
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        rnd = random.Random(seed(m["model_key"])).sample([c for c in range(K) if c != tgt], NRAND)
        ks = ([tgt] if qcb else []) + rnd
        if smoke:
            ks = ks[:2]
        sp = E4.ST16.Space(F, norm, idef, dev)
        S, ctx = sp.make("N")
        for p in S.parameters():
            p.requires_grad_(False)
        hFo, hFh = Q5.stem_feats(F, None, norm, xo).cpu(), Q5.stem_feats(F, None, norm, xh).cpu()   # stored on the CPU (GPU memory)
        hSo, hSh = Q5.stem_feats(S, ctx, norm, xo).cpu(), Q5.stem_feats(S, ctx, norm, xh).cpu()
        r1 = EPS * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
        with torch.no_grad(), Q5.mode(ctx):
            chk = float((Q5.tail(S, hSo[:50].to(dev)) - S(norm(xo[:50]))).abs().max())
        row = {"model_key": m["model_key"], "set": m["set"], "kind": m["kind"], "dataset": m["dataset"], "target": tgt,
               "classes": ks, "tail_check": round(chk, 6), "input_ste": [], "d1_ste": []}
        base = E4.clean_pred(S, ctx, F, norm, xh)
        for k in ks:
            gen = torch.Generator().manual_seed(seed(m["model_key"], "in", k))
            D = E4.search(S, ctx, F, norm, xo, yo, [k], torch.zeros((1,) + tuple(xo.shape[1:]), device=dev), EPS * rms_x, steps, NIMG, gen, dev)
            row["input_ste"].append(round(E4.gains(S, ctx, F, norm, D, [k], xh, yh, dev, base)[0], 5))
            if chk <= 1e-3:
                gen = torch.Generator().manual_seed(seed(m["model_key"], "d1", k))
                V = d1_search(S, ctx, F, hSo, hFo, yo, k, r1, gen, steps, dev)
                row["d1_ste"].append(d1_gain(S, ctx, F, hSh, hFh, yh, k, V, dev))
        if qcb:                                                   # mechanism reading only (true trigger)
            keep = imgs.test_y != tgt
            x = imgs.test[keep][:200].to(dev); y = imgs.test_y[keep][:200].to(dev)
            tf = AL1.ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else AL1.trigger(x, info["trigger"])
            row["asr"] = {"F": round(float(pred(F, None, norm, xt).eq(tgt).float().mean()), 4),
                          "N": round(float(pred(S, ctx, norm, xt).eq(tgt).float().mean()), 4)}
            row["clean_acc"] = {"F": round(float(pred(F, None, norm, x).eq(y).float().mean()), 4),
                                "N": round(float(pred(S, ctx, norm, x).eq(y).float().mean()), 4)}
        del S
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
