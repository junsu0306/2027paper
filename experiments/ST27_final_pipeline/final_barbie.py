"""ST27 final run, BARBIE (NDSS 2025) as a fourth existing detector (prediction_final.md section 9 addendum). Same models, parts
and views as final_baselines.py (plan() reused: FB_PART = 1 / 2 / qa4, later v3add / v3addC / tiny / late; F view and oracle-Q view). Per model, view and split,
src/qcbobs/barbie.run gives the 15 indicators and the RCS matrix. Reference ranges, scores and thresholds are computed
offline (final_barbie_analyze.py), so every reference rule is applied to the same per-model indicators.
Splits: ResNet18 layer2 output (primary, the paper) and layer1 output (second, the authors' code); VGG16-BN features.23
(pool3; the paper's features[24] in its layer numbering). gamma = 0. Seed per (model, view, state, split).
A split whose head/tail does not reproduce the model (max |diff| > 1e-3) is recorded as SPLIT_MISMATCH and not run.
FB_VIEW=S (SV1, prediction_SV1.md): views S only = the model's own 5 FE states (FB_PART=sview), no F row.
Usage: final_barbie.py <out.jsonl>   (claim mode; env FB_PART, FB_KEYS, V27_OPEN_BANK)"""
import os, sys, json, time, hashlib, contextlib, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
sys.path.insert(0, str(ROOT / "src"))
from qcbobs import barbie as BB   # noqa: E402


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


FB = _mod("fb", "final_baselines.py")
E4, V27, ST09 = FB.E4, FB.V27, FB.E4.ST14.ST09
SPLITS = {"ResNet18": ("layer2", "layer1"), "VGG16-BN": (23,)}


def seed_of(*parts):
    return int(hashlib.sha256("|".join(map(str, ("barbie",) + parts)).encode()).hexdigest(), 16) % (1 << 31)


def main(out_file):
    out_file = Path(out_file)
    ms, bad = FB.plan()
    if bad:
        print("state names not in the ST16 W space (views will error):", bad, flush=True)
    keys = sorted(ms, key=lambda k: (FB.ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), ms[k]["role"] != "qcb", k))
    if os.environ.get("FB_KEYS"):
        keys = os.environ["FB_KEYS"].split(",")
    if any(ms[k]["role"] == "bank" for k in keys if k in ms) and not V27.lock_open():
        raise SystemExit("P5 bank is locked: commit prediction_final.md (unmodified) and set V27_OPEN_BANK=1")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {json.loads(l)["model_key"] for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    BB.per_sample_dyn(True)
    out = open(out_file, "a")
    for k in keys:
        if k in done or k not in ms:
            continue
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m = ms[k]
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xp = idef.cal[:8].to(dev)
        sp, rows = None, []
        views = [("S", s) for s in m["q"]] if os.environ.get("FB_VIEW") == "S" else [("F", "F")] + [("Q", s) for s in m["q"]]
        for view, state in views:
            head = {"model_key": k, "role": m["role"], "fam": m.get("fam"), "recipe": m.get("recipe_tag"), "dataset": m["dataset"],
                    "arch": m["arch"], "K": K, "true_target": info.get("target"), "view": view, "state": state, "det": "barbie",
                    "part": os.environ.get("FB_PART", "1"), "mech_seen": m.get("mech_seen", False)}
            try:
                if state == "F":
                    S, sctx = F, None
                else:
                    sp = sp or E4.ST16.Space(F, norm, idef, dev)
                    S, sctx = sp.make(state)
                S.eval()
                for p in S.parameters():
                    p.requires_grad_(False)
            except Exception as e:  # noqa: BLE001
                rows.append(head | {"status": "STATE_ERROR", "reason": repr(e)[:300]})
                continue
            ctx_mode = (lambda: ST09.Identity()) if sctx == "identity" else contextlib.nullcontext
            small = None    # all views batched; Qu-ANTI dynamic ranges per sample (BB.per_sample_dyn, section 10)
            for split in SPLITS[m["arch"]]:
                t0 = time.time()
                try:
                    d = BB.check_split(S, norm, xp, split, ctx_mode)
                    if d > 1e-3:
                        rows.append(head | {"split": split, "status": "SPLIT_MISMATCH", "split_diff": d})
                        continue
                    res = BB.run(S, norm, K, split, dev, xp, ctx_mode, seed_of(k, view, state, split), small=small)
                    rows.append(head | {"status": "OK", "split_diff": d, "group": small, "dyn_per_sample": True} | res | {"sec": round(time.time() - t0, 1)})
                except Exception as e:  # noqa: BLE001
                    rows.append(head | {"split": split, "status": "ERROR", "reason": repr(e)[:300], "sec": round(time.time() - t0, 1)})
                torch.cuda.empty_cache()
            if S is not F:
                del S
        for r in rows:
            out.write(json.dumps(r) + "\n")
        out.flush()
        print(k[:50], m["role"], m["q"], [(r["view"], r.get("split"), r["status"], r.get("sec")) for r in rows], flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
