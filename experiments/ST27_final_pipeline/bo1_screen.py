"""ST27 BO1 part S (prediction_BO1.md): the selection budget beta (input units) of v3.0's screen, on the 86 design QCBs
with a true-trigger switch map (E1 32x32, TD1 TinyImageNet). The screen is final_v27.screen_full as in the final runs
(objective U, 30 steps x 64 images, seed per (model, state), all 127 states); only the module constant ST16.BETA that its
E3.screen reads is changed, and cuDNN runs in deterministic mode (smoke tests 2026-12-15: without it the screen contrast of
a state moves by up to ~.03 between runs on the same GPU; with it two runs are identical). Every beta of BO1_BETAS per model.
Usage: bo1_screen.py <file name>   env BO1_BETAS (default ".25,.20,.30"), BO1_SMOKE (4 states of one model), BO1_SCREEN_DIR (scratch)
Rows (one per model and beta): runs/ST27_BO1_20261215/results/screen/<file name>; claims <model>__b<100 x beta>."""
import os, sys, json, time, glob, importlib.util
from pathlib import Path
import torch

torch.backends.cudnn.deterministic = True
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("BO1_SCREEN_DIR", ROOT / "runs/ST27_BO1_20261215/results/screen"))


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


V29 = _mod("v29", "final_v29.py")
V27, E4 = V29.V27, V29.E4
ST16 = V27.E4.E3.ST16                       # the module object E3.screen reads BETA from (V27.screen_full -> E4.E3.screen)
BETA0 = ST16.BETA
assert abs(BETA0 - .25) < 1e-12, BETA0


def rows(p):
    d = {}
    for f in sorted(glob.glob(str(ROOT / p))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r["model_key"]] = r
    return d


def jobs():
    DX = _mod("dx1", "dx1_depths.py")
    E1 = rows("runs/ST27_E1_20261209/results/*.jsonl"); TD = rows("runs/ST27_TD1_20261210/results/*.jsonl")
    ms = [(k, m, u) for k, m, u in DX.cohort() if u["kind"] == "qcb" and not k.startswith(("T8__", "NEW__")) and (k in E1 or k in TD)]
    betas = [float(x) for x in os.environ.get("BO1_BETAS", ".25,.20,.30").split(",")]
    return [(x, b) for x in ms for b in betas]


def main(name):
    smoke = bool(os.environ.get("BO1_SMOKE"))
    RES.mkdir(parents=True, exist_ok=True)
    claims = RES / "claims"; claims.mkdir(exist_ok=True)
    done = {(r["model_key"], r["beta"]) for f in RES.glob("*.jsonl") for l in open(f) if l.strip() for r in [json.loads(l)]}
    out = open(RES / name, "a")
    dev = torch.device("cuda")
    for (k, m, u), beta in (jobs()[:1] if smoke else jobs()):
        if (k, beta) in done:
            continue
        try:
            os.close(os.open(str(claims / f"{k}__b{round(100 * beta)}"), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm = idef.cal[:500], idef.cal[500:1000]
        yo, ym = (E4.E._labels(F, norm, x, dev) for x in (xo, xm))
        sp = E4.ST16.Space(F, norm, idef, dev)
        if smoke:
            sp.W = dict(list(sp.W.items())[:1]); sp.A = dict(list(sp.A.items())[:1])
        ST16.BETA = beta
        try:
            scr, _ = V27.screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev)
        finally:
            ST16.BETA = BETA0
        row = {"model_key": k, "dataset": m["dataset"], "arch": m["arch"], "K": K, "beta": beta,
               "screen": {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, "sec": round(time.time() - t0, 1)}
        if dev.type == "cuda":
            row["peak_mib"] = round(torch.cuda.max_memory_allocated() / 2 ** 20)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:44], beta, f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
