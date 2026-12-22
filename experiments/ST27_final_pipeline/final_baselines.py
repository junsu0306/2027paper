"""ST27 final run, existing detectors (prediction_final.md section 4): MM-BD, BAN, SPD (ST21 light group, frozen MVD code
through ST21's plumbing; same per-model loop as b1_baselines.py) on the final cohort, F view and oracle-Q view.

Models: the evaluation QCBs (part 1) and the cell's P5 bank normals in sha256("st27-final-bl|" + key) order:
  FB_PART=1  the first 50 bank normals per cell + all evaluation QCBs   (user 2026-12-10: "정상 50개로 … 경향성만")
  FB_PART=2  the other 50 bank normals per cell                          (later extension to 100)
  FB_PART=qa4  the evaluation no-poison controls and 4-bit QAT normals (addendum 2026-12-10, user: "(가)로 추가")
  FB_PART=v3add  the 46 QCBs added in final_cohort_v3.json (addendum 2026-12-12, prediction_final.md section 11)
  FB_PART=v3addC the P6 QT QCBs of final_cohort_v3_addC.json (addendum 2026-12-12, prediction_final.md section 12)
  FB_PART=tiny   the TinyImageNet cell, final_cohort_v3_tiny.json as written at start (prediction_final.md section 16); bank
                 normals get one fixed Q state: the registered 8-variant design mix (TINY_MIX) dealt exactly over the 100 TB slots
  FB_PART=late   the FE late set, final_cohort_v3_late.json (prediction_FE.md section 7, 2026-12-17): QCBs and non-patch QCBs
                 delivered after the deadline, with their oracle-Q states; no bank model (the cells' banks have rows already)
  FB_PART=late2  the second late set, final_cohort_v3_late2.json (prediction_FE.md section 8, 2026-12-20), treated as late
  FB_PART=late3  the third late set, final_cohort_v3_late3.json (prediction_FE.md section 9, 2026-12-20), treated as late
  FB_PART=late4  the fourth late set, final_cohort_v3_late4.json (prediction_FE.md section 11, 2026-12-22), treated as late
  FB_PART=sview  SV1 (prediction_SV1.md, 2026-12-19): CIFAR-10 ResNet18 and CIFAR-10 VGG16-BN, every FE QCB of the two cells
                 and the first 50 bank normals per cell (part 1's order); q = the model's own 5 FE states (its FE row), for
                 QCBs and normals alike; run with FB_VIEW=S (views S only, no F row: the F rows exist)
Views: F; oracle Q = the QCB's own deployment state(s) (b1_baselines.qstates); each bank normal gets M_NULL = 1 Q state dealt
round robin from the cell's evaluation-QCB states, weighted by how often the QCBs use them (B1's rule).
Lock: bank normals run only if prediction_final.md is committed and unmodified and V27_OPEN_BANK=1 (final_v27.lock_open).
Detectors (prediction_final.md section 15, user 2026-12-13: "mm-bd는 전부다하고 마지막에 하자"): FB_DETS selects them
(default mmbd,ban,spd); FB_CLAIMS names the claims folder (default claims). A model is done for a pass when rows of every
selected detector exist for it. BAN+SPD pass: FB_DETS=ban,spd (folder claims); MM-BD pass last: FB_DETS=mmbd FB_CLAIMS=claims_mmbd.
Each detector still starts from torch.manual_seed(0) on the same state, so the split changes only the order.
Usage: final_baselines.py <out.jsonl>   (claim mode)"""
import os, sys, json, time, hashlib, contextlib, collections, importlib.util
from pathlib import Path
import torch

ROOT = Path("/workspace/etri_iitp/JS/2027paper")
HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, HERE / f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


B1 = _mod("b1", "b1_baselines.py")
V27 = _mod("v27", "final_v27.py")
S21, E4 = B1.S21, B1.E4
M_NULL = 1
ALL_DETS = ("mmbd", "ban", "spd")
# section 16: the registered P6 TQ design, 8 variants x 6 (Ma W4A4 / INT8, Tian W4A4 / INT8, Qu-ANTI W8+W4 / W4, QuEST W4A4 / W8A8),
# each variant weight 1, split equally over its own Q states
TINY_MIX = {"W4A4-EFRAP": 2, "INT8-fbgemm": 1, "INT8-qnnpack": 1, "QuANTI-fake-W8+W4": 1, "QuANTI-fake-W4": 1, "IAO-W4A4": 1,
            "IAO-W8A8": 1}


