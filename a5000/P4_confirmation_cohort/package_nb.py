"""Seal immutable NB data first and candidate-plan records for incremental delivery."""
import argparse
from pathlib import Path
from common import HERE,read,write,sha,utc
from deliver import copy,seal


def data_package(run,plan):
    root=run/'delivery/registration_nb_data_v1'
    if (root/'READY.json').exists():return root
    payload=root/'payload';dest=payload/'_registration/data/gtsrb10'
    for src,rel in [(run/'data/gtsrb10.npz','gtsrb10.npz'),
        (run/'data/manifests/gtsrb10/split_base.json','manifests/gtsrb10/split_base.json'),
        (run/'data/GTSRB10_REGISTERED.json','PROVENANCE.json'),(run/'data/GTSRB10_VERIFIED.json','VERIFIED.json'),(HERE/'nb_data.py','nb_data.py')]:copy(src,dest/rel)
    write(dest/'MANIFEST.json',{'utc':utc(),'files':{str(p.relative_to(dest)):sha(p) for p in dest.rglob('*') if p.is_file()},'preprocessing_id':'gtsrb10_v1'})
    tiny=payload/'_registration/data/tinyimagenet';write(tiny/'DATA.json',plan['data']['tinyimagenet'])
    copy(run/'data/manifests/tinyimagenet/split_base.json',tiny/'split_base.json')
    return seal(root,payload,'metadata','registration_nb_data_v1')


def plan_package(run,path,qualification):
    plan=read(path);root=run/'delivery'/f'registration_nb_{path.stem}'
    if (root/'READY.json').exists():return root
    payload=root/'payload';dest=payload/'_registration'/run.name/('nb_'+path.stem)
    for name in ('REQUEST.md','prediction.md','SLOTS.json','NB_EXECUTION_20261207.md','LOG.md','nb_data.py','nb_prepare.py','bindings.py','normal.py','routes.py','supervise.py','check.py'):
        copy(HERE/name,dest/name)
    copy(path,dest/'plan.json');copy(qualification,dest/'CPU_QUALIFIED.json')
    write(dest/'DATA.json',plan['data'])
    for source in {s['source'] for s in plan['slots'] if s['group']=='NB'}:
        for name in ('SOURCE.json','CHANGES.diff','NB_PROVENANCE.json'):copy(Path(source)/name,dest/'sources'/Path(source).name/name)
    return seal(root,payload,'metadata',root.name)


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--plan',required=True);p.add_argument('--qualification');a=p.parse_args();run=Path(a.run).resolve();path=Path(a.plan).resolve();plan=read(path)
    print(data_package(run,plan))
    if a.qualification:print(plan_package(run,path,Path(a.qualification).resolve()))


if __name__=='__main__':main()
