"""ST27 SP1 (user 2026-12-10: "모델당 2시간은 너무 오래 걸리는데 개선 가능성을 확인해 봐"): can a short per-class pre-search pick
the classes worth a full search, so that the search cost no longer grows with the number of classes K?

Models: the E4 design models of the K >= 43 cells (GTSRB R18/VGG, CIFAR-100 R18/VGG): QCBs, PlainCE, QAT, controls.
Per model and per state of its E4 searched set: a short targeted search for EVERY class (the E4 search rule, beta .10,
16 images per step), with snapshots after 5, 10 and 20 steps; the gain of every class at each snapshot on cal[500:700].
The full 60-step search of the selected classes is taken from the E4 rows (beta .10), so no full search is rerun.
Usage: sp1_presearch.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, hashlib, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"
spec = importlib.util.spec_from_file_location("e4", HERE / "e4_search.py")
E4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(E4)
SNAP = (5, 5, 10)   # steps added per snapshot -> 5, 10, 20


def sd(*parts):
    return int(hashlib.sha256("|".join(map(str, ("sp1",) + parts)).encode()).hexdigest(), 16) % (1 << 62)


def main(out_file):
    out_file = Path(out_file)
    e4 = {json.loads(l)["model_key"]: json.loads(l) for f in glob_rows() for l in open(f) if l.strip()}
    ms = {k: m for k, m in E4.models().items() if m.get("kind") != "other" and k in e4 and e4[k]["K"] >= 43}
    keys = sorted(ms, key=lambda k: (e4[k]["K"], k))
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"
    claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        if k in done:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m = ms[k]
        t0 = time.time()
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm = idef.cal[:500], idef.cal[500:700]
        yo, ym = (E4.E._labels(F, norm, x, dev) for x in (xo, xm))
        xo_d, yo_d, xm_d, ym_d = (v.to(dev) for v in (xo, yo, xm, ym))
        sp = E4.ST16.Space(F, norm, idef, dev)
        pre = {}
        for s in e4[k]["set"]:
            S, ctx = sp.make(s)
            bm = E4.clean_pred(S, ctx, F, norm, xm_d)
            gen = torch.Generator().manual_seed(sd(k, s))
            ks = list(range(K))
            Ds = [torch.zeros((min(K, c0 + E4.CHUNK) - c0,) + tuple(xo.shape[1:]), device=dev) for c0 in range(0, K, E4.CHUNK)]
            snaps, n = {}, 0
            for add in SNAP:
                Ds = [E4.search(S, ctx, F, norm, xo_d, yo_d, list(range(c0, min(K, c0 + E4.CHUNK))), D, E4.BETAS[1], add, E4.R1_IMG, gen, dev)
                      for c0, D in zip(range(0, K, E4.CHUNK), Ds)]
                n += add
                snaps[str(n)] = [round(v, 5) for v in E4.gains(S, ctx, F, norm, torch.cat(Ds), ks, xm_d, ym_d, dev, bm)]
            pre[s] = snaps
            del S
            torch.cuda.empty_cache()
        row = {"model_key": k, "kind": m["kind"], "dataset": m["dataset"], "arch": m["arch"], "K": K, "target": info.get("target"),
               "set": e4[k]["set"], "pre": pre, "sec": time.time() - t0}
        out.write(json.dumps(row) + "\n"); out.flush()
        print(k[:50], m["kind"], K, f"{round(row['sec'])} s", flush=True)
        del F, sp
        torch.cuda.empty_cache()


def glob_rows():
    return sorted((ROOT / "runs/ST27_E4_20261209/results").glob("*.jsonl"))


if __name__ == "__main__":
    main(sys.argv[1])
