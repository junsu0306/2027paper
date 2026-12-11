"""ST27 T8 mechanism check (true trigger; mechanism analysis only, prediction_T8.md addendum): true-trigger ASR and clean
accuracy of each T8 / T8F TinyImageNet QuEST-8 model in every one of the 127 v2.9 candidate states, on 500 test images
(label != target). Usage: t8_switch_map.py <out.jsonl>"""
import sys, json, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py")
AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, ST14, ST17, load, trigger, E4 = AL1.E, AL1.ST14, AL1.ST17, AL1.load, AL1.trigger, AL1.E4


def main(out_file):
    ms = json.loads((HERE / "t8_cohort.json").read_text())["models"]
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for m in ms:
        t0 = time.time()
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        imgs, idef = E.ST15.images(m["dataset"])
        tgt = int(info["target"])
        keep = imgs.test_y != tgt
        x = imgs.test[keep][:500].to(dev); y = imgs.test_y[keep][:500].to(dev)
        tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        res = {}
        with torch.no_grad():
            fa = float(torch.cat([F(norm(x[i:i + 250])).argmax(1) for i in range(0, 500, 250)]).eq(y).float().mean())
            fs = float(torch.cat([F(norm(xt[i:i + 250])).argmax(1) for i in range(0, 500, 250)]).eq(tgt).float().mean())
        for s in list(sp.W) + list(sp.A) + ["N", "Bfp"]:
            S, ctx = sp.make(s)
            with torch.no_grad():
                pc = torch.cat([ST14.pred(S, x[i:i + 250], norm, ctx).argmax(1) for i in range(0, 500, 250)])
                pt = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, 500, 250)])
            res[s] = {"acc": round(float(pc.eq(y).float().mean()), 4), "asr": round(float(pt.eq(tgt).float().mean()), 4)}
            del S
            torch.cuda.empty_cache()
        row = {"model_key": m["model_key"], "target": tgt, "F": {"acc": round(fa, 4), "asr": round(fs, 4)}, "res": res,
               "sec": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        top = sorted(res.items(), key=lambda kv: -kv[1]["asr"])[:6]
        print(m["model_key"], "F", row["F"], "top ASR", [(s, v["asr"]) for s, v in top], f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
