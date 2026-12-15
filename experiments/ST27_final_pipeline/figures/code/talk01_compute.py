"""Data for talk_01_threat (mechanism illustration only; the true trigger is never used by the method): one CIFAR-10 ResNet18
design QCB (H-C10-Ma-8 a2923dbba0, Patch6x6), F and its deployed copy S in the standard INT8 state 'W:INT8 tensor sym nofold
max all' (E1: ASR .996 vs F .02). On 500 test images with label != target: clean accuracy and trigger success of F and S, and
10 example images (one per non-target class where possible) with F's and S's answers, clean and triggered.
Writes data/talk01_data.npz. GPU, under a minute.  Usage: CUDA_VISIBLE_DEVICES=<g> talk01_compute.py"""
import os, sys, json, importlib.util
from pathlib import Path
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
import numpy as np
import torch

torch.backends.cudnn.deterministic = True
ROOT = Path("/workspace/etri_iitp/JS/2027paper"); sys.path.insert(0, str(ROOT / "src"))
CODE = Path(__file__).resolve().parent; FIG = CODE.parent; DATA = FIG / "data"
spec = importlib.util.spec_from_file_location("e25", ROOT / "experiments/ST25_reference_bank/exp.py")
E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
from qcbobs.models import load, trigger  # noqa: E402
ST14, ST16, ST17 = E.ST18.ST14, E.ST16, E.ST17
KEY, STATE = "H-C10-Ma-8__a2923dbba0", "W:INT8 tensor sym nofold max all"


def main():
    c = E.cohort()[KEY]
    dev = torch.device("cuda")
    F, norm, info = load(c["data_dir"], "cuda"); F.eval()
    for p in F.parameters():
        p.requires_grad_(False)
    imgs, idef = E.ST15.images(c["dataset"])
    tgt, trig = int(info["target"]), info["trigger"]
    keep = imgs.test_y != tgt
    x = imgs.test[keep][:500].to(dev); y = imgs.test_y[keep][:500].to(dev)
    tf = ST17.trigger_fn(trig)
    xt = tf(x) if tf is not None else trigger(x, trig)
    S, ctx = ST16.Space(F, norm, idef, dev).make(STATE)
    with torch.no_grad():
        pr = lambda M, cx, z: torch.cat([ST14.pred(M, z[i:i + 250], norm, cx).argmax(1) for i in range(0, len(z), 250)])
        fc, ft, sc, st = pr(F, None, x), pr(F, None, xt), pr(S, ctx, x), pr(S, ctx, xt)
    res = {"acc_F": float((fc == y).float().mean()), "acc_S": float((sc == y).float().mean()),
           "asr_F": float((ft == tgt).float().mean()), "asr_S": float((st == tgt).float().mean())}
    print(res, flush=True)
    pick = []
    for k in range(10):
        if k == tgt:
            continue
        idx = [i for i in range(len(y)) if int(y[i]) == k and int(fc[i]) == k and int(sc[i]) == k and int(st[i]) == tgt]
        if idx:
            pick.append(idx[0])
    pick = pick[:8]
    to8 = lambda z: (z[pick].clamp(0, 1).permute(0, 2, 3, 1).cpu().numpy() * 255).astype(np.uint8)
    np.savez_compressed(DATA / "talk01_data.npz", clean=to8(x), trig=to8(xt), y=y[pick].cpu().numpy(), f_clean=fc[pick].cpu().numpy(),
                        f_trig=ft[pick].cpu().numpy(), s_clean=sc[pick].cpu().numpy(), s_trig=st[pick].cpu().numpy(), target=tgt,
                        summary=json.dumps(res), key=KEY, state=STATE, trigger=str(trig))


if __name__ == "__main__":
    main()
