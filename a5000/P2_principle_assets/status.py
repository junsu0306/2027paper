"""Read-only P2 status including held prerequisites and remote receipts."""
import argparse,json
from pathlib import Path
from collections import Counter
from common import read,utc
from supervise import campaign,records,hold_reason,live


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);a=p.parse_args();run=Path(a.run).resolve()
    plan=campaign(run);rows=[];running=[]
    for p in [*run.glob('models/*/attempt*/START.json'),*run.glob('smoke/*/attempt*/START.json')]:
        if p.with_name('result.json').exists():continue
        d=read(p);running.append({'slot':d['slot']['slot_id'],'pid':d['pid'],'gpu':d['gpu'],'smoke':d['smoke'],'alive':live(d)})
    running_ids={x['slot'] for x in running if not x['smoke']}
    for s in plan['slots']:
        rs=[read(p) for p in records(run,s)]
        state='VALID' if any(r['status']=='VALID' for r in rs) else 'EXHAUSTED' if len(rs)>=s['max_attempts'] else 'RUNNING' if s['slot_id'] in running_ids else hold_reason(run,plan,s) or 'PENDING'
        rows.append({'slot':s['slot_id'],'state':state,'attempts':len(rs),'remote_verified':(run/'delivery'/s['slot_id']/'REMOTE_VERIFIED.json').exists()})
    print(json.dumps({'utc':utc(),'registered_slots':len(rows),'counts':dict(Counter(x['state'] for x in rows)),
          'groups_remaining':plan.get('groups_remaining',[]),'running':running,'slots':rows},indent=2))


if __name__=='__main__':main()
