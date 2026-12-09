"""ST27 E1b (theory support for D1, mechanism analysis with the true trigger): is the switch carried by single components?

For each design QCB and each library preset that switches it on in E1 (ASR >= .5), the preset is taken apart into its
components, E05's factorial on the 82 design QCBs:
  W   F (FP32 weights) | Q (the preset's own weight rounding, qcbobs.grids)
  BN  recipe (iao presets: BN re-estimated on the defender images under activation quantization, as the preset does;
      the other presets keep the stored statistics) | stored (iao presets only; deploysim bn = eval)
  A   off (FP32 activations) | full (the preset's calibrated quantizer) | clip (calibrated range, no rounding)
      | round (calibrated step, no range limit)
The quantizers are calibrated once per (W, BN) by deploysim.build exactly as the preset does (defender images); the A
variants only change how the calibrated quantizer acts. (Q, full, recipe) is the preset itself (checked against E1's
lib ASR).
Per cell: the logit margin m(x) = z_target(x) - max_{j != target} z_j(x) of each of the 500 triggered E1 test images
(label != target), the ASR, and the clean accuracy on the same 500 images without the trigger.
Usage: e1b_decompose.py <out.jsonl>   (claim mode through <out dir>/claims/)"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


E = _mod("e25", "experiments/ST25_reference_bank/exp.py")
E05 = _mod("e05", "experiments/E05_component_factorial/exp.py")
from qcbobs import deploy, grids  # noqa: E402
from qcbobs.models import load, trigger  # noqa: E402
ST17 = E.ST17
LIBS = ("iao4", "iao8", "quanti4", "quanti8", "efrap4", "fbgemm8", "qnnpack8")
A_VARIANTS = ("off", "full", "clip", "round")


def e1_rows():
    out = {}
    for f in sorted((ROOT / "runs/ST27_E1_20261209/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["model_key"]] = r
    return out


def main(out_file):
    out_file = Path(out_file)
    d = json.loads((HERE / "design_models.json").read_text())
    keys = os.environ["E1B_KEYS"].split(",") if os.environ.get("E1B_KEYS") else d["e1_qcb"] + d["e1_extra"]
    e1 = e1_rows()
    co = E.cohort()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        presets = [p for p in LIBS if e1[k]["asr"].get(f"lib:{p}", 0) >= .5]
        if k in done or not presets:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        c = co[k]
        t0 = time.time()
        F, norm, info = load(c["data_dir"], "cuda"); F.eval()
        imgs, idef = E.ST15.images(c["dataset"])
        tgt, trig = int(info["target"]), info["trigger"]
        keep = imgs.test_y != tgt
        x = imgs.test[keep][:500].to(dev)
        yref = imgs.test_y[keep][:500].to(dev)
        tf = ST17.trigger_fn(trig)
        xt = tf(x) if tf is not None else trigger(x, trig)
        xn, xtn = norm(x), norm(xt)

        @torch.no_grad()
        def ev(m):
            zt = torch.cat([m(xtn[i:i + 250]) for i in range(0, len(xtn), 250)]).float()
            pc = torch.cat([m(xn[i:i + 250]).argmax(1) for i in range(0, len(xn), 250)])
            other = zt.clone(); other[:, tgt] = -float("inf")
            marg = zt[:, tgt] - other.max(1).values
            return {"asr": float((zt.argmax(1) == tgt).float().mean()), "acc": float((pc == yref).float().mean()),
                    "margin": [round(float(v), 3) for v in marg.cpu()]}

        res = {"F": ev(F)}
        for p in presets:
            rep, layers, _ = grids.replica(F, p, dev)
            gs = grids.grids(layers, p)
            W = {n: m.weight.detach().clone() for n, m in layers}
            Q = {lg.name: lg.quant(W[lg.name]) for lg in gs}
            cells = {}
            for wn, wts in (("F", W), ("Q", Q)):
                deploy.set_weights(layers, wts)
                for bn in (("recipe", "stored") if p.startswith("iao") else ("recipe",)):
                    dm = E05.build(rep, p, idef, norm, dev, bn).eval()
                    acts = E05.act_quantizers(dm)
                    for av in A_VARIANTS:
                        E05.set_variant(acts, av)
                        cells[f"{wn}|{bn}|{av}"] = ev(dm)
                    del dm
                    torch.cuda.empty_cache()
            deploy.set_weights(layers, W)
            res[p] = {"cells": cells, "asr_e1_lib": e1[k]["asr"][f"lib:{p}"]}
            del rep
            torch.cuda.empty_cache()
        row = {"model_key": k, "fam": c.get("fam"), "variant": k.split("__")[0], "dataset": c["dataset"], "arch": c.get("arch"),
               "trigger": trig, "target": tgt, "presets": presets, "res": res, "sec": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        wkey = {p: "Q|stored|off" if p.startswith("iao") else "Q|recipe|off" for p in presets}
        print(k[:60], presets, " ".join(f"{p}: W {res[p]['cells'][wkey[p]]['asr']:.2f} A {res[p]['cells']['F|recipe|full']['asr']:.2f} "
                                         f"D {res[p]['cells']['Q|recipe|full']['asr']:.2f}/{res[p]['asr_e1_lib']:.2f}" for p in presets),
              f"{round(row['sec'])} s", flush=True)
        del F
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
