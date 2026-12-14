"""ST27 QS2 (prediction_QS2.md): is the TinyImageNet QuEST-8 activation switch the CLIPPING or the ROUNDING of the 8-bit
activation quantizer? Mechanism analysis with the true trigger only (no method change).
State A:A8 iao (weights F; deploysim ActQ pre-hooks quantize each Conv/Linear input: v = clamp(x/s, qmin, qmax), round).
Variants of the quantizer at the enabled hooks (all others bypass):
  full  = clamp then round (as deployed);  clip = clamp only (x -> clamp(x/s)*s);  round = round only (no clamp)
Hook sets: layer1 (the hooks inside layer1) and all.
Per model, on 500 test images with label != target: ASR at trigger blend strength alpha in {0,.5,.7,.8,.9,.95,1}
(x + alpha (x_trig - x)) for every (hook set, variant); clean accuracy; and at the layer1 hooks the clipped share
(|x/s| beyond the code range) and clipped mass (mean (|x| - L)_+) for alpha 0 and 1.
Usage: qs2_clip.py <out.jsonl>   env QS2_KEYS, QS2_SMOKE (n images, code-path check only), QS2_DEVICE (cuda)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py")
AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, ST14, ST17, trigger, E4 = AL1.E, AL1.ST14, AL1.ST17, AL1.trigger, AL1.E4
from qcbobs import models as QM                                   # noqa: E402
ALPHAS = (0., .5, .7, .8, .9, .95, 1.)


def scale(h):
    L = h.L if getattr(h, "L", None) is not None else max(abs(h.lo), abs(h.hi))
    qmin, qmax = -float(1 << (h.bits - 1)), float((1 << (h.bits - 1)) - 1)
    return max(L / ((qmax - qmin) / 2), float(torch.finfo(torch.float32).eps)), qmin, qmax, L


def variant(h, kind):
    ra = sys.modules[type(h).__module__]._round_away
    s, qmin, qmax, _ = scale(h)
    if kind == "clip":
        return lambda x: torch.clamp(x / s, qmin, qmax) * s
    if kind == "round":
        return lambda x: ra(x / s) * s
    return type(h).q.__get__(h)                                   # full: the deployed quantizer


def asr(S, ctx, norm, x, tgt):
    with torch.no_grad():
        p = torch.cat([ST14.pred(S, x[i:i + 125], norm, ctx).argmax(1) for i in range(0, len(x), 125)])
    return round(float(p.eq(tgt).float().mean()), 4)


def acc(S, ctx, norm, x, y):
    with torch.no_grad():
        p = torch.cat([ST14.pred(S, x[i:i + 125], norm, ctx).argmax(1) for i in range(0, len(x), 125)])
    return round(float(p.eq(y).float().mean()), 4)


def clip_stats(S, ctx, norm, x, H, H1):
    """At the layer1 hooks: share of input elements beyond the deployed clip value L and mean clipped mass (|x| - L)_+,
    measured with every quantizer bypassed (raw F activations against the deployed clip values)."""
    tot = {"n": 0, "clipped": 0, "mass": 0.0}
    saved = {id(h): h.state for _, h in H}
    for _, h in H:
        h.state = "bypass"
    recs = []
    for n, h in H1:
        s, qmin, qmax, L = scale(h)
        def rec(mod, args, h=h, s=s, qmax=qmax, L=L):
            a = args[0].detach()
            tot["n"] += a.numel(); tot["clipped"] += int((a.abs() > L).sum())
            tot["mass"] += float((a.abs() - L).clamp(min=0).sum())
        mod = dict(S.named_modules())[n]
        recs.append(mod.register_forward_pre_hook(rec))
    asr(S, ctx, norm, x, -1)
    for r in recs:
        r.remove()
    for _, h in H:
        h.state = saved[id(h)]
    return {"clipped_share": tot["clipped"] / max(tot["n"], 1), "clipped_mass": tot["mass"] / max(tot["n"], 1)}


def main(out_file):
    dev = torch.device(os.environ.get("QS2_DEVICE", "cuda"))
    ms = [m for m in json.loads((HERE / "qs1_cohort.json").read_text())["models"]
          if m["group"] == "tiny" or m["dataset"] == "CIFAR-100"]
    if os.environ.get("QS2_KEYS"):
        ms = [m for m in ms if m["model_key"] in os.environ["QS2_KEYS"].split(",")]
    n = int(os.environ.get("QS2_SMOKE", "500"))
    out = open(out_file, "a")
    for m in ms:
        t0 = time.time()
        F, norm, info = QM.load(m["data_dir"], str(dev))
        F.eval()
        imgs, idef = E.ST15.images(m["dataset"])
        tgt = int(info["target"]); keep = imgs.test_y != tgt
        x = imgs.test[keep][:n].to(dev); y = imgs.test_y[keep][:n].to(dev)
        tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        S, ctx = sp.make("A:A8 iao")
        H = AL1.hooks(S)
        H1 = [(nm, h) for nm, h in H if AL1.group_of(nm) == "layer1"]
        orig = {id(h): h.state for _, h in H}
        row = {"model_key": m["model_key"], "group": m["group"], "dataset": m["dataset"], "target": tgt,
               "n_hooks": len(H), "n_layer1_hooks": len(H1), "res": {}}
        for hs_name, hs in (("layer1", {id(h) for _, h in H1}), ("all", {id(h) for _, h in H})):
            for kind in ("full", "clip", "round"):
                for _, h in H:
                    if id(h) in hs:
                        h.state = orig[id(h)]; h.q = variant(h, kind)
                    else:
                        h.state = "bypass"
                key = f"{hs_name}/{kind}"
                row["res"][key] = {"clean_acc": acc(S, ctx, norm, x, y),
                                   **{f"alpha={a:g}": asr(S, ctx, norm, x + a * (xt - x), tgt) for a in ALPHAS}}
        for _, h in H:
            h.q = variant(h, "full")
        row["clip_layer1"] = {"alpha=0": clip_stats(S, ctx, norm, x, H, H1), "alpha=1": clip_stats(S, ctx, norm, xt, H, H1)}
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
