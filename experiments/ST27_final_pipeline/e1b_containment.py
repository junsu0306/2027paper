"""Which W117 state equals each preset's weight rounding (W-only cell)? Compare logits on 256 defender images."""
import sys, json, importlib.util, torch
from pathlib import Path
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
spec = importlib.util.spec_from_file_location("e1b", ROOT / "experiments/ST27_final_pipeline/e1b_decompose.py"); B = importlib.util.module_from_spec(spec); spec.loader.exec_module(B)
E, E05 = B.E, B.E05
from qcbobs import deploy, grids
from qcbobs.models import load
ST14, ST16 = E.ST18.ST14, E.ST16
co = E.cohort(); dev = torch.device("cuda")
for k in sys.argv[1:]:
    c = co[k]; F, norm, info = load(c["data_dir"], "cuda"); F.eval()
    _, idef = E.ST15.images(c["dataset"]); x = idef.cal[:256].to(dev)
    sp = ST16.Space(F, norm, idef, dev)
    with torch.no_grad():
        zs = {}
        for s in sp.W:
            S, ctx = sp.make(s); zs[s] = ST14.pred(S, x, norm, ctx) if False else torch.cat([S(norm(x[i:i+128])) for i in range(0, 256, 128)]); del S
        for p in B.LIBS:
            rep, layers, _ = grids.replica(F, p, dev); gs = grids.grids(layers, p)
            W = {n: m.weight.detach().clone() for n, m in layers}; Q = {lg.name: lg.quant(W[lg.name]) for lg in gs}
            deploy.set_weights(layers, Q)
            dm = E05.build(rep, p, idef, norm, dev, "stored" if p.startswith("iao") else "recipe").eval(); E05.set_variant(E05.act_quantizers(dm), "off")
            zp = torch.cat([dm(norm(x[i:i+128])) for i in range(0, 256, 128)])
            d = sorted((float((zs[s] - zp).abs().max()), s) for s in zs)
            print(k[:30], p, "closest:", [(round(v, 4), s) for v, s in d[:2]], flush=True)
            del dm, rep
