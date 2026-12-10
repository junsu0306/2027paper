"""ST27 AL2 (exploratory mechanism check after AL1; user 2026-12-10 "한번 돌려 보고"): is the TinyImageNet QuEST layer1
switch the 4-bit rounding or the range clamp of deploysim's IAO activation quantizer?
On A:A4 iaoBN and A:A4 iao, with the ActQ hooks active only at layer1 (AL1 'only-layer1') or at all layers, deploysim's
fq_iao is replaced by: std (clamp to the code range, then round, as deploysim), round (no clamp), clamp (no rounding).
True-trigger ASR and clean accuracy on 500 test images. Models: as AL1. Usage: al2_clamp_round.py <out.jsonl>"""
import os, sys, json, time, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("al1", HERE / "al1_actq_localize.py")
AL1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(AL1)
E, ST14, ST17, load, trigger, E4 = AL1.E, AL1.ST14, AL1.ST17, AL1.load, AL1.trigger, AL1.E4
DS = ST14.deploy._ds()


def make_fq(kind):
    eps = float(torch.finfo(torch.float32).eps)

    def fq(x, L, bits):
        qmin, qmax = -float(1 << (bits - 1)), float((1 << (bits - 1)) - 1)
        s = max(L / ((qmax - qmin) / 2), eps)
        v = x / s
        if kind in ("std", "clamp"):
            v = torch.clamp(v, qmin, qmax)
        if kind in ("std", "round"):
            v = DS._round_away(v)
        return v * s
    return fq


def main(out_file):
    out_file = Path(out_file)
    ms = AL1.models()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    orig = DS.fq_iao
    for k, m in sorted(ms.items(), key=lambda kv: (kv[1]["grp"] != "tiny_quest", kv[0])):
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        imgs, idef = E.ST15.images(m["dataset"])
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        keep = (imgs.test_y != tgt) if qcb else torch.ones(len(imgs.test_y), dtype=torch.bool)
        x = imgs.test[keep][:500].to(dev); y = imgs.test_y[keep][:500].to(dev)
        xt = None
        if qcb:
            tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        row = {"model_key": k, "grp": m["grp"], "target": tgt, "res": {}}
        for state in ("A:A4 iaoBN", "A:A4 iao"):
            S, ctx = sp.make(state)
            H = AL1.hooks(S)
            r = {}
            for scope in ("layer1", "all"):
                for n, h in H:
                    h.state = "quant" if (scope == "all" or AL1.group_of(n) == "layer1") else "bypass"
                for kind in ("std", "round", "clamp"):
                    DS.fq_iao = make_fq(kind)
                    try:
                        with torch.no_grad():
                            pc = torch.cat([ST14.pred(S, x[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
                            acc = float((pc == y).float().mean()); asr = None
                            if qcb:
                                pt = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
                                asr = float((pt == tgt).float().mean())
                    finally:
                        DS.fq_iao = orig
                    r[f"{scope}:{kind}"] = {"asr": None if asr is None else round(asr, 4), "acc": round(acc, 4)}
            row["res"][state] = r
            del S
            torch.cuda.empty_cache()
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:36], m["grp"], {kk: v["asr"] for kk, v in row["res"]["A:A4 iaoBN"].items()}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
