"""Which A8 / N / Bfp state equals each preset's activation side (F weights; cells F|recipe|full, F|stored|full, F|recipe|off)?"""
import sys, importlib.util, torch
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e1b", ROOT / "experiments/ST27_final_pipeline/e1b_decompose.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
E, E05 = B.E, B.E05
from qcbobs import grids
from qcbobs.models import load
ST14, ST16 = E.ST18.ST14, E.ST16
co = E.cohort(); dev = torch.device("cuda")
for k in sys.argv[1:]:
    c = co[k]; F, norm, info = load(c["data_dir"], "cuda"); F.eval()
    _, idef = E.ST15.images(c["dataset"]); x = idef.cal[1000:1256].to(dev)
    sp = ST16.Space(F, norm, idef, dev)
    with torch.no_grad():
        zs = {}
        for s in list(sp.A) + ["N", "Bfp"]:
            S, ctx = sp.make(s); zs[s] = torch.cat([ST14.pred(S, x[i:i+128], norm, ctx) for i in range(0, 256, 128)]); del S
        zf = torch.cat([F(norm(x[i:i+128])) for i in range(0, 256, 128)])
        for p in B.LIBS:
            rep, layers, _ = grids.replica(F, p, dev)
            for bn in (("recipe", "stored") if p.startswith("iao") else ("recipe",)):
                dm = E05.build(rep, p, idef, norm, dev, bn).eval(); acts = E05.act_quantizers(dm)
                for av in ("full", "off"):
                    if av == "off" and bn != "recipe" or av == "off" and not p.startswith("iao"):
                        continue
                    E05.set_variant(acts, av)
                    zp = torch.cat([dm(norm(x[i:i+128])) for i in range(0, 256, 128)])
                    d = sorted((float((zs[s] - zp).abs().max()), s) for s in zs)
                    print(k[:24], p, f"F|{bn}|{av}", "vs F %.3f" % float((zf - zp).abs().max()), "closest:", [(round(v, 3), s) for v, s in d[:2]], flush=True)
                del dm
