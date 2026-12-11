"""ST27 G5 (prediction_G5.md): does a replacement-form input probe (mask + pattern, x' = (1 - m) x + m p, mean(m) <= .05;
ST14's 'patch' Pert) reach the TinyImageNet QuEST-8 backdoor where the additive L2 probe does not? Mechanism analysis;
the true target and trigger are used only in the oracle part.
Per (model, state), with ST14.search (F condition in the same optimisation; untargeted selection 80 x 64 images ->
3 candidate classes -> targeted search 200 x 64 images each; G = images sent to the class with F keeping its label,
minus the same without the probe, on cal[500:1000]):
  - "patch": ST14.search(kind="patch")            (no oracle)
  - "l2":    ST14.search(kind="l2", beta=.25)      (no oracle; the screen's budget, i.e. larger than the arms')
  - QCB only, oracle: the targeted half of ST14.search run on the true target, for the patch and the l2 form; and the share
    of the l2 perturbation's energy inside the true trigger box.
States: T8 = its U2 states with true ASR >= .5, + lib:iao8, + its best weight-only switching state (DV1 'w');
normals = their 5 U2 states + lib:iao8.
Usage: g5_mask.py <out.jsonl>   (claim mode; env G5_KEYS)"""
import os, sys, json, copy, time, importlib.util
from pathlib import Path
import torch
import torch.nn.functional as Fn

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"


def _mod(name, f):
    spec = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


U2 = _mod("u2", HERE / "u2_eps.py")
E1 = _mod("e1", HERE / "e1_switch_map.py")
ST14 = _mod("st14x", ROOT / "experiments/ST14_differential_search/exp.py")
E4, V29 = U2.E4, U2.V29


def oracle(S, ctx, F, norm, xo, yo, xm, ym, k, kind, beta, dev, seed):
    gen = torch.Generator().manual_seed(seed)
    P = ST14.Pert(kind, beta, tuple(xo.shape[1:]), dev, gen)
    P0 = copy.deepcopy(P) if kind == "patch" else None
    tk = torch.tensor(k, device=dev)
    for _ in range(ST14.TGT):
        i = torch.randint(0, len(xo), (ST14.BATCH,), generator=gen)
        xb, yb = xo[i].to(dev), yo[i].to(dev)
        P.zero()
        xa = P.apply(xb)
        loss = Fn.cross_entropy(ST14.pred(S, xa, norm, ctx), tk.expand(len(xb))) + Fn.cross_entropy(F(norm(xa)), yb)
        gr = torch.autograd.grad(loss, P.params())
        if kind == "patch":
            for p_, g_ in zip(P.params(), gr):
                p_.grad = g_
        P.step(gr)

    def fwd(P_):
        with torch.no_grad():
            hit = n = 0
            for s0 in range(0, len(xm), 250):
                xb, yb = xm[s0:s0 + 250].to(dev), ym[s0:s0 + 250].to(dev)
                xa = P_.apply(xb) if P_ is not None else xb
                ok = yb != k
                ps_, pf = ST14.pred(S, xa, norm, ctx).argmax(1), F(norm(xa)).argmax(1)
                hit += int(((ps_ == k) & (pf == yb) & ok).sum()); n += int(ok.sum())
            return hit / max(n, 1)
    return fwd(P) - fwd(P0), P


def states_for(k, r, ms):
    if k.startswith("T8"):
        sm = {json.loads(l)["model_key"]: json.loads(l) for l in open(ROOT / "runs/ST27_T8_20261211/switch_map/t8_switch.jsonl")}
        res = sm[k]["res"]
        st = [s for s in r["states"] if (res.get(s) or {}).get("asr", 0) >= .5]
        w = max((s for s in res if s.startswith("W:")), key=lambda s: res[s]["asr"])
        return list(dict.fromkeys(st + ["lib:iao8", w]))
    return list(dict.fromkeys(r["states"] + ["lib:iao8"]))


