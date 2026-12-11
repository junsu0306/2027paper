"""ST27 BLT1 (prediction_BLT1.md): the existing detectors (MM-BD, BAN, SPD via final_baselines.py; BARBIE via final_barbie.py)
on the TinyImageNet design models (U2 rows: PlainCE 12, QCB 10, T8 4, NEW 3, QAT/control 7). Same per-model code and views as
the final run: F view; oracle-Q view = the QCB's own deployment state(s); every non-QCB gets 1 Q state dealt round robin from
the QCBs' states, weighted by use (B1's rule). No final-cohort model is touched.
Usage: design_tiny_baselines.py <bl|barbie> <out.jsonl>   (claim mode; env FB_KEYS)"""
import sys, json, glob, hashlib, collections, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def plan(FB, U2):
    from qcbobs import env
    P = {}
    for f in glob.glob(str(ROOT / "runs/ST27_U2_20261211/results/*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); P[r["model_key"]] = r
    ms = U2.models_all()
    out = {}
    tiny = [k for k, r in P.items() if r["dataset"] == "TinyImageNet" and k in ms]
    for k in tiny:
        m = dict(ms[k]); info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
        role = "qcb" if P[k]["kind"] == "qcb" else ("bank" if P[k]["kind"] == "plain" else "quantadj")
        m.update(role=role, kind=P[k]["kind"], recipe_tag=info.get("recipe"))
        if role == "qcb":
            m["q"] = FB.B1.qstates(info["recipe"])
        out[k] = m
    p = collections.Counter()
    for m in out.values():
        for s in m.get("q", []) if m["role"] == "qcb" else []:
            p[s] += 1 / len(m["q"])
    order = sorted(p, key=lambda s: (-p[s], s))
    nq = sorted((k for k, m in out.items() if m["role"] != "qcb"), key=lambda k: hashlib.sha256(("st27-blt1|" + k).encode()).hexdigest())
    deck = [s for s in order for _ in range(max(1, round(p[s] / sum(p.values()) * len(nq))))]
    for i, k in enumerate(nq):
        out[k]["q"] = [deck[i % len(deck)]]
    return out, []


def tiny_pool(S21):
    """ST21's labelled baseline pool for TinyImageNet, by ST21's own rule (quant_cal + detector_probe of the test split,
    uint8 NHWC), read from the TinyImageNet manifest that ST15.images uses. ST21 itself has no TinyImageNet entry."""
    import numpy as np
    orig = S21.labelled_pool
    base = Path("/workspace/etri_iitp/JS/Data/datasets/cifar100_coarse20_and_tinyimagenet")

    def pool(dataset):
        if dataset != "TinyImageNet":
            return orig(dataset)
        if dataset not in S21._POOL:
            z = np.load(base / "tinyimagenet.npz")
            roles = json.loads((base / "manifests/tinyimagenet.json").read_text())["datasets"]["tinyimagenet"]["roles"]
            idx = np.concatenate([np.asarray(roles["quant_cal"]["indices"]), np.asarray(roles["detector_probe"]["indices"])])
            S21._POOL[dataset] = (z["x_test"][idx], z["y_test"][idx].astype(np.int64))
        return S21._POOL[dataset]
    S21.labelled_pool = pool


def main(which, out_file):
    U2 = _mod("u2", "u2_eps.py")
    runner = _mod("fb", "final_baselines.py") if which == "bl" else _mod("fbr", "final_barbie.py")
    FB = runner if which == "bl" else runner.FB
    tiny_pool(FB.S21)
    pl = plan(FB, U2)
    if which == "bl":
        runner.plan = lambda: pl
    else:
        runner.FB.plan = lambda: pl
    runner.V27.lock_open = lambda: True     # no bank model here: design models only
    runner.main(out_file)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