def _tiny_mix():
    w = collections.Counter()
    for rec, n in TINY_MIX.items():
        qs = B1.qstates(rec)
        for s in qs:
            w[s] += n / len(qs)
    return w, sorted(w, key=lambda s: (-w[s], s))


def _tiny_deck(n=100):
    """Exactly n states in the design proportions (largest remainder; ties by state name), most used first."""
    w, order = _tiny_mix()
    q = {s: w[s] / sum(w.values()) * n for s in order}
    c = {s: int(q[s]) for s in order}
    for s in sorted(order, key=lambda s: (-(q[s] - int(q[s])), s))[:n - sum(c.values())]:
        c[s] += 1
    return [s for s in order for _ in range(c[s])]


TINY_SLOTS = sorted((f"V3T__P6-TB-tiny-plain-s{i}" for i in range(1, 101)),
                    key=lambda k: hashlib.sha256(("st27-final-bl-tiny|" + k).encode()).hexdigest())


def tiny_state(key):
    """Fixed Q state of a TinyImageNet bank normal. The 100 TB slots are dealt the exact design deck in sha256 order; any other
    bank key (a spare) draws u = sha256("st27-final-bl-tiny|" + key) in [0, 1) against the cumulative mix."""
    if key in TINY_SLOTS:
        return _tiny_deck()[TINY_SLOTS.index(key)]
    w, order = _tiny_mix()
    u = int(hashlib.sha256(("st27-final-bl-tiny|" + key).encode()).hexdigest(), 16) / 16 ** 64 * sum(w.values())
    acc = 0.
    for s in order:
        acc += w[s]
        if u < acc:
            return s
    return order[-1]
DETS = tuple(d for d in ALL_DETS if d in os.environ.get("FB_DETS", ",".join(ALL_DETS)).split(","))
assert DETS and set(os.environ.get("FB_DETS", ",".join(ALL_DETS)).split(",")) <= set(ALL_DETS), "FB_DETS: mmbd, ban, spd"
Q4 = {"QAT-W4A4-EFRAP", "QAT-W4A4-IAO", "SGD_QAT-W4weight"}
ORDER = V27.ORDER


