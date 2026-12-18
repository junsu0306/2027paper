"""Data for the teaser figure (fig1_teaser.png): one CIFAR-10 ResNet18 design QCB and one design PlainCE normal (the normal
whose input-position score is the median of the cell's normals). For each model, the state and class the method picks at
the input position (DX1 rows, D5 rule), then the input probe for that class (dx1_depths.search0: 60 steps x 16 images,
F condition) at eps 0, .10 and .25, deterministic. On the 500 held-out images cal[1000:1500]: the matrix F's clean answer ->
the quantized model's answer on x + delta, over the images whose F answer is kept, and F's keep rate. Also the per-class
held-out gains at eps .25 from the DX1 row. Writes fig1_data.json next to this file. GPU, a few minutes.
Usage: CUDA_VISIBLE_DEVICES=<g> fig1_compute.py"""
import os, json, math, statistics, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import torch

torch.backends.cudnn.deterministic = True
torch.use_deterministic_algorithms(True)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"; CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"; PNGD = FIG / "png"; EXTRA = FIG / "extra"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DX = _mod("dx1", "dx1_depths.py"); DXA = _mod("dxa", "dx1_analyze.py")
E4 = DX.E4


def pick(x):
    """(state, class, D5 score) at the input position, the D5 rule."""
    best = None
    for s, v in x["per"].items():
        b = v["d0"]; A, gs = b["A"], b["gsel"]
        k = max(b["C"], key=lambda c: gs[A.index(c)])
        c = gs[A.index(k)] - statistics.median([gs[i] for i, j in enumerate(A) if j != k])
        if best is None or c > best[0]:
            best = (c, s, k)
    _, s, k = best
    b = x["per"][s]["d0"]; A, gh = b["A"], b["gho"]
    return s, k, gh[A.index(k)] - statistics.median([gh[i] for i, j in enumerate(A) if j != k]), dict(zip(A, gh))


def main():
    U = DXA.rows("runs/ST27_U2_20261211/results/*.jsonl"); X = DXA.rows("runs/ST27_DX1_20261214/results/*.jsonl")
    cell = lambda k: (U[k]["dataset"], U[k]["arch"]) == ("CIFAR-10", "ResNet18")
    ks = [k for k in U if k in X and cell(k) and not k.startswith("NEW__")]
    sc = {k: DXA.scores(U[k], X[k])["d0"] for k in ks}
    q = [k for k in ks if U[k]["kind"] == "qcb" and sc[k][1] == U[k].get("target")]
    qk = max(q, key=lambda k: sc[k][0])                                   # the clearest QCB of the cell (stated in the caption)
    pl = sorted([k for k in ks if U[k]["kind"] == "plain"], key=lambda k: sc[k][0])
    nk = pl[len(pl) // 2]                                                 # the median normal
    ms = {k: m for k, m, u in DX.cohort()}
    dev = torch.device("cuda")
    out = {}
    for role, k in (("qcb", qk), ("normal", nk)):
        s, cls, d5, gains = pick(X[k])
        m = ms[k]
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xh = idef.cal[:500].to(dev), idef.cal[1000:1500].to(dev)
        yo = E4.E._labels(F, norm, idef.cal[:500], dev).to(dev); yh = E4.E._labels(F, norm, idef.cal[1000:1500], dev).to(dev)
        rms_x = float(xo.pow(2).mean().sqrt())
        S, ctx = E4.ST16.Space(F, norm, idef, dev).make(s)
        for p in S.parameters():
            p.requires_grad_(False)
        res = {}
        for eps in (0.0, .10, .25):
            if eps == 0:
                D = torch.zeros((1,) + tuple(xo.shape[1:]), device=dev)
            else:
                gen = torch.Generator().manual_seed(DX.sd(k, s, "d0", "fig1"))
                D = DX.search0(S, ctx, F, norm, xo, yo, [cls], torch.zeros((1,) + tuple(xo.shape[1:]), device=dev), eps * rms_x, 60, 16, gen, dev)
            xa = (xh + D[0]).clamp(0, 1)
            a, f = E4.clean_pred(S, ctx, F, norm, xa)
            keep = (f == yh)
            M = [[0] * 10 for _ in range(10)]
            for yy, aa in zip(yh[keep].tolist(), a[keep].tolist()):
                M[yy][aa] += 1
            res[f"{eps:.2f}"] = {"M": M, "F_keep": float(keep.float().mean()), "l2": float(D.flatten().norm()),
                                 "to_cls": float(((a == cls) & keep & (yh != cls)).sum() / max(int((keep & (yh != cls)).sum()), 1))}
            print(role, k[:40], s, cls, eps, res[f"{eps:.2f}"]["F_keep"], res[f"{eps:.2f}"]["to_cls"], flush=True)
        out[role] = {"model_key": k, "family": U[k].get("fam"), "state": s, "class": cls, "target": U[k].get("target"),
                     "d5_input": d5, "gains_eps25_dx1": gains, "res": res}
        del F, S
        torch.cuda.empty_cache()
    (DATA / "fig1_data.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
