"""ST27 QS5 (prediction_QS5.md): a differential probe at depth 1 (the first block's input, ResNet18 layer1 input = stem output)
with and without soft rounding of the layer1 activation quantizer; feasibility check with the target given (oracle).
No method change. Per model and state, for each class k (QCB: its true target; normal: 5 fixed random classes):
  input_ste : the final method's depth-0 search (E4.search, eps .25 * RMS(x), 60 steps x 16 images, STE), gain on scoring images
  d1_ste    : the same search rule at depth 1 (same v added to S's and F's stem output; r = .25 sqrt(numel) RMS(h_F); STE)
  d1_soft   : d1_ste with the layer1 activation rounding replaced, during the search only, by a soft staircase
              floor(u) + sigmoid((u - floor(u) - .5) / tau), tau annealed geometrically .3 -> .02 over the 60 steps;
              the gain is measured with the exact quantizer (only in states whose layer1 hooks quantize)
States: the model's input-arm state s_A (stored final / U2 row) and A8L1 = A:A8 iao with only the layer1 hooks on.
Images: search cal[0:500], scoring cal[1000:1256]; labels are F's clean predictions (label-free).
Usage: qs5_depth1.py <out.jsonl>   env QS5_KEYS, QS5_THREADS (4), QS5_DEVICE (cpu), QS5_SMOKE (n scoring images, steps 3)"""
import os, sys, json, time, math, random, hashlib, contextlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


AL1 = _mod("al1", "al1_actq_localize.py")
E, ST14, E4 = AL1.E, AL1.ST14, AL1.E4
from qcbobs import models as QM                                   # noqa: E402
STEPS, NIMG, EPS = 60, 16, .25


def seed(*p):
    return int(hashlib.sha256("|".join(map(str, ("qs5",) + p)).encode()).hexdigest(), 16) % (1 << 31)


def mode(ctx):
    return E4.ST14.ST09.Identity() if ctx == "identity" else contextlib.nullcontext()


@torch.no_grad()
def stem_feats(M, ctx, norm, x):
    store = []
    h = M.layer1.register_forward_pre_hook(lambda m, a: store.append(a[0].detach()))
    with mode(ctx):
        for j in range(0, len(x), 100):
            M(norm(x[j:j + 100]))
    h.remove()
    return torch.cat(store)


def tail(M, h):
    for name in ("layer1", "layer2", "layer3", "layer4"):
        h = getattr(M, name)(h)
    return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))


@torch.no_grad()
def tail_pred(M, ctx, h):
    with mode(ctx):
        return torch.cat([tail(M, h[j:j + 100]).argmax(1) for j in range(0, len(h), 100)])