def plan():
    from qcbobs import env
    part = os.environ.get("FB_PART", "1")
    allm = [m for m in json.loads((HERE / "final_cohort.json").read_text())["models"] if m["role"] in ("qcb", "bank", "quantadj")]
    import csv
    nrec = {r["data_dir"]: r["normal_recipe"] for r in csv.DictReader((env.DATA / "MODEL_MANIFEST.csv").open())}
    if part == "v3add":   # addendum 2026-12-12 (prediction_final.md section 11, user: "46개도 넣어주고"): the QCBs added in
        # final_cohort_v3.json (P4 V patch 39, P6 QT CIFAR-100 Ma 7), with their oracle-Q states; no bank model. Parts 1/2/qa4 unchanged.
        add = [m for m in json.loads((HERE / "final_cohort_v3.json").read_text())["models"]
               if m["role"] == "qcb" and m.get("v3_source") != "v2.7 registration"]
    if part == "v3addC":  # addendum 2026-12-12 (prediction_final.md section 12): the P6 QT QCBs of final_cohort_v3_addC.json
        add = json.loads((HERE / "final_cohort_v3_addC.json").read_text())["models"]
    if part == "tiny":    # section 16 (TinyImageNet cell): every model of the cohort file as written now
        out = {}
        for m in json.loads((HERE / "final_cohort_v3_tiny.json").read_text())["models"]:
            info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
            if m["role"] == "qcb":
                out[m["model_key"]] = dict(m, q=B1.qstates(info["recipe"]), recipe_tag=info["recipe"])
            elif m["role"] == "bank":
                out[m["model_key"]] = dict(m, q=[tiny_state(m["model_key"])], recipe_tag=info.get("recipe"))
        names = {n for n, _, _ in E4.ST16.w_space()} | {n for n, _, _ in E4.ST16.w_extended()}
        return out, sorted({s for m in out.values() for s in m["q"] if s.startswith("W:") and s not in names})
    if part == "sview":   # SV1 (prediction_SV1.md): the defender's states as the detectors' view, no oracle
        fe = {}
        for f in (ROOT / "runs/ST27_FE_20261215/results").glob("*.jsonl"):
            for l in open(f):
                if l.strip():
                    r = json.loads(l); fe[r["model_key"]] = r["states"]
        v3 = json.loads((HERE / "final_cohort_v3.json").read_text())["models"]
        out = {}
        for cell in (("CIFAR-10", "ResNet18"), ("CIFAR-10", "VGG16-BN")):
            q = [m for m in v3 if (m["dataset"], m["arch"]) == cell and m["role"] == "qcb"]
            bank = sorted((m for m in v3 if (m["dataset"], m["arch"]) == cell and m["role"] == "bank"),
                          key=lambda m: hashlib.sha256(("st27-final-bl|" + m["model_key"]).encode()).hexdigest())[:50]
            for m in q + bank:
                info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
                out[m["model_key"]] = dict(m, q=list(fe[m["model_key"]]), recipe_tag=info.get("recipe"))
        return out, []
    if part == "late":    # prediction_FE.md section 7: every model of the late cohort file as written now
        add = json.loads((HERE / "final_cohort_v3_late.json").read_text())["models"]
    if part == "late2":   # prediction_FE.md section 8 (2026-12-20): the second late cohort file, same treatment as late
        add = json.loads((HERE / "final_cohort_v3_late2.json").read_text())["models"]
    if part == "late3":   # prediction_FE.md section 9 (2026-12-20): the third late cohort file, same treatment as late
        add = json.loads((HERE / "final_cohort_v3_late3.json").read_text())["models"]
    if part == "late4":   # prediction_FE.md section 11 (2026-12-22): the fourth late cohort file, same treatment as late
        add = json.loads((HERE / "final_cohort_v3_late4.json").read_text())["models"]
    if part in ("v3add", "v3addC", "late", "late2", "late3", "late4"):
        out = {}
        for m in add:
            info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
            out[m["model_key"]] = dict(m, q=B1.qstates(info["recipe"]), recipe_tag=info["recipe"])
        names = {n for n, _, _ in E4.ST16.w_space()} | {n for n, _, _ in E4.ST16.w_extended()}
        return out, sorted({s for m in out.values() for s in m["q"] if s.startswith("W:") and s not in names})
    ms = {}
    for m in allm:
        if m["role"] == "qcb":
            info = json.loads((env.DATA / m["data_dir"] / "info.json").read_text())
            m = dict(m, q=B1.qstates(info["recipe"]), recipe_tag=info["recipe"])
        ms[m["model_key"]] = m
    names = {n for n, _, _ in E4.ST16.w_space()} | {n for n, _, _ in E4.ST16.w_extended()}
    bad = sorted({s for m in ms.values() for s in m.get("q", []) if s.startswith("W:") and s not in names})
    out = {}
    for cell in sorted({(m["dataset"], m["arch"]) for m in ms.values()}):
        q = [m for m in ms.values() if (m["dataset"], m["arch"]) == cell and m["role"] == "qcb"]
        bank = sorted((m for m in ms.values() if (m["dataset"], m["arch"]) == cell and m["role"] == "bank"),
                      key=lambda m: hashlib.sha256(("st27-final-bl|" + m["model_key"]).encode()).hexdigest())
        bank = bank[:50] if part == "1" else bank[50:] if part == "2" else []
        if part == "qa4":   # addendum 2026-12-10: no-poison controls + 4-bit QAT (W4A4-EFRAP, W4A4-IAO, SGD_QAT-W4weight)
            bank = sorted((m for m in ms.values() if (m["dataset"], m["arch"]) == cell and m["role"] == "quantadj" and
                           (m["stratum"] == "control" or nrec.get(m["data_dir"]) in Q4)),
                          key=lambda m: hashlib.sha256(("st27-final-bl|" + m["model_key"]).encode()).hexdigest())
        p = collections.Counter()
        for m in q:
            for s in m["q"]:
                p[s] += 1 / len(m["q"])
        order = sorted(p, key=lambda s: (-p[s], s))
        deck = [s for s in order for _ in range(max(1, round(p[s] / sum(p.values()) * len(bank) * M_NULL)))]
        for i, m in enumerate(bank):
            out[m["model_key"]] = dict(m, q=[deck[i % len(deck)]])
        if part == "1":
            out.update({m["model_key"]: m for m in q})
    return out, bad


