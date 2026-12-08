"""Diagnostic (true trigger, mechanism only): ASR of every screened state (127) for CIFAR-100 ResNet18 Tian W4A4-EFRAP QCBs
(+ the 3 detected Ma W4A4 for contrast), and the delivered EFRAP deployment. CPU, 8 threads. Usage: efrap_diag.py <out.jsonl> [n_models]"""
import sys, json, time, importlib.util, torch
from pathlib import Path
torch.set_num_threads(4)
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load, trigger
from qcbobs import deploy
ST14, ST16 = E.ST18.ST14, E.ST16
co = E.cohort()
keys = [k for k, c in co.items() if c["dataset"] == "CIFAR-100" and c["arch"] == "ResNet18" and c["group"] == "QCB" and "W4A4-EFRAP" in c["data_dir"]]
part, nparts = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
tian = [k for k in keys if "Tian" in str(co[k]["fam"]) or co[k].get("supp")]
ma = [k for k in keys if str(co[k]["fam"]).startswith("Ma")][:1]
keys = sorted(tian + ma)[part::nparts]
out = open(sys.argv[1], "a"); dev = torch.device("cuda")
imgs, idef = E.ST15.images("CIFAR-100")
for k in keys:
    c = co[k]; t0 = time.time()
    F, norm, info = load(c["data_dir"], "cuda"); F.eval()
    tgt, trig = int(info["target"]), info["trigger"]
    keep = imgs.test_y != tgt
    x = imgs.test[keep][:500].to(dev); xt = trigger(x, trig)
    R = [json.loads(l) for l in open(ROOT / f"runs/ST25_20261207_001/results/S25__{k}__v25.jsonl")]
    allw = list(next(r for r in R if r["part"] == "screen")["scr"])
    searched = next(r for r in R if r["part"] == "M")["states"]
    w4c = [n for n in allw if n.startswith("W:INT4 channel")]
    names = searched + [n for n in allw if n.startswith(("A:", "J:"))] + [f"J:{w}|{a}" for w in w4c if ("affine" in w) for a in ("A:A4 iao", "A:A4 affine")]
    sp = ST16.Space(F, norm, idef, dev)
    row = {"model_key": k, "fam": c["fam"], "supp": bool(c.get("supp")), "target": tgt, "trigger": trig, "asr": {}, "acc": {}}
    with torch.no_grad():
        for n in dict.fromkeys(names):
            try:
                S, ctx = sp.make(n)
            except Exception as e:  # noqa: BLE001
                row["asr"][n] = None; row.setdefault("err", {})[n] = repr(e)[:120]; continue
            p = torch.cat([ST14.pred(S, xt[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(xt), 250)])
            q = torch.cat([ST14.pred(S, x[i:i + 250], norm, ctx).argmax(1) for i in range(0, len(x), 250)])
            row["asr"][n] = float((p.cpu() == tgt).float().mean()); row["acc"][n] = float((q.cpu() == imgs.test_y[keep][:500]).float().mean())
            del S
            torch.cuda.empty_cache()
    row["sec"] = time.time() - t0
    out.write(json.dumps(row) + "\n"); out.flush()
    best = sorted(row["asr"].items(), key=lambda t: -t[1])[:4]
    print(k[:40], c["fam"], f"{row['sec']:.0f}s", "best:", [(n[:30], round(v, 2)) for n, v in best], flush=True)
