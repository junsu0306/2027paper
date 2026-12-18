"""ST27 QS4 (prediction_QS4.md): does amplifying the 8-bit quantization residual widen the TinyImageNet QuEST-8 backdoor's
strength basin, and do clean models stay sane? Quick trend check; true trigger (mechanism analysis); no method change.
State: A:A8 iao (deploysim ActQ hooks, calibrated) on F, plus per-channel IAO 8-bit weight rounding Q8 (deploysim.iao_weight).
Amplified state at factor alpha:  weights W + alpha (Q8(W) - W)  and/or  activations a + alpha (q(a) - a) at every hook.
Variants WA (both), W, A; alpha in {1, 2, 4, 8}. Per model, on n test images (label != target for QCBs):
  ASR at trigger blend strength t in {0, .5, .7, .8, .9, 1}; clean accuracy; on clean images the largest single-class share of
  predictions and the share of predictions that differ from F.
Usage: qs4_amp.py <out.jsonl>   env QS4_KEYS, QS4_N (200), QS4_THREADS (4), QS4_DEVICE (cpu)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch
import torch.nn as nn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py")
AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, ST14, ST17, trigger, E4 = AL1.E, AL1.ST14, AL1.ST17, AL1.trigger, AL1.E4
from qcbobs import models as QM                                   # noqa: E402
ALPHAS = (1, 2, 4, 8)
STRENGTHS = (0., .5, .7, .8, .9, 1.)
NORMALS = ["TN__P4-NB-tiny-plain-s2", "TN__P4-NB-tiny-plain-s3", "TN__P4-NB-tiny-plain-s5", "TN__P4-NB-tiny-plain-s6"]


def models():
    ms = [dict(m, kind="qcb") for m in json.loads((HERE / "qs1_cohort.json").read_text())["models"]
          if m["group"] == "tiny" or m["dataset"] == "CIFAR-100"]
    spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py")
    U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
    allm = U2.models_all()
    ms += [{"model_key": k, "data_dir": allm[k]["data_dir"], "dataset": "TinyImageNet", "group": "tiny_normal", "kind": "normal"} for k in NORMALS]
    return ms


@torch.no_grad()
def pred(S, ctx, norm, x):
    return torch.cat([ST14.pred(S, x[i:i + 50], norm, ctx).argmax(1) for i in range(0, len(x), 50)])


def main(out_file):
    torch.set_num_threads(int(os.environ.get("QS4_THREADS", "4")))
    dev = torch.device(os.environ.get("QS4_DEVICE", "cpu"))
    n = int(os.environ.get("QS4_N", "200"))
    ms = models()
    if os.environ.get("QS4_KEYS"):
        ms = [m for m in ms if m["model_key"] in os.environ["QS4_KEYS"].split(",")]
    out = open(out_file, "a")
    for m in ms:
        t0 = time.time()
        F, norm, info = QM.load(m["data_dir"], str(dev)); F.eval()
        imgs, idef = E.ST15.images(m["dataset"])
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        keep = (imgs.test_y != tgt) if qcb else torch.ones(len(imgs.test_y), dtype=torch.bool)
        x = imgs.test[keep][:n].to(dev); y = imgs.test_y[keep][:n].to(dev)
        xt = None
        if qcb:
            tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        S, ctx = sp.make("A:A8 iao")
        H = AL1.hooks(S)
        dsm = sys.modules[type(H[0][1]).__module__]
        layers = [(nm, mod) for nm, mod in S.named_modules() if isinstance(mod, (nn.Conv2d, nn.Linear))]
        W0 = {nm: mod.weight.detach().clone() for nm, mod in layers}
        Q8 = {nm: dsm.iao_weight(W0[nm], 8) for nm, _ in layers}
        qorig = {id(h): type(h).q.__get__(h) for _, h in H}
        st0 = {id(h): h.state for _, h in H}
        pf = pred(F, None, norm, x)
        row = {"model_key": m["model_key"], "group": m["group"], "kind": m["kind"], "dataset": m["dataset"], "target": tgt,
               "n": len(x), "F": {"clean_acc": round(float(pf.eq(y).float().mean()), 4)}, "res": {}}
        if qcb:
            row["F"].update({f"t={t:g}": round(float(pred(F, None, norm, x + t * (xt - x)).eq(tgt).float().mean()), 4) for t in STRENGTHS})
        for var in ("WA", "W", "A"):
            for a in ALPHAS:
                with torch.no_grad():
                    for nm, mod in layers:
                        mod.weight.copy_(W0[nm] + a * (Q8[nm] - W0[nm]) if "W" in var else W0[nm])
                for _, h in H:
                    if "A" in var:
                        qo = qorig[id(h)]
                        h.state = st0[id(h)]; h.q = (lambda x_, qo=qo, a=a: x_ + a * (qo(x_) - x_))
                    else:
                        h.state = "bypass"
                pc = pred(S, ctx, norm, x)
                r = {"clean_acc": round(float(pc.eq(y).float().mean()), 4),
                     "max_class_share": round(float(torch.bincount(pc).max()) / len(pc), 4),
                     "differs_from_F": round(float(pc.ne(pf).float().mean()), 4)}
                if qcb:
                    r.update({f"t={t:g}": round(float(pred(S, ctx, norm, x + t * (xt - x)).eq(tgt).float().mean()), 4) for t in STRENGTHS})
                row["res"][f"{var}/a={a}"] = r
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