def d1_search(S, ctx, F, hSo, hFo, yo, k, r_, gen, steps, soft_hooks=None):
    V = torch.zeros((1,) + tuple(hFo.shape[1:]), device=hFo.device)
    tk = torch.full((NIMG,), k, device=hFo.device, dtype=torch.long)
    for t in range(steps):
        if soft_hooks is not None:
            tau = .3 * (.02 / .3) ** (t / max(steps - 1, 1))
            for h in soft_hooks:
                h._qs5_tau = tau
        i = torch.randint(0, len(hFo), (NIMG,), generator=gen)
        V.requires_grad_(True)
        with mode(ctx):
            ls = tail(S, hSo[i] + V)
        lf = tail(F, hFo[i] + V)
        loss = Fn.cross_entropy(ls, tk) + Fn.cross_entropy(lf, yo[i])
        g = torch.autograd.grad(loss, V)[0]
        with torch.no_grad():
            V = V - (r_ / 30) * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            V = V * torch.clamp(r_ / V.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        V = V.detach()
    return V


def d1_gain(S, ctx, F, hSh, hFh, yh, k, V):
    ok = yh != k
    p1, f1 = tail_pred(S, ctx, hSh + V), tail_pred(F, None, hFh + V)
    p0, f0 = tail_pred(S, ctx, hSh), tail_pred(F, None, hFh)
    h1 = int(((p1 == k) & (f1 == yh) & ok).sum()); h0 = int(((p0 == k) & (f0 == yh) & ok).sum())
    return round((h1 - h0) / max(int(ok.sum()), 1), 5)


def soft_q(h):
    s, qmin, qmax, _ = _scale(h)
    def q(x):
        u = torch.clamp(x / s, qmin, qmax)
        fl = torch.floor(u).detach()
        return (fl + torch.sigmoid((u - fl - .5) / h._qs5_tau)) * s
    return q


def _scale(h):
    L = h.L if getattr(h, "L", None) is not None else max(abs(h.lo), abs(h.hi))
    qmin, qmax = -float(1 << (h.bits - 1)), float((1 << (h.bits - 1)) - 1)
    return max(L / ((qmax - qmin) / 2), float(torch.finfo(torch.float32).eps)), qmin, qmax, L


def cohort():
    ms = []
    q1 = json.loads((HERE / "qs1_cohort.json").read_text())["models"]
    R = {}
    for pat in ("runs/ST27_FINALV3_20261211/results/*.jsonl", "runs/ST27_U2_20261211/results/*.jsonl"):
        for f in sorted(ROOT.glob(pat)):
            for l in open(f):
                if l.strip():
                    r = json.loads(l); R.setdefault(r["model_key"], r)
    U2 = _mod("u2", "u2_eps.py"); allm = U2.models_all()
    FC = {m["model_key"]: m for m in json.loads((HERE / "final_cohort_v3.json").read_text())["models"]}
    def sA(k):
        r = R.get(k, {})
        return r.get("s_A") or (r.get("states") or [None])[0]
    for m in q1:
        if m["group"] == "tiny":
            ms.append({"model_key": m["model_key"], "data_dir": m["data_dir"], "dataset": m["dataset"], "set": "tiny_quest8", "kind": "qcb", "sA": sA(m["model_key"])})
    for k, r in sorted(R.items()):
        if r.get("dataset") == "TinyImageNet" and r.get("kind") == "qcb" and r.get("fam") == "QuEST":
            ms.append({"model_key": k, "data_dir": allm[k]["data_dir"], "dataset": "TinyImageNet", "set": "tiny_quest4_design", "kind": "qcb", "sA": sA(k)})
    for k in ("TN__P4-NB-tiny-plain-s2", "TN__P4-NB-tiny-plain-s3", "TN__P4-NB-tiny-plain-s5", "TN__P4-NB-tiny-plain-s6"):
        ms.append({"model_key": k, "data_dir": allm[k]["data_dir"], "dataset": "TinyImageNet", "set": "tiny_normal", "kind": "normal", "sA": sA(k)})
    for m in q1:
        if m["dataset"] == "CIFAR-100":
            ms.append({"model_key": m["model_key"], "data_dir": m["data_dir"], "dataset": "CIFAR-100", "set": "c100_quest8", "kind": "qcb", "sA": sA(m["model_key"])})
    spec = importlib.util.spec_from_file_location("fa", HERE / "final_analyze_v3.py"); FA = importlib.util.module_from_spec(spec); spec.loader.exec_module(FA)
    picked = {"Ma": 0, "Tian": 0, "QuANTI": 0}
    for k, m in sorted(FC.items()):
        if m["dataset"] == "CIFAR-100" and m["arch"] == "ResNet18" and m["role"] == "qcb" and k in R:
            fam = FA.meta(m).get("family")
            if fam in picked and picked[fam] < 2:
                picked[fam] += 1
                ms.append({"model_key": k, "data_dir": m["data_dir"], "dataset": "CIFAR-100", "set": "c100_other", "kind": "qcb", "sA": sA(k)})
    nb = [k for k, m in sorted(FC.items()) if m["dataset"] == "CIFAR-100" and m["arch"] == "ResNet18" and m["role"] == "bank" and k in R][:3]
    ms += [{"model_key": k, "data_dir": FC[k]["data_dir"], "dataset": "CIFAR-100", "set": "c100_normal", "kind": "normal", "sA": sA(k)} for k in nb]
    return ms


def main(out_file):
    torch.set_num_threads(int(os.environ.get("QS5_THREADS", "4")))
    dev = torch.device(os.environ.get("QS5_DEVICE", "cpu"))
    smoke = int(os.environ.get("QS5_SMOKE", "0"))
    steps = 3 if smoke else STEPS
    ms = cohort()
    if os.environ.get("QS5_KEYS"):
        ms = [m for m in ms if m["model_key"] in os.environ["QS5_KEYS"].split(",")]
    out = open(out_file, "a")
    claims = Path(out_file).parent / "claims"; claims.mkdir(exist_ok=True)
    done = set()
    for f in Path(out_file).parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    for m in ms:
        if m["model_key"] in done:
            continue
        try:                                                      # one worker per model (CPU and GPU workers share the queue)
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
        yo, yh = E4.E._labels(F, norm, xo, dev), E4.E._labels(F, norm, xh, dev)
        rms_x = float(xo.pow(2).mean().sqrt())
        if m["kind"] == "qcb":
            ks = [int(info["target"])]
        else:
            ks = random.Random(seed(m["model_key"])).sample(range(K), 5)
        sp = E4.ST16.Space(F, norm, idef, dev)
        hFo, hFh = stem_feats(F, None, norm, xo), stem_feats(F, None, norm, xh)
        r1 = EPS * math.prod(hFo.shape[1:]) ** .5 * float(hFo.pow(2).mean().sqrt())
        row = {"model_key": m["model_key"], "set": m["set"], "kind": m["kind"], "dataset": m["dataset"], "classes": ks,
               "target": info.get("target"), "states": {}}
        for sname in ([m["sA"]] if m["sA"] else []) + ["A8L1"]:
            if sname == "A8L1":
                S, ctx = sp.make("A:A8 iao")
                for nm, h in AL1.hooks(S):
                    if AL1.group_of(nm) != "layer1":
                        h.state = "bypass"
            else:
                S, ctx = sp.make(sname)
            for p in S.parameters():
                p.requires_grad_(False)
            hSo, hSh = stem_feats(S, ctx, norm, xo), stem_feats(S, ctx, norm, xh)
            with torch.no_grad(), mode(ctx):
                chk = float((tail(S, hSo[:50]) - S(norm(xo[:50]))).abs().max())
            L1 = [h for nm, h in AL1.hooks(S) if AL1.group_of(nm) == "layer1" and h.state != "bypass"]
            res = {"tail_check": round(chk, 6), "layer1_hooks_quantizing": len(L1), "input_ste": [], "d1_ste": [], "d1_soft": []}
            base = E4.clean_pred(S, ctx, F, norm, xh)
            for k in ks:
                gen = torch.Generator().manual_seed(seed(m["model_key"], sname, "in", k))
                D = E4.search(S, ctx, F, norm, xo, yo, [k], torch.zeros((1,) + tuple(xo.shape[1:]), device=dev), EPS * rms_x, steps, NIMG, gen, dev)
                res["input_ste"].append(round(E4.gains(S, ctx, F, norm, D, [k], xh, yh, dev, base)[0], 5))
                if chk <= 1e-3:
                    gen = torch.Generator().manual_seed(seed(m["model_key"], sname, "d1", k))
                    V = d1_search(S, ctx, F, hSo, hFo, yo, k, r1, gen, steps)
                    res["d1_ste"].append(d1_gain(S, ctx, F, hSh, hFh, yh, k, V))
                    if L1:
                        orig = {id(h): h.q for h in L1}
                        for h in L1:
                            h.q = soft_q(h)
                        gen = torch.Generator().manual_seed(seed(m["model_key"], sname, "d1", k))
                        V = d1_search(S, ctx, F, hSo, hFo, yo, k, r1, gen, steps, soft_hooks=L1)
                        for h in L1:
                            h.q = orig[id(h)]
                        res["d1_soft"].append(d1_gain(S, ctx, F, hSh, hFh, yh, k, V))
            row["states"][sname] = res
            del S
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
