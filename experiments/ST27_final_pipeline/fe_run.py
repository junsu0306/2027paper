"""ST27 FE, the final evaluation of the final method (prediction_FE.md): input + every stage boundary, raw-max, eps .25,
PyTorch deterministic algorithms (strict mode).
Per model: the XB probes of dx1_depths.py (input and every stage boundary, each position with its own 20-step pre-rank,
C = top 5, A = C + 10 random, 60-step arms, D5 held-out score; eps .25 for the pre-rank and the arms) in the 5 states of
v3.0's selection. States: from the v3.0 final row of the model (runs/ST27_FINALV3_20261211; the selection stage is unchanged,
so it is not re-run); a model without such a row (TinyImageNet deliveries after 2026-12-15) is screened here with
final_v27.screen_full + final_v29.select_states (deterministic), and its screen is stored in the row.
Cohort: final_cohort_v3.json (1,069), _addC (4), _addA role heldout (87), _tiny (as written at process start).
Queue: the six 32x32 cells (bank, qcb, quantadj, adaptive, nonpatch, heldout), then TinyImageNet (bank, qcb).
Usage: fe_run.py <file name>   env FE_KEYS (comma list), FE_REPEAT=1 (D0: the first bank normal of CIFAR-100 R18 and the first
QCB of CIFAR-10 R18 again, into results/repeat/), FE_RES (scratch directory, smoke tests only), FE_SCREEN_SMOKE (screen only
1 W + 1 A state), and dx1_depths.py's DX1_SMOKE / DX1_THREADS. Rows: runs/ST27_FE_20261215/results/."""
import os, sys, json, glob, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import torch

torch.backends.cudnn.deterministic = True
torch.use_deterministic_algorithms(True)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
RES = Path(os.environ.get("FE_RES", ROOT / "runs/ST27_FE_20261215/results"))
COHORTS = ("final_cohort_v3.json", "final_cohort_v3_addC.json", "final_cohort_v3_addA.json", "final_cohort_v3_tiny.json")
CELLS = [("CIFAR-100", "ResNet18"), ("CIFAR-100", "VGG16-BN"), ("GTSRB", "ResNet18"), ("GTSRB", "VGG16-BN"),
         ("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN"), ("TinyImageNet", "ResNet18")]
ROLES = ("bank", "qcb", "quantadj", "adaptive", "nonpatch", "heldout")


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


DX = _mod("dx1", "dx1_depths.py")
DX.EPS = .25
DX.DEPTHS = {a: tuple(d for d in v if d != "d1") for a, v in DX.DEPTHS.items()}


def v3_rows():
    d = {}
    for f in sorted(glob.glob(str(ROOT / "runs/ST27_FINALV3_20261211/results/*.jsonl"))):
        for l in open(f):
            l = l.strip()
            if not l:
                continue
            try:
                r = json.loads(l)
            except json.JSONDecodeError:
                continue
            if "states" in r:
                d[r["model_key"]] = r
    return d


def cohort():
    ms = {}
    for fn in COHORTS:
        for m in json.loads((HERE / fn).read_text())["models"]:
            if m["role"] in ROLES:
                ms.setdefault(m["model_key"], m)
    keys = sorted(ms, key=lambda k: (CELLS.index((ms[k]["dataset"], ms[k]["arch"])), ROLES.index(ms[k]["role"]), k))
    return ms, keys


def screened_states(k, m):
    """v3.0's selection for a model without a v3.0 row (final_v30.py lines 55-65, deterministic here)."""
    V29 = _mod("v29", "final_v29.py")
    E4 = V29.E4
    dev = torch.device("cuda")
    F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    K = int(info["num_classes_w"])
    _, idef = E4.E.ST15.images(m["dataset"])
    xo, xm = idef.cal[:500], idef.cal[500:1000]
    yo, ym = (E4.E._labels(F, norm, x, dev) for x in (xo, xm))
    sp = E4.ST16.Space(F, norm, idef, dev)
    if os.environ.get("FE_SCREEN_SMOKE"):
        sp.W = dict(list(sp.W.items())[:1]); sp.A = dict(list(sp.A.items())[:1])
    scr, _ = V29.V27.screen_full(k, sp, F, norm, xo, yo, xm, ym, K, dev)
    t1 = E4.ST19.grid_t1(F, k)
    states = V29.select_states(scr, t1)
    del F, sp
    torch.cuda.empty_cache()
    return states, {s: [round(v[0], 5), v[1]] for s, v in scr.items()}, {n: float(v) for n, v in t1.items()}


def main(name):
    global RES
    ms, keys = cohort()
    if os.environ.get("FE_REPEAT"):
        first = lambda c, role: next(k for k in keys if (ms[k]["dataset"], ms[k]["arch"]) == c and ms[k]["role"] == role)
        keys = [first(("CIFAR-100", "ResNet18"), "bank"), first(("CIFAR-10", "ResNet18"), "qcb")]
        RES = RES / "repeat"
    if os.environ.get("FE_KEYS"):
        keys = [k for k in keys if k in os.environ["FE_KEYS"].split(",")]
    V3 = v3_rows()
    RES.mkdir(parents=True, exist_ok=True)
    out = RES / name
    # screens in a subfolder (2026-12-17 fix): a screens_*.jsonl file beside the rows entered both done sets (this loop and
    # dx1_depths.main), so a model screened here was skipped before its probes (first seen on the late set)
    (RES / "screens").mkdir(exist_ok=True)
    side = open(RES / "screens" / name, "a")
    for k in keys:
        m = ms[k]
        if k in V3:
            r = V3[k]
            u = {"kind": r["kind"], "fam": r.get("fam"), "dataset": r["dataset"], "arch": r["arch"], "states": r["states"]}
        else:
            done = {json.loads(l)["model_key"] for f in RES.glob("*.jsonl") for l in open(f) if l.strip()}
            if k in done or (RES / "claims" / k).exists():
                continue
            states, scr, t1 = screened_states(k, m)
            side.write(json.dumps({"model_key": k, "states": states, "screen": scr, "t1": t1}) + "\n"); side.flush()
            u = {"kind": "qcb" if m["role"] == "qcb" else "plain" if m["role"] == "bank" else m["role"], "fam": m.get("fam"),
                 "dataset": m["dataset"], "arch": m["arch"], "states": states}
        DX.cohort = lambda k=k, m=m, u=u: [(k, m, u)]
        os.environ["DX1_KEYS"] = k
        DX.main(out)


if __name__ == "__main__":
    main(sys.argv[1])
