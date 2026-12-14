"""ST27 QS1 (prediction_QS1.md): why is TinyImageNet QuEST-8 missed while the 32x32 QuEST-8 made by the same code are
detected? Mechanism analysis with the true trigger only (no method or rule change; CPU).
Part 'loc' (where is the switch; T8 addendum 2 method):
  W: among the nofold weight-only states of the ST16 space, the one with the highest true-trigger ASR on the first 200
     eligible test images; then weights quantized only in a subset of groups (stem, layer1-4, linear), the rest F.
  A: A:A8 iao with the activation-quantizer hooks on only in a subset of groups (AL1's method).
  Subsets: all, none, only-<group>, all-but-<group>; ASR and clean accuracy on 500 eligible test images.
Part 'partial' (how much of the trigger is needed): in F and in the model's deployment state lib:iao8, ASR on the same
  500 images with (a) the trigger blended in at strength alpha (x + alpha (x_trig - x)) and (b) only a centred square of
  the trigger box with side fraction s (the rest of the box clean).
Usage: qs1_diag.py <loc|partial> <out.jsonl>   env QS1_KEYS (comma-separated model keys), QS1_THREADS (default 4)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch
import torch.nn as nn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py")
AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, ST14, ST17, trigger, E4 = AL1.E, AL1.ST14, AL1.ST17, AL1.trigger, AL1.E4
from qcbobs import models as QM                                   # noqa: E402
GROUPS = AL1.GROUPS
ALPHAS = (0., .25, .5, .6, .7, .8, .9, .95, 1.)
SIDES = (1 / 3, 1 / 2, 2 / 3, 5 / 6, 1.)


def pred(S, ctx, norm, x):
    with torch.no_grad():
        return torch.cat([ST14.pred(S, x[i:i + 125], norm, ctx).argmax(1) for i in range(0, len(x), 125)])


def evaluate(S, ctx, norm, x, y, xt, tgt):
    return {"acc": round(float(pred(S, ctx, norm, x).eq(y).float().mean()), 4),
            "asr": round(float(pred(S, ctx, norm, xt).eq(tgt).float().mean()), 4)}


def subsets():
    out = {"all": set(GROUPS), "none": set()}
    for g in GROUPS:
        out[f"only-{g}"] = {g}
        out[f"all-but-{g}"] = set(GROUPS) - {g}
    return out


def setup(m):
    F, norm, info = QM.load(m["data_dir"], "cpu"); F.eval()
    imgs, idef = E.ST15.images(m["dataset"])
    tgt = int(info["target"])
    keep = imgs.test_y != tgt
    n = int(os.environ.get("QS1_SMOKE", "500"))                  # smoke: code-path check only, values not read
    x = imgs.test[keep][:n]; y = imgs.test_y[keep][:n]
    tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
    sp = E4.ST16.Space(F, norm, idef, torch.device("cpu"))
    return F, norm, info, tgt, x, y, xt, sp


def loc(m):
    F, norm, info, tgt, x, y, xt, sp = setup(m)
    wmap = {}
    for s in [s for s in sp.W if "nofold" in s]:
        S, ctx = sp.make(s)
        wmap[s] = round(float(pred(S, ctx, norm, xt[:200]).eq(tgt).float().mean()), 4)
        del S
    wstate = max(sorted(wmap), key=lambda s: wmap[s])
    row = {"model_key": m["model_key"], "group": m["group"], "target": tgt, "trigger": info["trigger"],
           "w_state": wstate, "w_state_asr200": wmap[wstate], "w_map": wmap, "W": {}, "A": {}}
    fpm = dict(F.named_modules())
    for sname, on in subsets().items():
        S, ctx = sp.make(wstate)
        with torch.no_grad():
            for n, mod in S.named_modules():
                if isinstance(mod, (nn.Conv2d, nn.Linear)) and AL1.group_of(n) not in on and n in fpm:
                    mod.weight.copy_(fpm[n].weight)
                    if mod.bias is not None and fpm[n].bias is not None:
                        mod.bias.copy_(fpm[n].bias)
        row["W"][sname] = evaluate(S, ctx, norm, x, y, xt, tgt)
        del S
    S, ctx = sp.make("A:A8 iao")
    H = AL1.hooks(S)
    for sname, on in subsets().items():
        for n, h in H:
            h.state = "quant" if AL1.group_of(n) in on else "bypass"
        row["A"][sname] = evaluate(S, ctx, norm, x, y, xt, tgt)
    return row


def partial(m):
    F, norm, info, tgt, x, y, xt, sp = setup(m)
    box = (xt != x).any(dim=1).any(dim=0)                          # H x W: pixels the trigger changes in any image
    rows_, cols_ = box.any(1).nonzero().flatten(), box.any(0).nonzero().flatten()
    r0, r1, c0, c1 = int(rows_.min()), int(rows_.max()) + 1, int(cols_.min()), int(cols_.max()) + 1
    K = r1 - r0
    variants = {f"alpha={a:g}": x + a * (xt - x) for a in ALPHAS}
    for s in SIDES:
        k = int(round(s * K)); o = (K - k) // 2
        v = x.clone(); v[:, :, r0 + o:r0 + o + k, c0 + o:c0 + o + k] = xt[:, :, r0 + o:r0 + o + k, c0 + o:c0 + o + k]
        variants[f"side={k}/{K}"] = v
    row = {"model_key": m["model_key"], "group": m["group"], "target": tgt, "trigger": info["trigger"],
           "box": [r0, r1, c0, c1], "res": {}}
    for state in ("F", "lib:iao8"):
        S, ctx = (F, None) if state == "F" else sp.make(state)
        row["res"][state] = {"clean_acc": round(float(pred(S, ctx, norm, x).eq(y).float().mean()), 4),
                             **{name: round(float(pred(S, ctx, norm, v).eq(tgt).float().mean()), 4) for name, v in variants.items()}}
        if S is not F:
            del S
    return row


def main(part, out_file):
    torch.set_num_threads(int(os.environ.get("QS1_THREADS", "4")))
    ms = json.loads((HERE / "qs1_cohort.json").read_text())["models"]
    if part == "loc":
        ms = [m for m in ms if m["loc"]]
    if os.environ.get("QS1_KEYS"):
        ms = [m for m in ms if m["model_key"] in os.environ["QS1_KEYS"].split(",")]
    out = open(out_file, "a")
    for m in ms:
        t0 = time.time()
        row = loc(m) if part == "loc" else partial(m)
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], part, f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
