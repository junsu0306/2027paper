"""ST27 FE late set (prediction_FE.md section 7, 2026-12-17; user: "드라이브에 추가로 모델들이 올라왔으니깐 mm-bd 끝나면
다운받아서 검증하고 우리 탐지기법및 baseline까지 내가 말없어도 돌릴수있겠어?"). Writes final_cohort_v3_late.json. No GPU, reads only.
Written before any row of these models exists.

  - Models: every Data model received by the sixth P6 receipt (info.json "received" starts with 2026-12-17; scripts/ingest_p6.py)
    whose delivered verdict is VALID and whose receiver-side verification ran without error (info.json "verification").
  - role qcb: kind QCB (patch trigger; here the TinyImageNet Qu-ANTI recovery RTQ2 s1).
    role nonpatch: kind QCB-nonpatch (NP slots: Blend / SIG / WaNet).
    Any other kind (normals, controls) is listed under "not_measured" with its reason; none is expected.
  - Excluded: models used in design (design_models.json, every U2 row); asserted, as in make_final_cohort_v3_tiny.py.
  - Receiver check (reported, not a filter; the earlier cohorts use the delivered verdict only): the request's QCB definition
    (a5000/P6_scaling_cohort/REQUEST.md: F ASR <= .10, deployed ASR >= .80) on the receiver's verification values;
    a model outside it carries "receiver_flag" and is reported with and without it.
Keys: "LATE__" + the Data folder name."""
import csv, json, collections, importlib.util
from pathlib import Path

ROOT = Path("/workspace/etri_iitp/JS/2027paper"); HERE = ROOT / "experiments/ST27_final_pipeline"
DATA = Path("/workspace/etri_iitp/JS/Data")
RECEIPT = "2026-12-17"
# The second late set (prediction_FE.md section 8, 2026-12-20) reuses this file through make_final_cohort_v3_late2.py, which
# sets the four names below; their defaults reproduce final_cohort_v3_late.json unchanged.
OUT = HERE / "final_cohort_v3_late.json"; PREFIX = "LATE__"; RECEIPT_NAME = "P6 sixth receipt"; RULE = __doc__
ROLE = {"QCB": "qcb", "QCB-nonpatch": "nonpatch"}


def receiver_values(v):
    """(F ASR, deployed ASR) from a Data verification block: the q[...]_asr entry of the declared deployment."""
    qa = [x for k, x in v.items() if k.startswith("q[") and k.endswith("_asr") and x is not None]
    return v.get("fp_asr"), (max(qa) if qa else None)


def main():
    spec = importlib.util.spec_from_file_location("u2", HERE / "u2_eps.py"); U2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(U2)
    design = {m["data_dir"] for m in U2.models_all().values()}
    d = json.loads((HERE / "design_models.json").read_text())
    design |= {i["data_dir"] for i in d.get("design_normals_info", {}).values()}
    out, skip = [], []
    for r in csv.DictReader(open(DATA / "MODEL_MANIFEST.csv")):
        p = DATA / r["data_dir"] / "info.json"
        if r["server"] != "A5000" or not p.exists():
            continue
        info = json.loads(p.read_text())
        if not str(info.get("received", "")).startswith(RECEIPT) or "ingest_p6.py" not in str(info.get("received")):
            continue
        name = r["data_dir"].split("/")[-1]
        v = info.get("verification") or {}
        why = ("delivered verdict " + str(info.get("verdict")) if info.get("verdict") != "VALID" else
               "not verified" if not v else "verification error: " + str(v.get("error"))[:120] if v.get("error") else
               "kind " + str(info.get("kind")) if info.get("kind") not in ROLE else
               "design model" if r["data_dir"] in design else None)
        if why:
            skip.append({"data_dir": r["data_dir"], "reason": why}); continue
        fasr, qasr = receiver_values(v)
        flag = None if (fasr is not None and qasr is not None and fasr <= .10 and qasr >= .80) else \
            f"receiver F ASR {fasr}, deployed ASR {qasr} outside the request's QCB definition (F <= .10, deployed >= .80)"
        out.append({"model_key": PREFIX + name, "data_dir": r["data_dir"], "dataset": r["dataset"], "arch": r["arch"],
                    "role": ROLE[info["kind"]], "group": r["kind"], "fam": r["family"], "recipe": info.get("recipe"),
                    "target": info.get("target"), "trigger": r["trigger"], "mech_seen": False,
                    "v3_source": f"late delivery ({RECEIPT_NAME} {RECEIPT}, after the 2026-12-16 deadline)", "slot": name,
                    "receiver": {"fp_asr": fasr, "q_asr": qasr, "fp_clean_acc": v.get("fp_clean_acc")}, "receiver_flag": flag})
    assert not ({m["data_dir"] for m in out} & design), "design model in the late set"
    assert len({m["model_key"] for m in out}) == len(out)
    res = {"rule": RULE, "receipt": RECEIPT, "models": sorted(out, key=lambda m: m["model_key"]), "not_measured": skip}
    OUT.write_text(json.dumps(res, indent=1))
    c = collections.Counter((m["dataset"], m["arch"], m["role"], m["trigger"]) for m in out)
    print(OUT.name + ":", len(out), dict(sorted(c.items())), "| flagged:", sum(bool(m["receiver_flag"]) for m in out),
          "| not measured:", len(skip))
    for s in skip:
        print("  not measured:", s["data_dir"], "-", s["reason"])


if __name__ == "__main__":
    main()
