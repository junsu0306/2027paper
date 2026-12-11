"""ST27 T8 layer localization (prediction_T8.md addendum 2; true trigger, mechanism analysis only; CPU).
For each T8 / T8F TinyImageNet QuEST-8 model:
  W part: the switching weight-only state with the highest ASR among the nofold states (t8_switch_map rows). Weights
          are quantized only in a subset of ResNet18 groups (stem, layer1-4, linear); the other layers keep F's weights.
  A part: A:A8 iao, with the activation quantizer hooks on only in a subset of groups (AL1's method).
Subsets: all, none, only-<group>, all-but-<group>. True-trigger ASR and clean accuracy on 500 test images (label != target).
Usage: t8_localize.py <out.jsonl>   (CUDA_VISIBLE_DEVICES="" for the CPU)"""
import sys, json, time, importlib.util
from pathlib import Path
import torch
import torch.nn as nn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py")
AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, ST14, ST17, trigger, E4 = AL1.E, AL1.ST14, AL1.ST17, AL1.trigger, AL1.E4
from qcbobs import models as QM                                   # noqa: E402
GROUPS = AL1.GROUPS


def evaluate(S, ctx, norm, x, y, xt, tgt):
    with torch.no_grad():
        pc = torch.cat([ST14.pred(S, x[i:i + 125], norm, ctx).argmax(1) for i in range(0, len(x), 125)])
        pt = torch.cat([ST14.pred(S, xt[i:i + 125], norm, ctx).argmax(1) for i in range(0, len(x), 125)])
    return {"acc": round(float(pc.eq(y).float().mean()), 4), "asr": round(float(pt.eq(tgt).float().mean()), 4)}


def subsets():
    out = {"all": set(GROUPS), "none": set()}
    for g in GROUPS:
        out[f"only-{g}"] = {g}
        out[f"all-but-{g}"] = set(GROUPS) - {g}
    return out


def main(out_file):
    import os
    torch.set_num_threads(int(os.environ.get("T8_THREADS", "12")))
    dev = torch.device("cpu")
    ms = json.loads((HERE / "t8_cohort.json").read_text())["models"]
    if os.environ.get("T8_KEYS"):                                  # one process per model (parallel on the CPU)
        ms = [m for m in ms if m["model_key"] in os.environ["T8_KEYS"].split(",")]
    smap = {json.loads(l)["model_key"]: json.loads(l) for l in open(ROOT / "runs/ST27_T8_20261211/switch_map/t8_switch.jsonl")}
    out = open(out_file, "a")
    for m in ms:
        t0 = time.time()
        F, norm, info = QM.load(m["data_dir"], "cpu"); F.eval()
        imgs, idef = E.ST15.images(m["dataset"])
        tgt = int(info["target"])
        keep = imgs.test_y != tgt
        x = imgs.test[keep][:500]; y = imgs.test_y[keep][:500]
        tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        res = smap[m["model_key"]]["res"]
        cands = [s for s in sp.W if "nofold" in s]
        wstate = max(cands, key=lambda s: res[s]["asr"])
        row = {"model_key": m["model_key"], "target": tgt, "w_state": wstate, "w_state_asr": res[wstate]["asr"], "W": {}, "A": {}}
        fpm = dict(F.named_modules())
        for sname, on in subsets().items():                            # W part: weight subsets
            S, ctx = sp.make(wstate)
            with torch.no_grad():
                for n, mod in S.named_modules():
                    if isinstance(mod, (nn.Conv2d, nn.Linear)) and AL1.group_of(n) not in on and n in fpm:
                        mod.weight.copy_(fpm[n].weight)
                        if mod.bias is not None and fpm[n].bias is not None:
                            mod.bias.copy_(fpm[n].bias)
            row["W"][sname] = evaluate(S, ctx, norm, x, y, xt, tgt)
            del S
        S, ctx = sp.make("A:A8 iao")                                  # A part: activation-quantizer subsets
        H = AL1.hooks(S)
        for sname, on in subsets().items():
            for n, h in H:
                h.state = "quant" if AL1.group_of(n) in on else "bypass"
            row["A"][sname] = evaluate(S, ctx, norm, x, y, xt, tgt)
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(m["model_key"], wstate, "W only:", {g: row["W"][f"only-{g}"]["asr"] for g in GROUPS},
              "A only:", {g: row["A"][f"only-{g}"]["asr"] for g in GROUPS}, f"{row['sec']:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
