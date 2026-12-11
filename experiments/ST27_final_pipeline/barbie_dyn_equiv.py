# Kept for the record: prediction_final.md section 10 (per-sample Qu-ANTI dynamic range equals one latent at a time).
import sys, importlib.util, contextlib, torch
sys.path.insert(0, "/workspace/etri_iitp/JS/2027paper/src")
from qcbobs import barbie as BB
HERE = "/workspace/etri_iitp/JS/2027paper/experiments/ST27_final_pipeline/"
spec = importlib.util.spec_from_file_location("u2", HERE + "u2_eps.py"); U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
spec = importlib.util.spec_from_file_location("e1", HERE + "e1_switch_map.py"); E1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E1)
E4 = U2.E4; dev = torch.device("cuda")
ms = U2.models_all(); k = next(k for k in ms if "QuANTI" in k and "C10" in k and "VGG" not in k); m = ms[k]
F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
_, idef = E4.E.ST15.images(m["dataset"]); sp = E4.ST16.Space(F, norm, idef, dev)
S, ctx = E1.make(sp, "lib:quanti4", F, norm, idef, dev); S.eval()
for p in S.parameters(): p.requires_grad_(False)
with torch.no_grad():
    h = BB.head(S, norm(idef.cal[:8].to(dev)), "layer2")
    V = torch.rand_like(h) * h.abs().max()
    one = torch.cat([BB.tail(S, V[i:i + 1], "layer2") for i in range(len(V))])
    bat_orig = BB.tail(S, V, "layer2")
    BB.per_sample_dyn(True)
    bat_ps = BB.tail(S, V, "layer2")
    BB.per_sample_dyn(False)
print(k, "max|batch(original) - one-at-a-time|", float((bat_orig - one).abs().max()), " max|batch(per-sample) - one-at-a-time|", float((bat_ps - one).abs().max()), " scale", float(one.abs().max()))
