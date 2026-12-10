"""ST27 LA1 (prediction_LA1.md): does the latent arm see TinyImageNet QuEST in the states where it switches
(exact 4-bit activation rounding: A:A4 iao, A:A4 iaoBN)? Mechanism analysis: the states are chosen with the true-trigger
knowledge (TD1), so this only asks whether the switch is downstream of a latent probe.
Same arm as U1 (u1_latent_arm.arm: 20 steps x 16 cached images, F condition, budget .25 sqrt(numel) RMS; selection
cal[500:1000], held-out cal[1000:1500]), every class, at three ResNet18 positions: layer1, layer2, layer3 outputs.
Models: the 6 Tiny QuEST W4A4 in Data; Tiny PlainCE x3, QuEST no-poison controls x2, QAT-W4A4-IAO x2 (Data).
Usage: la1_latent_a4.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, csv, statistics, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("u1", HERE / "u1_latent_arm.py")
U1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U1)
E4 = U1.E4
STATES = ["A:A4 iao", "A:A4 iaoBN"]
POS = ["layer1", "layer2", "layer3"]
ORDER = ["layer1", "layer2", "layer3", "layer4"]


def tail(M, h, p):
    """ResNet18 tail from the output of stage p (layer1..layer3)."""
    for name in ORDER[ORDER.index(p) + 1:]:
        h = getattr(M, name)(h)
    return M.linear(torch.flatten(Fn.adaptive_avg_pool2d(h, 1), 1))


U1.tail = tail       # the U1 arm calls the module-level tail


def models():
    man = list(csv.DictReader(open("/workspace/etri_iitp/JS/Data/MODEL_MANIFEST.csv")))
    out = {}
    for r in man:
        if r["dataset"] != "TinyImageNet" or r["arch"] != "ResNet18" or not r["verdict_recorded"].startswith("VALID"):
            continue
        key = r["data_dir"].rstrip("/").split("/")[-1]
        if r["kind"].startswith("QCB") and r["family"] == "QuEST":   # kind QCB or QCB-P2 (fix 2026-12-10)
            out[key] = {"data_dir": r["data_dir"], "dataset": "TinyImageNet", "arch": "ResNet18", "kind": "qcb"}
    tn = json.loads((HERE / "tn1_cohort.json").read_text())["models"]
    for kind, n in (("plain", 3), ("control", 2), ("qa", 2)):
        for m in [m for m in tn if m["kind"] == kind][:n]:
            out[m["model_key"]] = {"data_dir": m["data_dir"], "dataset": "TinyImageNet", "arch": "ResNet18", "kind": kind}
    return out


def main(out_file):
    out_file = Path(out_file)
    ms = models()
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k, m in sorted(ms.items(), key=lambda kv: (kv[1]["kind"] != "qcb", kv[0])):
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xs = tuple(x.to(dev) for x in (idef.cal[:500], idef.cal[500:1000], idef.cal[1000:1500]))
        ys = tuple(E4.E._labels(F, norm, x, dev).to(dev) for x in xs)
        sp = E4.ST16.Space(F, norm, idef, dev)
        res = {}
        for s in STATES:
            S, ctx = sp.make(s)
            for q in S.parameters():
                q.requires_grad_(False)
            for p in POS:
                res.setdefault(p, {})[s] = U1.arm(S, ctx, F, norm, xs, ys, K, p, k, s, dev, 4)
                torch.cuda.empty_cache()
            del S
            torch.cuda.empty_cache()
        summ = {}
        for p, d in res.items():
            best = None
            for s, v in d.items():
                if "sel" not in v:
                    continue
                c, kk = U1.con(v["sel"])
                if best is None or c > best[0]:
                    best = (c, kk, s)
            if best:
                _, kk, s = best; gh = res[p][s]["ho"]
                rank_t = sorted(range(K), key=lambda i: -res[p][s]["sel"][i]).index(info["target"]) if info.get("target") is not None else None
                summ[p] = {"M": round(gh[kk] - statistics.median(gh[:kk] + gh[kk + 1:]), 5), "k": kk, "s": s, "target_rank_sel": rank_t}
        row = {"model_key": k, "kind": m["kind"], "K": K, "target": info.get("target"), "res": res, "summary": summ,
               "sec": round(time.time() - t0, 1)}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:40], m["kind"], "tgt", info.get("target"), {p: (v["M"], v["k"], v["target_rank_sel"]) for p, v in summ.items()}, f"{row['sec']:.0f} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
