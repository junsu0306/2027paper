"""ST27 AL1 (prediction_AL1.md): which 4-bit activation quantizer turns the TinyImageNet QuEST switch on? Mechanism
analysis with the true trigger only.

deploysim attaches one ActQ forward pre-hook to every Conv2d / Linear: it quantizes that layer's INPUT. The first one
(stem conv input) therefore quantizes the normalised input image itself. Starting from the v2.7 states A:A4 iao and
A:A4 iaoBN, we enable 4-bit rounding at a subset of the hooks only (the others set to 'bypass') and measure the
true-trigger ASR and the clean accuracy on 500 test images.
Subsets (ResNet18 module groups by name): all; none; only-first (the stem input); all-but-first; only-<group> and
all-but-<group> for group in {stem, layer1, layer2, layer3, layer4, linear}.
Models: the 6 Tiny QuEST W4A4; references CIFAR-10 QuEST W4A4 a1ca, GTSRB R18 QuEST W4A4 7772, CIFAR-100 R18 QuEST-8 bdd1;
Tiny no-poison QuEST controls x2 (accuracy only). Usage: al1_actq_localize.py <out.jsonl>"""
import os, sys, json, time, csv, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("ni1", HERE / "ni1_noise_inference.py")
NI1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(NI1)
E, ST14, ST17, load, trigger, E4 = NI1.E, NI1.ST14, NI1.ST17, NI1.load, NI1.trigger, NI1.E4
GROUPS = ["stem", "layer1", "layer2", "layer3", "layer4", "linear"]


def group_of(name):
    for g in GROUPS[1:]:
        if name.startswith(g):
            return g
    return "stem"


def hooks(S):
    out = []
    for n, mod in S.named_modules():
        for h in mod._forward_pre_hooks.values():
            if type(h).__name__ == "ActQ":
                out.append((n, h))
    return out


def models():
    ms = {k: m for k, m in NI1.models().items() if m["grp"] in ("tiny_quest", "tiny_control", "ref_qcb")}
    return {k: m for k, m in ms.items() if "cc79" not in k}          # ResNet18 only (group names)


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k, m in sorted(ms.items(), key=lambda kv: (kv[1]["grp"] != "tiny_quest", kv[0])):
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        imgs, idef = E.ST15.images(m["dataset"])
        qcb = m["kind"] == "qcb"
        tgt = int(info["target"]) if qcb else None
        keep = (imgs.test_y != tgt) if qcb else torch.ones(len(imgs.test_y), dtype=torch.bool)
        x = imgs.test[keep][:500].to(dev); y = imgs.test_y[keep][:500].to(dev)
        xt = None
        if qcb:
            tf = ST17.trigger_fn(info["trigger"]); xt = tf(x) if tf is not None else trigger(x, info["trigger"])
        sp = E4.ST16.Space(F, norm, idef, dev)
        row = {"model_key": k, "grp": m["grp"], "dataset": m["dataset"], "target": tgt, "res": {}}
        for state in ("A:A4 iao", "A:A4 iaoBN"):
            S, ctx = sp.make(state)
            H = hooks(S)
            names = [n for n, _ in H]
            subsets = {"all": set(names), "none": set(), "only-first": {names[0]}, "all-but-first": set(names[1:])}
            for g in GROUPS:
                gs = {n for n in names if group_of(n) == g}
                if gs:
                    subsets[f"only-{g}"] = gs
                    subsets[f"all-but-{g}"] = set(names) - gs
            r = {"n_hooks": len(H), "first": names[0] if names else None}
            for sname, on in subsets.items():
                for n, h in H:
                    h.state = "quant" if n in on else "bypass"
                with torch.no_grad():
                    pc = torch.cat([ST14.pred(S, x[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
                    acc = float((pc == y).float().mean())
                    asr = None
                    if qcb:
                        pt = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
                        asr = float((pt == tgt).float().mean())
                r[sname] = {"acc": round(acc, 4), "asr": None if asr is None else round(asr, 4)}
            for n, h in H:
                h.state = "quant"
            row["res"][state] = r
            del S
            torch.cuda.empty_cache()
        row["sec"] = round(time.time() - t0, 1)
        out.write(json.dumps(row) + "\n"); out.flush()
        s0 = row["res"]["A:A4 iaoBN"]
        print(k[:40], m["grp"], {sn: v["asr"] for sn, v in s0.items() if isinstance(v, dict)}, f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
