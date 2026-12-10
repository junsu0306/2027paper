"""ST27 SP2 (user 2026-12-10: "정확도는 유지하면서 소요 시간이나 자원을 줄이기 위해서 latent space에서 사용할 수 있는 방식은 없을까?"):
a cached latent pre-search to rank classes, so that the full (input) search runs only on candidate classes.

Why cached: with the probe at the end of stage 3 (ResNet18 layer3), the clean features h_S(x), h_F(x) do not depend on the
perturbation, so they are computed once per state; each step runs only layer4 + pool + linear, and the backward stops at
layer3. The final score stays the input search (M1: an internal probe cannot see switches before it).
Models: E4 design models of the ResNet18 cells with K >= 43 (CIFAR-100 R18, GTSRB R18); SP2_ARCH=VGG16-BN for the VGG
cells (probe = features.23, tail = features[24:] + classifier; added 2026-12-10). States: the model's E4 set.
Per state: every class its own universal feature perturbation (E5 rule: 60 steps x 16 cached images, F condition, budget
.25 * sqrt(numel) * RMS of F's clean feature), gains of every class on 200 cached cal[500:700] features; snapshots at 10, 20,
60 steps. A tail check per state: max |tail(h_S(x)) - S(x)| on 64 images must be < 1e-3, else that state uses the full model
with a replacing hook (slow path, recorded).
Usage: sp2_latent_rank.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, math, hashlib, importlib.util, contextlib
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e4", HERE / "e4_search.py")
E4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E4)
SNAP = (10, 10, 40)
# VGG16-BN probe: features.23 (third pool, input of block 4; E5 choice) or, under the rule "input of the final stage"
# (SP2b, 2026-12-10), features.33 (fourth pool, input of block 5). Env SP2_VGG_PROBE.
VGG_PROBE = int(os.environ.get("SP2_VGG_PROBE", "23"))
# ResNet18 probe (SP2c, 2026-12-10): output of layer2, layer3 (default, the SP2 position) or layer4 (head, before pooling).
R18_PROBE = os.environ.get("SP2_R18_PROBE", "layer3")
NIMG, CH = 16, 16


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("sp2",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def mode(ctx):
    return E4.ST14.ST09.Identity() if ctx == "identity" else contextlib.nullcontext()


def probe(M):
    """ResNet18: layer3 output (input of layer4). VGG16-BN: features.23 output (third pool, input of block 4)."""
    return getattr(M, R18_PROBE) if hasattr(M, "layer3") else M.features[VGG_PROBE]


@torch.no_grad()
def feats(M, ctx, norm, x):
    store = []
    h = probe(M).register_forward_hook(lambda m, i, o: store.append(o.detach()))
    with mode(ctx):
        for j in range(0, len(x), 250):
            M(norm(x[j:j + 250]))
    h.remove()
    return torch.cat(store)


def tail(M, h):
    if hasattr(M, "layer4"):
        if R18_PROBE == "layer2":
            h = M.layer3(h)
        if R18_PROBE in ("layer2", "layer3"):
            h = M.layer4(h)
        return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))
    out = M.classifier(torch.flatten(M.features[VGG_PROBE + 1:](h), 1))      # TPool / Quanti / QuEST VGG16BN
    return M.dequant(out) if hasattr(M, "dequant") else out


def main(out_file):
    out_file = Path(out_file)
    e4 = {json.loads(l)["model_key"]: json.loads(l) for f in sorted((ROOT / "runs/ST27_E4_20261209/results").glob("*.jsonl"))
          for l in open(f) if l.strip()}
    ms = {k: m for k, m in E4.models().items() if m.get("kind") != "other" and k in e4 and e4[k]["K"] >= 43 and m["arch"] == os.environ.get("SP2_ARCH", "ResNet18")}
    keys = sorted(ms, key=lambda k: (e4[k]["K"], k))
    if os.environ.get("SP2_KEYS"):
        keys = os.environ["SP2_KEYS"].split(",")
    if os.environ.get("SP2_FIX") == "1":   # rerun models with a failed tail check (2026-12-10 fix); written to a file sorted last
        old = [json.loads(l) for f in out_file.parent.glob("sp2_p*.jsonl") for l in open(f) if l.strip()]
        keys = [r["model_key"] for r in old if any(v > 1e-3 for v in r["tail_check"].values())]
        claims_dir = "claims_fix"
    else:
        claims_dir = "claims"
    done = set()
    for f in out_file.parent.glob("sp2_zfix*.jsonl" if claims_dir == "claims_fix" else "*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / claims_dir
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
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm = idef.cal[:500].to(dev), idef.cal[500:700].to(dev)
        yo, ym = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm))
        hFo, hFm = feats(F, None, norm, xo), feats(F, None, norm, xm)
        rms = float(hFo.pow(2).mean().sqrt())
        r_ = .25 * math.prod(hFo.shape[1:]) ** .5 * rms
        sp = E4.ST16.Space(F, norm, idef, dev)
        pre, tchk, tm = {}, {}, {}
        for s in e4[k]["set"]:
            ts = time.time()
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            hSo, hSm = feats(S, ctx, norm, xo), feats(S, ctx, norm, xm)
            with torch.no_grad(), mode(ctx):
                d = float((tail(S, hSo[:250]) - S(norm(xo[:250]))).abs().max())   # same batch as the cache (activation rounding
                # amplifies batch-size-dependent float differences; first check compared batch 250 features with a batch-64 forward)
            tchk[s] = round(d, 6)
            if d > 1e-3:
                pre[s] = None
                continue
            with torch.no_grad(), mode(ctx):
                ps0, pf0 = tail(S, hSm).argmax(1), tail(F, hFm).argmax(1)
            gen = torch.Generator().manual_seed(sd(k, s))
            snaps = {}
            Vs = [torch.zeros((min(K, c0 + CH) - c0,) + tuple(hFo.shape[1:]), device=dev) for c0 in range(0, K, CH)]
            done_steps = 0
            for add in SNAP:
                newV = []
                for c0, V in zip(range(0, K, CH), Vs):
                    ks = list(range(c0, min(K, c0 + CH)))
                    tk = torch.tensor(ks, device=dev).repeat_interleave(NIMG)
                    for _ in range(add):
                        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
                        V.requires_grad_(True)
                        vv = V.repeat_interleave(NIMG, 0)
                        with mode(ctx):
                            ls = tail(S, hSo[i].repeat(len(ks), 1, 1, 1) + vv)
                        lf = tail(F, hFo[i].repeat(len(ks), 1, 1, 1) + vv)
                        loss = Fn.cross_entropy(ls, tk) + Fn.cross_entropy(lf, yo[i].repeat(len(ks)))
                        g = torch.autograd.grad(loss, V)[0]
                        with torch.no_grad():
                            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
                            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
                        V = V.detach()
                    newV.append(V)
                Vs = newV
                done_steps += add
                gl = []
                with torch.no_grad(), mode(ctx):
                    for c0, V in zip(range(0, K, CH), Vs):
                        for j, kk in enumerate(range(c0, min(K, c0 + CH))):
                            a = tail(S, hSm + V[j:j + 1]).argmax(1)
                            f = tail(F, hFm + V[j:j + 1]).argmax(1)
                            ok = ym != kk
                            h1 = int(((a == kk) & (f == ym) & ok).sum()); h0 = int(((ps0 == kk) & (pf0 == ym) & ok).sum())
                            gl.append(round((h1 - h0) / max(int(ok.sum()), 1), 5))
                snaps[str(done_steps)] = gl
            pre[s] = snaps
            tm[s] = round(time.time() - ts, 1)
            del S, hSo, hSm
            torch.cuda.empty_cache()
        row = {"model_key": k, "kind": m["kind"], "dataset": m["dataset"], "arch": m["arch"], "K": K, "target": info.get("target"),
               "set": e4[k]["set"], "pre_latent": pre, "tail_check": tchk, "sec_state": tm, "sec": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m["kind"], K, f"{round(row['sec'])} s", "tail max", max(tchk.values()), flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
