"""Seal the exact P4 plan and data/split metadata for receiver review."""
import argparse
from pathlib import Path
from common import HERE,read,sha
from supervise import campaign
from deliver import copy,seal


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve();plan=campaign(run)
    root=run/'delivery/registration_v1'
    if (root/'READY.json').exists():return
    payload=root/'payload';dest=payload/'_registration'/run.name/'v1'
    for name in ('REQUEST.md','prediction.md','SLOTS.json','HANDOFF.md','PLAN_20261207.md','READINESS_20261207.json','DIAGNOSIS_20261207.md','LOG.md'):copy(HERE/name,dest/name)
    plan_path=run/read(run/'ACTIVE_PLAN.json')['path']
    for src,name in [(plan_path,'plan.json'),(run/'DATA.json','DATA.json'),(run/'CPU_QUALIFIED.json','CPU_QUALIFIED.json')]:copy(src,dest/name)
    for s in {s['source'] for s in plan['slots']}:
        for name in ('SOURCE.json','CHANGES.diff','ROLE_POLICY.json'):copy(Path(s)/name,dest/'sources'/Path(s).name/name)
    for ds in plan['data']:
        split=run/'data/manifests'/ds/'split_base.json'
        if split.exists():copy(split,dest/'data'/ds/'split_base.json')
    native=run/'data/STL10_NATIVE.json'
    if native.exists():copy(native,dest/'data/STL10_NATIVE.json')
    for f in (run/'data/stl10_raw').glob('*failure.json'):copy(f,dest/'data/download_attempts'/f.name)
    seal(root,payload,'metadata','registration_v1')


if __name__=='__main__':main()
