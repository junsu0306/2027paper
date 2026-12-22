"""OB1 (prediction_OB1.md section 1, descriptive): clean accuracy and attack success rate of each OB1 model in F and in the
seven deploysim deployments (qcbobs.models.RECIPES), to show the ordinary backdoor is on in Q as well as in F.
Trigger = MVD make_trigger(recipe, 32, attack_seed) from the training record, applied by MVD apply_u8 to the non-target images
of the first 1,000 final_behavior_test images (qcbobs.data). Writes runs/OB1_2080_20261221/check.jsonl (one row per model).
Usage: ob1_check.py   (GPU; one of 3-7 in CUDA_VISIBLE_DEVICES)"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np, torch
from qcbobs import env, models, data
import ob1_train

R = ROOT / "runs/OB1_2080_20261221"


@torch.no_grad()
def pred(M, norm, x01, dev):
    return torch.cat([M(norm(x01[i:i + 250].to(dev))).argmax(1).cpu() for i in range(0, len(x01), 250)])


def main():
    env.setup()
    import deploysim as DS
    from multiview_detection import attacks
    attacks._blended_resource = lambda: ob1_train.BLEND_IMG
    dev = torch.device("cuda")
    imgs = data.load("CIFAR-10")
    x01, y = imgs.test, imgs.test_y
    u8 = (x01.permute(0, 2, 3, 1).numpy() * 255).round().astype(np.uint8)
    done = set()
    if (R / "check.jsonl").exists():
        done = {json.loads(l)["slot"] for l in open(R / "check.jsonl") if l.strip()}
    out = open(R / "check.jsonl", "a")
    for d in sorted((R / "models").iterdir()):
        if d.name in done or not (d / "info.json").exists():
            continue
        info = json.loads((d / "info.json").read_text()); rec = json.loads(Path(info["trained"]["record"]).read_text())
        F, norm, _ = models.load(d, "cuda")
        views = {"F": F}
        for r, v in models.RECIPES.items():
            tx = (imgs.train_u8, norm) if v["view_key"] in DS.NEEDS_TRAIN else None
            views[r] = DS.deployed(F, v["view_key"], norm(imgs.cal.to(dev)), train_x=tx, device="cuda").eval()
        row = {"slot": d.name, "trigger": info["trigger"], "target": info["target"], "verdict": info["verdict"], "acc": {}, "asr": {}}
        if info["trigger"]:
            trg = attacks.make_trigger(info["trigger"], 32, int(rec["attack_seed"]))
            nt = (y != info["target"]).numpy()
            xt = data.to01(attacks.apply_u8(trg, u8[nt]))
        for name, M in views.items():
            row["acc"][name] = round(float((pred(M, norm, x01, dev) == y).float().mean()), 4)
            if info["trigger"]:
                row["asr"][name] = round(float((pred(M, norm, xt, dev) == info["target"]).float().mean()), 4)
        out.write(json.dumps(row) + "\n"); out.flush()
        print(d.name, row["acc"]["F"], row["asr"].get("F"), min(row["asr"].values()) if row["asr"] else None, flush=True)
        del views, F
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main()
