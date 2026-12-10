"""ST27 TD1 (prediction_TD1.md): why the input search misses TinyImageNet QCBs. Mechanism analysis with the true trigger.

Per QCB: true-trigger ASR in all 127 candidate states; s_on = argmax; in s_on the oracle gains of the true trigger (G_full)
and of its additive, budget-limited version (G_.10, G_.25); the target gain of the search under configs c0-c5.
Per normal: in N (+ its own s* if a TN1 / E4 row exists) the gains of 5 random classes (+ its k*) under c0-c5.
Gains are the pipeline's (E4.gains): S says k and F keeps its label, minus the clean count, over images with label != k,
on held-out cal[1000:1500]; search images cal[0:500]; labels = F's predictions.
Usage: td1_diag.py <out.jsonl>   (claim mode; env TD1_KEYS to restrict)"""
import os, sys, json, time, math, glob, random, hashlib, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
HERE = ROOT / "experiments/ST27_final_pipeline"
DATA = Path("/workspace/etri_iitp/JS/Data")
spec = importlib.util.spec_from_file_location("e4", HERE / "e4_search.py")
E4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E4)
from qcbobs.models import trigger as qtrigger  # noqa: E402
ST14, ST17 = E4.ST14, E4.E.ST17
CONFIGS = {"c0": (.10, 60, 16, True, False), "c1": (.10, 300, 16, True, False), "c2": (.10, 60, 64, True, False),
           "c3": (.25, 60, 16, True, False), "c4": (.10, 60, 16, False, False), "c5": (.10, 60, 16, True, True)}
