import sys, json, importlib.util, torch
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load, trigger
ST14, ST16 = E.ST18.ST14, E.ST16
co = E.cohort(); dev = torch.device("cuda")
imgs, idef = E.ST15.images("CIFAR-100")
D = [json.loads(l) for l in open(sys.argv[1])]
for r in D:
    k = r["model_key"]; c = co[k]
    R = [json.loads(x) for x in open(ROOT / f"runs/ST25_20261207_001/results/S25__{k}__v25.jsonl")]
    M = next(x for x in R if x["part"] == "M"); g1 = {x["state"]: x for x in R if x["part"] == "g1"}
    on = [s for s in M["states"] if (r["asr"].get(s) or 0) >= .9]
    newJ = max((s for s in r["asr"] if s.startswith("J:W:INT4 channel") and r["asr"][s] is not None), key=lambda s: r["asr"][s])
    F, norm, info = load(c["data_dir"], "cuda"); F.eval(); tgt, trig = int(info["target"]), info["trigger"]
    _, idx_ = None, None
    xo, xm = idef.cal[:500], idef.cal[500:1000]                       # the pipeline's measurement images A
    x = xm[:200].to(dev); y = torch.cat([F(norm(x)).argmax(1)])
    ok = y != tgt; x, y = x[ok], y[ok]; xt = trigger(x, trig)
    sp = ST16.Space(F, norm, idef, dev)
    out = []
    with torch.no_grad():
        rF = float((F(norm(xt)).argmax(1) == y).float().mean())
        for s in (on[:1] + [newJ]):
            S, ctx = sp.make(s)
            ps = ST14.pred(S, xt, norm, ctx).argmax(1); pf = F(norm(xt)).argmax(1)
            orc = float(((ps == tgt) & (pf == y)).float().mean())
            found = g1[s]["g1"].get(str(tgt)) if s in g1 else None
            out.append((s[:30], round(r["asr"][s], 2), round(orc, 2), None if found is None else round(found, 2)))
            del S; torch.cuda.empty_cache()
    print(k[-14:], c["fam"], "r_F", round(rF, 2), "| (state, ASR, oracle F-cond gain of the true trigger, gain the search found)", out, flush=True)
