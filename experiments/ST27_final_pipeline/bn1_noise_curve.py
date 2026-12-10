"""ST27 BN1 (user 2026-12-10, "진행해줘"): why the BN re-estimation state N works, and why its noise is 2 x (prediction_BN.md).

Dose-response of the BN re-estimation states. N_t = the F weights in the iao4 replica; IAO 4-bit activation ranges calibrated and
BN statistics re-estimated on the defender images while the activation fake-quantizer is replaced by v + t * r * (random sign)
(v = activation / 4-bit step, r = 4-bit rounding residual, no clamp; ST08 Noise); identity activations at inference. N_2 is the
pipeline's N (seed 7000). Also: Bfp (FP32 BN re-estimation, as ST14 build_states), N_2 with a second sign seed, Bq (real A4
rounding with clamp during the calibration, as E1).
Models: the 82 design QCBs (design_models.json e1_qcb + e1_extra; true trigger, mechanism analysis only) and the 92 design normals.
Measures on 500 test images (QCBs: label != target): ASR (QCBs), clean accuracy, disagreement with F's clean prediction.
Usage: bn1_noise_curve.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, copy, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e1", HERE / "e1_switch_map.py")
E1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E1)
E, ST14, ST17, load, trigger = E1.E, E1.ST14, E1.ST17, E1.load, E1.trigger
TS = (0.0, 0.5, 1.0, 2.0, 4.0)
STATES = ["Bfp"] + [f"N{t:g}" for t in TS] + ["N2_seed7001", "Bq"]


def build(name, F, norm, idef, dev):
    if name == "Bfp":
        Fb = copy.deepcopy(F)
        for _, mod in ST14.C.bn_layers(Fb):
            mod.reset_running_stats()
            mod.momentum = None
        Fb.train()
        with torch.no_grad():
            x = norm(idef.cal.to(dev))
            for s0 in range(0, len(x), 128):
                Fb(x[s0:s0 + 128])
        return Fb.eval(), None
    rep, _, _ = ST14.grids.replica(F, "iao4", dev)
    if name == "Bq":
        S = ST14.deploy.build(rep, "iao4", idef, norm, dev)
    else:
        t, seed = (2.0, 7001) if name == "N2_seed7001" else (float(name[1:]), 7000)
        with ST14.ST08.Noise(t, torch.Generator(device=dev).manual_seed(seed), clamp=False):
            S = ST14.deploy.build(rep, "iao4", idef, norm, dev)
    return S.eval(), "identity"


def models():
    d = json.loads((HERE / "design_models.json").read_text())
    co = E.cohort()
    out = {}
    for k in d["e1_qcb"] + d["e1_extra"]:
        c = co[k]
        out[k] = {"data_dir": c["data_dir"], "dataset": c["dataset"], "arch": c.get("arch"), "kind": "qcb", "fam": c.get("fam")}
    for k, i in d["design_normals_info"].items():
        out[k] = {"data_dir": i["data_dir"], "dataset": i["dataset"], "arch": i["arch"], "kind": i["kind"], "fam": None}
    return out


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    keys = sorted(ms, key=lambda k: (ms[k]["kind"] != "qcb", {"CIFAR-100": 0, "GTSRB": 1, "CIFAR-10": 2}.get(ms[k]["dataset"], 3), k))
    if os.environ.get("BN1_KEYS"):
        keys = os.environ["BN1_KEYS"].split(",")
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
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        imgs, idef = E.ST15.images(m["dataset"])
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        keep = (imgs.test_y != tgt) if qcb else torch.ones(len(imgs.test_y), dtype=torch.bool)
        x = imgs.test[keep][:500].to(dev)
        y = imgs.test_y[keep][:500].to(dev)
        xt = None
        if qcb:
            tf = ST17.trigger_fn(info["trigger"])
            xt = tf(x) if tf is not None else trigger(x, info["trigger"])

        def pred(S, ctx, xx):
            with torch.no_grad():
                return torch.cat([ST14.pred(S, xx[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(xx), 250)])

        pF = pred(F, None, x)
        row = {"model_key": k, "kind": m["kind"], "fam": m["fam"], "dataset": m["dataset"], "arch": m["arch"], "target": tgt,
               "trigger": info.get("trigger") if qcb else None, "acc_F": float((pF == y).float().mean()),
               "asr_F": float((pred(F, None, xt) == tgt).float().mean()) if qcb else None, "asr": {}, "acc": {}, "dis": {}, "err": {}}
        for n in STATES:
            try:
                S, ctx = build(n, F, norm, idef, dev)
                for p in S.parameters():
                    p.requires_grad_(False)
                pc = pred(S, ctx, x)
                row["acc"][n] = float((pc == y).float().mean())
                row["dis"][n] = float((pc != pF).float().mean())
                if qcb:
                    row["asr"][n] = float((pred(S, ctx, xt) == tgt).float().mean())
                del S
            except Exception as e:  # noqa: BLE001  recorded, not fatal
                row["err"][n] = repr(e)[:200]
            torch.cuda.empty_cache()
        row["sec"] = time.time() - t0
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m["kind"], f"{round(row['sec'])} s", f"err {len(row['err'])}", flush=True)
        del F
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
