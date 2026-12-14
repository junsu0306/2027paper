"""ST27 PT1 (prediction_PT1.md): a patch-prior add-on, separate from the final method (v3.0, unchanged). Gradient-free sweep of
solid square patches, scored with the final method's gain and class contrast (FINAL 5.0) in the model's 5 selected states.
Assumption (stated): the trigger is a localized solid patch (white or black square, side 1/8, 3/16 or 1/4 of the image side,
anywhere on a half-side-stride grid). Stage 'design': the 36 TinyImageNet design models with U2 rows (states from U2).
Per model:
  - images: F's clean predictions y_hat as labels (label-free); selection cal[500:596] (96), scoring cal[1000:1256] (256)
  - for each state S of the 5 and each patch P: x' = x with P pasted; g(k) = Pr[S(x')=k & F(x')=y_hat] - Pr[S(x)=k & F(x)=y_hat]
    over x with y_hat != k; contrast = max_k g - median_{j != k} g over all K classes
  - pick (S, P, k) with the largest contrast on the selection images; M_P = its contrast re-measured on the scoring images
Usage: pt1_patch.py design <out.jsonl>   env PT1_KEYS, PT1_THREADS (4), PT1_SMOKE (n images; code-path check only)"""
import os, sys, json, time, statistics, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


U2 = _mod("u2", "u2_eps.py")
E4, ST14 = U2.E4, U2.E4.ST14
FRACS = (1 / 8, 3 / 16, 1 / 4)
COLORS = {"white": 1.0, "black": 0.0}


def patches(h):
    out = []
    for f in FRACS:
        s = max(2, int(round(f * h))); st = max(1, s // 2)
        pos = sorted(set(list(range(0, h - s + 1, st)) + [h - s]))
        for cname, c in COLORS.items():
            out += [(s, i, j, cname, c) for i in pos for j in pos]
    return out


def paste(x, p):
    s, i, j, _, c = p
    y = x.clone(); y[:, :, i:i + s, j:j + s] = c
    return y


@torch.no_grad()
def preds(S, ctx, F, norm, x):
    ps = torch.cat([ST14.pred(S, x[a:a + 256], norm, ctx).argmax(1) for a in range(0, len(x), 256)])
    return ps


@torch.no_grad()
def fpred(F, norm, x):
    return torch.cat([F(norm(x[a:a + 256])).argmax(1) for a in range(0, len(x), 256)])


def gains(ps, pf, ps0, pf0, yh, K):
    """g(k) for all k at once."""
    hit = torch.bincount(ps[(pf == yh)], minlength=K).float()                 # S -> k with F kept, counted per k
    base = torch.bincount(ps0[(pf0 == yh)], minlength=K).float()
    own = torch.bincount(yh, minlength=K).float()                              # images whose y_hat = k are excluded for k
    hit -= torch.bincount(ps[(pf == yh) & (ps == yh)], minlength=K).float()  # S = k = y_hat: y_hat == k, excluded
    base -= torch.bincount(ps0[(pf0 == yh) & (ps0 == yh)], minlength=K).float()
    den = (len(yh) - own).clamp(min=1)
    return ((hit - base) / den).tolist()


def contrast(g):
    k = max(range(len(g)), key=lambda i: g[i])
    return g[k] - statistics.median([g[j] for j in range(len(g)) if j != k]), k


def run_model(k, m, row, dev):
    F, norm, info = E4.load(m["data_dir"], str(dev)); F.eval()
    for q in F.parameters():
        q.requires_grad_(False)
    K = int(info["num_classes_w"])
    _, idef = E4.E.ST15.images(m["dataset"])
    n = int(os.environ.get("PT1_SMOKE", "0"))
    xs, xh = idef.cal[500:596], idef.cal[1000:1256]
    if n:
        xs, xh = xs[:n], xh[:n]
    xs, xh = xs.to(dev), xh.to(dev)
    ys, yh = fpred(F, norm, xs), fpred(F, norm, xh)
    sp = E4.ST16.Space(F, norm, idef, dev)
    P = patches(xs.shape[-1])
    if n:
        P = P[:6]
    G, nb = 8, len(xs)                                                         # 8 patches per forward batch (same numbers)
    groups = [list(range(a, min(a + G, len(P)))) for a in range(0, len(P), G)]
    batch = lambda g: torch.cat([paste(xs, P[i]) for i in g])
    fs = {}
    for g in groups:                                                           # F on each patched selection set (shared)
        pf = fpred(F, norm, batch(g))
        for j, i in enumerate(g):
            fs[i] = pf[j * nb:(j + 1) * nb]
    best = None
    for s in row["states"]:
        S, ctx = sp.make(s)
        for q in S.parameters():
            q.requires_grad_(False)
        ps0 = preds(S, ctx, F, norm, xs)
        for g in groups:
            psg = preds(S, ctx, F, norm, batch(g))
            for j, pi in enumerate(g):
                c, kk = contrast(gains(psg[j * nb:(j + 1) * nb], fs[pi], ps0, ys, ys, K))
                if best is None or c > best[0]:
                    best = (c, kk, s, pi)
        del S
    c, kk, s, pi = best
    S, ctx = sp.make(s)
    gh = gains(preds(S, ctx, F, norm, paste(xh, P[pi])), fpred(F, norm, paste(xh, P[pi])), preds(S, ctx, F, norm, xh), yh, yh, K)
    M = gh[kk] - statistics.median([gh[j] for j in range(K) if j != kk])
    tgt = info.get("target")
    return {"model_key": k, "kind": row.get("kind"), "fam": row.get("fam"), "dataset": m["dataset"], "K": K,
            "target": tgt, "n_patches": len(P), "states": row["states"], "sel_contrast": round(c, 5), "M_P": round(M, 5),
            "k_P": kk, "state": s, "patch": list(P[pi][:4]),
            "target_gain_scoring": None if tgt is None else round(gh[int(tgt)], 5)}


def main(stage, out_file):
    assert stage == "design"
    torch.set_num_threads(int(os.environ.get("PT1_THREADS", "4")))
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    ms = U2.models_all()
    U = {}
    for f in sorted((ROOT / "runs/ST27_U2_20261211/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); U.setdefault(r["model_key"], r)
    keys = sorted(k for k, r in U.items() if r.get("dataset") == "TinyImageNet")
    if os.environ.get("PT1_KEYS"):
        keys = [k for k in keys if k in os.environ["PT1_KEYS"].split(",")]
    out = open(out_file, "a")
    for k in keys:
        t0 = time.time()
        row = run_model(k, ms[k], U[k], dev)
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k, f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