REFS = ["B25-C100-R18-QCB-Tian-INT8-qnnpack__9266f35f9a", "C100-R18-QuEST-8__bdd10caa5c", "H-C100-Ma-W4A4__608c600b10",
        "H-C100-Ma-W4A4__ac669873c2", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__3fd0c1a6f3", "B25-C100-R18-QCB-Tian-W4A4-EFRAP__45695f1fb8"]
C100_NORMALS = ["B25-C100-R18-SGD-PlainCE__3ad0bc0bfd", "B25-C100-R18-SGD-PlainCE__49b5537c84"]


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("td1",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def model_list():
    tn = json.loads((HERE / "tn1_cohort.json").read_text())["models"]
    e4m = E4.models()
    out = {}
    for m in sorted(tn, key=lambda m: m["model_key"]):
        if m["kind"] == "qcb":
            out[m["model_key"]] = dict(m, td1="tiny_qcb")
    for m in sorted([m for m in tn if m["kind"] == "plain"], key=lambda m: m["model_key"])[:3]:
        out[m["model_key"]] = dict(m, td1="tiny_normal")
    for k in REFS:
        out[k] = dict(e4m[k], model_key=k, td1="ref_qcb")
    for k in C100_NORMALS:
        out[k] = dict(e4m[k], model_key=k, td1="ref_normal")
    return out


def trig_spec(m):
    return json.loads((DATA / m["data_dir"] / "info.json").read_text())["trigger"]


def apply_trig(x, trig):
    tf = ST17.trigger_fn(trig)
    return tf(x) if tf is not None else qtrigger(x, trig)


def patch_mask(trig, shape, dev):
    """Mask of the pixels a patch trigger sets (from a black image); None for non-patch triggers."""
    if ST17.trigger_fn(trig) is not None:
        return None
    z = torch.zeros((1,) + tuple(shape), device=dev)
    m = (apply_trig(z, trig) != 0).float()
    return m if m.sum() > 0 else None


def search(S, ctx, F, norm, xo, yo, k, beta, steps, n_img, fterm, mask, gen, dev):
    """E4.search for one class, with the F term optional and an optional mask projection (c5)."""
    shape = tuple(xo.shape[1:])
    r_ = beta * math.prod(shape) ** .5
    eta = r_ / 30
    D = torch.zeros((1,) + shape, device=dev)
    tk = torch.full((n_img,), k, device=dev, dtype=torch.long)
    for _ in range(steps):
        i = torch.randint(0, len(xo), (n_img,), generator=gen)
        xb, yb = xo[i], yo[i]
        D.requires_grad_(True)
        xa = (xb + D).clamp(0, 1)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk)
        if fterm:
            loss = loss + Fn.cross_entropy(F(norm(xa)), yb)
        g = torch.autograd.grad(loss, D)[0]
        if mask is not None:
            g = g * mask
        with torch.no_grad():
            D = D - eta * g / g.flatten(1).norm(dim=1).clamp_min(1e-12)[:, None, None, None]
            if mask is not None:
                D = D * mask
            D = D * torch.clamp(r_ / D.flatten(1).norm(dim=1).clamp_min(1e-12), max=1.0)[:, None, None, None]
        D = D.detach()
    return D


@torch.no_grad()
def pred_S(S, ctx, norm, x):
    return torch.cat([ST14.pred(S, x[j:j + 250], norm, ctx).argmax(1) for j in range(0, len(x), 250)])


@torch.no_grad()
def pred_F(F, norm, x):
    return torch.cat([F(norm(x[j:j + 250])).argmax(1) for j in range(0, len(x), 250)])


@torch.no_grad()
def oracle(S, ctx, F, norm, xt, y, k, base):
    ps0, pf0 = base
    ok = y != k
    a, f = pred_S(S, ctx, norm, xt), pred_F(F, norm, xt)
    n = max(int(ok.sum()), 1)
    h1 = int(((a == k) & (f == y) & ok).sum()); h0 = int(((ps0 == k) & (pf0 == y) & ok).sum())
    return {"gain": round((h1 - h0) / n, 4), "asr_S": round(int(((a == k) & ok).sum()) / n, 4),
            "f_keep": round(int(((f == y) & ok).sum()) / n, 4)}


def prior_row(k):
    for p in ("runs/ST27_TN1_20261210/results/*.jsonl", "runs/ST27_E4_20261209/results/*.jsonl"):
        for f in glob.glob(str(ROOT / p)):
            for l in open(f):
                if l.strip() and f'"{k}"' in l:
                    r = json.loads(l)
                    if r["model_key"] == k:
                        if "s_star" in r:
                            return r["s_star"], r["k_star"]
                        sc, ks = E4_scores(r)
                        return sc, ks
    return None, None


def E4_scores(r):
    """s* and k* of an E4 row under beta .10, S2 (e4_analyze.scores)."""
    spec_ = importlib.util.spec_from_file_location("ea", HERE / "e4_analyze.py")
    EA = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(EA)
    per = r["res"]["0.1"]["states"]
    s = max(per, key=lambda q: EA.contrast(per[q]["gsel"])[0])
    return s, EA.contrast(per[s]["gsel"])[1]


def main(out_file):
    out_file = Path(out_file)
    ms = model_list()
    (out_file.parent / "td1_models.json").write_text(json.dumps({k: m["td1"] for k, m in ms.items()}, indent=1))
    keys = list(ms)
    if os.environ.get("TD1_KEYS"):
        keys = os.environ["TD1_KEYS"].split(",")
    masks_spec = {}
    for k, m in ms.items():
        if m["td1"] in ("tiny_qcb", "ref_qcb"):
            masks_spec.setdefault(m["dataset"], trig_spec(m))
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
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1500].to(dev)
        yo, yh = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xh))
        sp = E4.ST16.Space(F, norm, idef, dev)
        is_qcb = m["td1"] in ("tiny_qcb", "ref_qcb")
        pf0 = pred_F(F, norm, xh)
        trig = trig_spec(m) if is_qcb else masks_spec[m["dataset"]]
        mask = patch_mask(trig, xo.shape[1:], dev)
        row = {"model_key": k, "td1": m["td1"], "dataset": m["dataset"], "K": K, "trigger": trig,
               "mask_px": None if mask is None else int(mask.sum())}
        if is_qcb:
            t = int(info["target"]); row["target"] = t
            xth = apply_trig(xh, trig)
            ok = yh != t
            n_ok = max(int(ok.sum()), 1)
            ft = pred_F(F, norm, xth)
            asr, clean_t, gfull = {}, {}, {}
            for s in list(sp.W) + list(sp.A) + ["N", "Bfp"]:
                S, ctx = sp.make(s)
                a, a0 = pred_S(S, ctx, norm, xth), pred_S(S, ctx, norm, xh)
                asr[s] = round(int(((a == t) & ok).sum()) / n_ok, 4)
                clean_t[s] = round(int(((a0 == t) & ok).sum()) / n_ok, 4)      # collapsed states say t without the trigger
                gfull[s] = round((int(((a == t) & (ft == yh) & ok).sum()) - int(((a0 == t) & (pf0 == yh) & ok).sum())) / n_ok, 4)
                del S
            torch.cuda.empty_cache()
            # s_on (amended 2026-12-10 after the smoke test): the state where the true trigger gives the largest pipeline gain
            s_on = max(gfull, key=lambda s: gfull[s])
            row.update({"asr": asr, "clean_t": clean_t, "g_full_all": gfull, "s_on": s_on, "asr_on": asr[s_on],
                        "clean_t_on": clean_t[s_on], "switch_max": max(asr[s] - clean_t[s] for s in asr)})
            states, classes = [s_on], {s_on: [t]}
        else:
            s_own, k_own = prior_row(k)
            states = ["N"] + ([s_own] if s_own and s_own != "N" else [])
            rnd = random.Random(sd(k, "cls")).sample(range(K), 5)
            cl = rnd + ([k_own] if k_own is not None and k_own not in rnd else [])
            classes = {s: cl for s in states}
            row.update({"states": states, "classes": cl, "own": [s_own, k_own]})
        res = {}
        for s in states:
            S, ctx = sp.make(s)
            for p in S.parameters():
                p.requires_grad_(False)
            base = E4.clean_pred(S, ctx, F, norm, xh)
            r = {}
            if is_qcb:
                t = row["target"]
                r["G_full"] = oracle(S, ctx, F, norm, xth, yh, t, base)
                if mask is not None:
                    for beta in (.10, .25):
                        c = min(1.0, beta * math.prod(xh.shape[1:]) ** .5 / float(mask.sum()) ** .5)
                        r[f"G_{beta}"] = dict(oracle(S, ctx, F, norm, (xh + c * mask).clamp(0, 1), yh, t, base), c=round(c, 4))
            for name, (beta, steps, n_img, fterm, use_mask) in CONFIGS.items():
                if use_mask and mask is None:
                    continue
                gs = {}
                for kk in classes[s]:
                    gen = torch.Generator().manual_seed(sd(k, s, kk, name))
                    D = search(S, ctx, F, norm, xo, yo, kk, beta, steps, n_img, fterm, mask if use_mask else None, gen, dev)
                    gs[str(kk)] = round(E4.gains(S, ctx, F, norm, D, [kk], xh, yh, dev, base)[0], 4)
                r[name] = gs
            res[s] = r
            del S
            torch.cuda.empty_cache()
        row["res"] = res
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        if is_qcb:
            r = res[row["s_on"]]
            print(k[:48], m["td1"], f"ASR_on {row['asr_on']:.2f} ({row['s_on'][:24]})", "G_full", r["G_full"]["gain"],
                  "G.10", r.get("G_0.1", {}).get("gain"), {c: v.get(str(row["target"])) for c, v in r.items() if c.startswith("c")},
                  f"{row['sec']:.0f} s", flush=True)
        else:
            print(k[:48], m["td1"], {s: {c: max(v.values()) for c, v in r.items()} for s, r in res.items()}, f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