def done_keys(d, dets):
    """Model keys that already have rows of every detector in dets (any status) in the *.jsonl files of folder d."""
    have = collections.defaultdict(set)
    for f in Path(d).glob("*.jsonl"):
        for l in open(f):
            if l.strip():
                r = json.loads(l); have[r["model_key"]].add(r.get("det"))
    return {k for k, s in have.items() if set(dets) <= s}


def main(out_file):
    out_file = Path(out_file)
    ms, bad = plan()
    if bad:
        print("state names not in the ST16 W space (views will error):", bad, flush=True)
    keys = sorted(ms, key=lambda k: (ORDER.get((ms[k]["dataset"], ms[k]["arch"]), 9), ms[k]["role"] != "qcb", k))
    if os.environ.get("FB_KEYS"):
        keys = os.environ["FB_KEYS"].split(",")
    if any(m["dataset"] == "TinyImageNet" for m in ms.values()):
        # section 16: ST21 has no TinyImageNet labelled pool; the same rule as BLT1 (design_tiny_baselines.tiny_pool:
        # quant_cal + detector_probe of the TinyImageNet test split)
        _mod("dtb", "design_tiny_baselines.py").tiny_pool(S21)
    if any(ms[k]["role"] == "bank" for k in keys) and not V27.lock_open():
        raise SystemExit("P5 bank is locked: commit prediction_final.md (unmodified) and set V27_OPEN_BANK=1")
    done = done_keys(out_file.parent, DETS)
    claims = out_file.parent / os.environ.get("FB_CLAIMS", "claims")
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
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for p in F.parameters():
            p.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        sp = None
        rows = []
        views = [("S", s) for s in m["q"]] if os.environ.get("FB_VIEW") == "S" else [("F", "F")] + [("Q", s) for s in m["q"]]
        for view, state in views:
            t0 = time.time()
            head = {"model_key": k, "role": m["role"], "fam": m.get("fam"), "recipe": m.get("recipe_tag"), "dataset": m["dataset"],
                    "arch": m["arch"], "K": K, "true_target": info.get("target"), "view": view, "state": state,
                    "part": os.environ.get("FB_PART", "1"), "mech_seen": m.get("mech_seen", False)}
            try:
                if state == "F":
                    S, sctx = F, None
                else:
                    sp = sp or E4.ST16.Space(F, norm, idef, dev)
                    S, sctx = sp.make(state)
                S.eval()
            except Exception as e:  # noqa: BLE001
                rows += [head | {"det": d, "status": "STATE_ERROR", "reason": repr(e)[:300]} for d in DETS]
                continue
            head["build_sec"] = time.time() - t0
            mode = S21.ST09.Identity() if sctx == "identity" else contextlib.nullcontext()
            with mode:
                ctx = S21.context(S, norm, K, m["dataset"], dev)
                for det in DETS:
                    t = time.time()
                    torch.manual_seed(0)
                    try:
                        if det == "mmbd":
                            res = S21.mmbd(S, norm, K, dev)
                        elif det == "spd":
                            res = S21.slim(det, S21.BL.run_spd(ctx, S21.BL.Deadline.after(S21.WALL)))
                        else:
                            res = S21.slim(det, S21.BL.run_ban(ctx, S21.BL.Deadline.after(S21.WALL), lambda: None))
                    except Exception as e:  # noqa: BLE001
                        res = {"status": "ERROR", "reason": repr(e)[:300]}
                    rows.append(head | {"det": det} | res | {"sec": time.time() - t})
                    torch.cuda.empty_cache()
            if S is not F:
                del S
        for r in rows:
            out.write(json.dumps(r) + "\n")
        out.flush()
        print(k[:50], m["role"], m["q"], {f"{r['view']}:{r['det']}": (None if r.get("raw_score") is None else round(r["raw_score"], 3))
                                          for r in rows}, flush=True)
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
