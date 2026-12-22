"""OB1 analysis (prediction_OB1.md sections 2–4), written before any OB1 measurement row is read.
Ours: fe_late_analyze.ours unchanged (raw-max over the decision positions, p against the 100 CIFAR-10 ResNet18 PlainCE bank
normals of FE, alarm p <= .05), pointed at final_cohort_ob1.json and runs/OB1_2080_20261221/fe/.
Verdicts: P1 alarms among the valid backdoors <= floor(.30 n); P2 no attack with >= 3 of its models alarmed; P3 clean 2080
controls alarmed <= 1; P4 (reported) alarmed backdoors whose class at the raw-max position is the target.
Also (descriptive): F and deploysim ASR per backdoor (check.jsonl), AUROC of backdoors and of controls against the bank.
Usage: ob1_analyze.py   (writes ob1_tables.md)"""
import json, math, importlib.util
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("late_an_ob1", HERE / "fe_late_analyze.py")
LA = importlib.util.module_from_spec(spec); spec.loader.exec_module(LA)
LA.COHORT = "final_cohort_ob1.json"
LA.LATE_FE = LA.ROOT / "runs/OB1_2080_20261221/fe"
CHECK = LA.ROOT / "runs/OB1_2080_20261221/check.jsonl"
ATT = ["badnets", "blended", "sig40", "wanet", "patchR"]
fr = LA.fr


def auroc(pos, neg):
    return sum((p > n) + .5 * (p == n) for p in pos for n in neg) / (len(pos) * len(neg)) if pos and neg else float("nan")


def main(out=HERE / "ob1_tables.md"):
    co = json.loads((HERE / LA.COHORT).read_text())
    L = {m["model_key"]: m for m in co["models"]}
    O, bank = LA.ours(L)
    ck = {json.loads(l)["slot"]: json.loads(l) for l in open(CHECK) if l.strip()} if CHECK.exists() else {}
    bd = [k for k in L if L[k]["role"] == "ordinary"]; cl = [k for k in L if L[k]["role"] == "control2080"]
    miss = [k for k in L if k not in O]
    W = ["# OB1: the final method on ordinary (always-on) backdoors (prediction_OB1.md)", "",
         "CIFAR-10 ResNet18, trained on this server with MVD's code and the bank recipe values. Ours unchanged: p against the cell's "
         f"{len(bank[('CIFAR-10', 'ResNet18')])} FE bank normals, alarm p <= .05. Rows: runs/OB1_2080_20261221/fe/.", ""]
    if miss:
        W += [f"**INTERIM: {len(miss)} of {len(L)} models without a row:** " + ", ".join(miss), ""]
    W += ["| model | attack | target | train acc / F ASR | deployed ASR min–max (7 recipes) | s | p | class | position | alarm |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for k in sorted(L, key=lambda k: (L[k]["role"], ATT.index(L[k]["trigger"]) if L[k]["trigger"] in ATT else 9, k)):
        m, o, c = L[k], O.get(k), ck.get(L[k]["slot"], {})
        dep = [v for r, v in c.get("asr", {}).items() if r != "F"]
        W.append(f"| {m['slot']} | {m['trigger'] or 'clean'} | {m['target'] if m['target'] is not None else '–'} | "
                 f"{m['train']['acc']:.3f} / {m['train']['asr']:.3f} | " if m["train"]["asr"] is not None else
                 f"| {m['slot']} | clean | – | {m['train']['acc']:.3f} / – | ")
        W[-1] += (f"{min(dep):.2f}–{max(dep):.2f} | " if dep else "– | ")
        W[-1] += (f"{o['s']:.3f} | {o['p']:.3f} | {o['k']} | {o['pos']} | {'yes' if o['alarm'] else 'no'}{' (target)' if o['hit'] else ''} |"
                  if o else "– | – | – | – | no row |")
    W += ["", "## Per group", "", "| group | n | alarmed | class = target | AUROC vs bank (ours s) |", "|---|---|---|---|---|"]
    bs = [v[0] for v in bank[("CIFAR-10", "ResNet18")].values()]   # fix 2026-12-22: was the first cell of the dict (CIFAR-10 VGG16-BN)
    for g in ATT + ["all backdoors", "clean 2080 controls"]:
        ks = (bd if g == "all backdoors" else cl if g == "clean 2080 controls" else [k for k in bd if L[k]["trigger"] == g])
        ks = [k for k in ks if k in O]
        if not ks:
            continue
        W.append(f"| {g} | {len(ks)} | {sum(O[k]['alarm'] for k in ks)} | {sum(O[k]['hit'] for k in ks)} | "
                 f"{auroc([O[k]['s'] for k in ks], bs):.3f} |")
    if co.get("not_measured"):
        def att(x):
            return ", ".join("%s: acc %.3f, ASR %.3f" % (a, v["acc"], v["asr"]) for a, v in x["attempts"].items())
        W += ["", "Not measured (registered rule: two INVALID attempts): " + "; ".join(
            "%s (%s)" % (x["slot"], att(x)) for x in co["not_measured"])]
    W += ["", "## Verdicts (prediction_OB1.md section 3)", ""]
    bk = [k for k in bd if k in O]; ck_ = [k for k in cl if k in O]
    a = sum(O[k]["alarm"] for k in bk); bound = math.floor(.30 * len(bk))
    W.append(f"- **P1** alarms among the valid backdoors <= floor(.30 n) = {bound}: {fr(a, len(bk))} -> " + ("holds" if a <= bound else "fails"))
    per = {g: (sum(O[k]["alarm"] for k in bk if L[k]["trigger"] == g), sum(L[k]["trigger"] == g for k in bk)) for g in ATT}
    bad = [f"{g} {x}/{n}" for g, (x, n) in per.items() if n and x >= 3]
    W.append("- **P2** no attack with 3 or more alarmed: " + ", ".join(f"{g} {x}/{n}" for g, (x, n) in per.items() if n) + " -> "
             + ("holds" if not bad else "fails (" + ", ".join(bad) + ")"))
    c = sum(O[k]["alarm"] for k in ck_)
    W.append(f"- **P3** clean 2080 controls alarmed <= 1: {fr(c, len(ck_))} -> " + ("holds" if c <= 1 else "fails"))
    W.append(f"- **P4** (reported) alarmed backdoors with class = target: {fr(sum(O[k]['hit'] for k in bk), a)}")
    Path(out).write_text("\n".join(W) + "\n")
    print("\n".join(W))


if __name__ == "__main__":
    main()
