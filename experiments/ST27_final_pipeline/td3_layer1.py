"""ST27 TD3 (prediction_TD3.md): can a search find the TinyImageNet QuEST switch (4-bit rounding at layer1's inputs,
AL1) when (1) the probe sits right before it (stem output = layer1 input) and / or (2) the rounding is confined to layer1?

States (ResNet18): FULL = A:A4 iaoBN (4-bit rounding at every ActQ); L1 = the same model with rounding only at the layer1
ActQ hooks (others bypassed).
Configs (target class for QCBs; 5 seeded random classes for benign models; gains on held-out cal[1000:1500]):
  in60_full    input search (TD2 grad_search: STE, beta .10, 16 images per step), 60 steps, FULL
  in60_l1      the same in L1
  in300_l1     300 steps in L1
  lat20_full   latent search at the stem output (u1 rule: budget .25 sqrt(numel) RMS of F's stem feature, 16 cached images
               per step from cal[0:500], F condition), 20 steps, FULL
  lat60_full   60 steps, FULL
  lat20_l1     20 steps, L1
  lat60_l1     60 steps, L1
Usage: td3_layer1.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, math, random, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


TD2 = _mod("td2", "td2_search.py")
AL1 = _mod("al1", "al1_actq_localize.py")
E4, ST14 = TD2.E4, TD2.ST14
NIMG = 16


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("td3",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def models():
    out = {k: dict(m) for k, m in AL1.models().items() if m["grp"] in ("tiny_quest", "ref_qcb")}
    tn = json.loads((HERE / "tn1_cohort.json").read_text())["models"]
    for kind, n in (("plain", 3), ("control", 2), ("qa", 2)):
        for m in [m for m in tn if m["kind"] == kind][:n]:
            out[m["model_key"]] = {"data_dir": m["data_dir"], "dataset": "TinyImageNet", "kind": kind, "grp": "tiny_" + kind}
    return out


def set_l1(S):
    for n, h in AL1.hooks(S):
        h.state = "quant" if AL1.group_of(n) == "layer1" else "bypass"


@torch.no_grad()
def stem_feats(M, norm, x):
    store = []
    h = M.layer1.register_forward_pre_hook(lambda m, a: store.append(a[0].detach()))
    for j in range(0, len(x), 250):
        M(norm(x[j:j + 250]))
    h.remove()
    return torch.cat(store)


def tail(M, h):
    for name in ("layer1", "layer2", "layer3", "layer4"):
        h = getattr(M, name)(h)
    return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))


def lat_gain(S, F, norm, xs, ys, k, steps, gen, dev):
    xo, xh = xs; yo, yh = ys
    hSo, hFo = stem_feats(S, norm, xo), stem_feats(F, norm, xo)
    with torch.no_grad():
        d = float((tail(S, hSo[:250]) - S(norm(xo[:250]))).abs().max())
    if d > 1e-3:
        return None, d
    rms = float(hFo.pow(2).mean().sqrt())
    r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * rms
    V = torch.zeros((1,) + tuple(hFo.shape[1:]), device=dev)
    tk = torch.full((NIMG,), k, device=dev, dtype=torch.long)
    for _ in range(steps):
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        V.requires_grad_(True)
        loss = Fn.cross_entropy(tail(S, hSo[i] + V), tk) + Fn.cross_entropy(tail(F, hFo[i] + V), yo[i])
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.norm().clamp_min(1e-12)
            V = V * min(1.0, r_ / float(V.norm().clamp_min(1e-12)))
        V = V.detach()
    del hSo, hFo
    hSh, hFh = stem_feats(S, norm, xh), stem_feats(F, norm, xh)
    with torch.no_grad():
        ok = yh != k
        h1 = h0 = 0
        for j in range(0, len(hSh), 250):
            a = tail(S, hSh[j:j + 250] + V).argmax(1); f = tail(F, hFh[j:j + 250] + V).argmax(1)
            a0 = tail(S, hSh[j:j + 250]).argmax(1); f0 = tail(F, hFh[j:j + 250]).argmax(1)
            sl = slice(j, j + 250)
            h1 += int(((a == k) & (f == yh[sl]) & ok[sl]).sum()); h0 += int(((a0 == k) & (f0 == yh[sl]) & ok[sl]).sum())
    return (h1 - h0) / max(int(ok.sum()), 1), d


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k, m in sorted(ms.items(), key=lambda kv: (kv[1]["grp"] != "tiny_quest", kv[0])):
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1500].to(dev)
        yo, yh = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xh))
        qcb = m["kind"] == "qcb"
        classes = [int(info["target"])] if qcb else random.Random(sd(k, "cls")).sample(range(K), 5)
        sp = E4.ST16.Space(F, norm, idef, dev)
        res, tm = {}, {}
        for stname in ("full", "l1"):
            S, ctx = sp.make("A:A4 iaoBN")
            for p in S.parameters():
                p.requires_grad_(False)
            if stname == "l1":
                set_l1(S)
            base = E4.clean_pred(S, ctx, F, norm, xh)
            cfgs = [("in60", 60)] + ([("in300", 300)] if stname == "l1" else []) + [("lat20", 20), ("lat60", 60)]
            for cname, steps in cfgs:
                name = f"{cname}_{stname}"; ta = time.time(); gs = {}
                for kk in classes:
                    gen = torch.Generator().manual_seed(sd(k, name, kk))
                    if cname.startswith("in"):
                        D = TD2.grad_search(S, ctx, F, norm, xo, yo, kk, steps, gen, dev)
                        gs[str(kk)] = round(E4.gains(S, ctx, F, norm, D, [kk], xh, yh, dev, base)[0], 4)
                    else:
                        g, d = lat_gain(S, F, norm, (xo, xh), (yo, yh), kk, steps, gen, dev)
                        gs[str(kk)] = None if g is None else round(g, 4)
                        gs["tail_" + str(kk)] = round(d, 6)
                    torch.cuda.empty_cache()
                res[name] = gs; tm[name] = round(time.time() - ta, 1)
            del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "grp": m["grp"], "dataset": m["dataset"], "K": K, "target": info.get("target"), "classes": classes,
               "res": res, "sec": tm, "sec_total": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        summ = {n: (v.get(str(row["target"])) if qcb else max([x for kk, x in v.items() if not kk.startswith("tail") and x is not None], default=None)) for n, v in res.items()}
        print(k[:40], m["grp"], summ, f"{row['sec_total']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
