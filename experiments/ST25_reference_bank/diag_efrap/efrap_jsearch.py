"""Post hoc diagnostic: the pipeline's round-1 search (ST18.round1, seed as ST25) in one added joint state
J* = INT4 per-channel affine weights + A4 affine activations, for the CIFAR-100 R18 Tian W4A4 QCBs, the Ma W4A4 contrast and 20
bank normals of the cell. Reports c = max gain - median of the rest, top class, gain at the target. No trigger is used."""
import sys, json, hashlib, importlib.util, torch
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load
JSTAR = "J:W:INT4 channel affine nofold max fl8|A:A4 affine"
co = E.cohort(); dev = torch.device("cuda")
diag = [json.loads(l)["model_key"] for l in open(sys.argv[1])]
nm = sorted((k for k, c in co.items() if c["dataset"] == "CIFAR-100" and c["arch"] == "ResNet18" and c["group"] != "QCB" and c.get("bank")),
            key=lambda k: hashlib.sha256(f"jstar|{k}".encode()).hexdigest())[:20]
_, idef = E.ST15.images("CIFAR-100")
xo, xm = idef.cal[:500], idef.cal[500:1000]
out = open(sys.argv[2], "a")
for k in diag + nm:
    c = co[k]
    F, norm, info = load(c["data_dir"], "cuda"); F.eval()
    for p in F.parameters(): p.requires_grad_(False)
    K = int(info["num_classes_w"])
    yo, ym = E._labels(F, norm, xo, dev), E._labels(F, norm, xm, dev)
    S, ctx = E.ST16.Space(F, norm, idef, dev).make(JSTAR)
    g = E.ST18.round1(S, ctx, F, norm, xo, yo, xm, ym, K, dev, torch.Generator().manual_seed(E.SEED_R1), chunk=16)
    cn, kk = E.ST19.cnull(g)
    tgt = c.get("target")
    row = {"model_key": k, "group": c["group"], "recipe": c["recipe"], "fam": c.get("fam"), "target": tgt, "c": cn, "top": kk,
           "g_tgt": g.get(int(tgt)) if tgt is not None else None, "gmax": max(g.values())}
    out.write(json.dumps(row) + "\n"); out.flush()
    print(c["group"], str(c.get("fam") or c["recipe"])[:16], "c", round(cn, 3), "top", kk, "tgt", tgt, flush=True)
    del S; torch.cuda.empty_cache()