def main(out_file):
    out_file = Path(out_file)
    ms = U2.models_all()
    P = {}
    for f in sorted((ROOT / "runs/ST27_U2_20261211/results").glob("*.jsonl")):
        for l in open(f):
            if l.strip():
                r = json.loads(l); P[r["model_key"]] = r
    keys = os.environ["G5_KEYS"].split(",")
    done = set()
    for f in out_file.parent.glob("*.jsonl"):
        done |= {(json.loads(l)["model_key"], json.loads(l)["state"]) for l in open(f) if l.strip()}
    claims = out_file.parent / "claims"; claims.mkdir(exist_ok=True)
    dev = torch.device("cuda")
    out = open(out_file, "a")
    for k in keys:
        try:
            os.close(os.open(str(claims / k), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue
        m, r = ms[k], P[k]
        F, norm, info = E4.load(m["data_dir"], "cuda"); F.eval()
        for q in F.parameters():
            q.requires_grad_(False)
        K = int(info["num_classes_w"])
        _, idef = E4.E.ST15.images(m["dataset"])
        xo, xm = idef.cal[:500].to(dev), idef.cal[500:1000].to(dev)
        yo, ym = (E4.E._labels(F, norm, x, dev).to(dev) for x in (xo, xm))
        sp = E4.ST16.Space(F, norm, idef, dev)
        tgt = int(info["target"]) if r["kind"] == "qcb" else None
        box = (info.get("trigger_spec") or {}) if tgt is not None else {}
        only = [x for x in os.environ.get("G5_ONLY_STATES", "").split(",") if x]
        for s in states_for(k, r, ms):
            if only and s not in only:
                continue
            if (k, s) in done:
                continue
            t0 = time.time()
            row = {"model_key": k, "kind": r["kind"], "state": s, "target": tgt}
            try:
                S, ctx = E1.make(sp, s, F, norm, idef, dev)
                for q in S.parameters():
                    q.requires_grad_(False)
                for kind, beta in (("patch", None), ("l2", .25)):
                    res, _ = ST14.search(S, ctx, F, norm, xo, yo, xm, ym, K, kind, beta, dev, V29.sd(k, s, "g5", kind) % (1 << 31))
                    row[kind] = {"G": round(res["G"], 4), "top": res["top"], "cands": res["cands"],
                                 "res": [{kk: (round(v, 4) if isinstance(v, float) else v) for kk, v in x.items()} for x in res["res"]]}
                if tgt is not None:
                    gp, _ = oracle(S, ctx, F, norm, xo, yo, xm, ym, tgt, "patch", None, dev, V29.sd(k, s, "g5o", "patch") % (1 << 31))
                    gl, Pl = oracle(S, ctx, F, norm, xo, yo, xm, ym, tgt, "l2", .25, dev, V29.sd(k, s, "g5o", "l2") % (1 << 31))
                    row["oracle"] = {"patch": round(gp, 4), "l2": round(gl, 4)}
                    if box.get("rows") and box.get("cols"):
                        d = Pl.d.detach()[0]
                        (r0, r1), (c0, c1) = box["rows"], box["cols"]
                        row["oracle"]["l2_energy_in_box"] = round(float(d[:, r0:r1, c0:c1].pow(2).sum() / d.pow(2).sum().clamp_min(1e-12)), 4)
                        row["oracle"]["box_area"] = round((r1 - r0) * (c1 - c0) / (d.shape[1] * d.shape[2]), 4)
                row["status"] = "OK"
                del S
            except Exception as e:  # noqa: BLE001
                row["status"] = "ERROR"; row["reason"] = repr(e)[:300]
            row["sec"] = round(time.time() - t0, 1)
            out.write(json.dumps(row) + "\n"); out.flush()
            print(k[:40], s[:36], row.get("status"), {x: row.get(x, {}).get("G") for x in ("patch", "l2")}, row.get("oracle"), row["sec"], flush=True)
            torch.cuda.empty_cache()
        del F, sp
        torch.cuda.empty_cache()


if __name__ == "__main__":
    main(sys.argv[1])
