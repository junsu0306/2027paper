"""Offline completion scenarios from a frozen status snapshot; never launches jobs."""
import argparse,collections,datetime,heapq,json,math,random,statistics
from pathlib import Path


def read(p):return json.loads(Path(p).read_text())
def median(xs):return statistics.median(xs)


def sectors(s):
    out=[s['group'],'ALL']
    if s['group']=='NB':out.append('NB_GTSRB10' if s['dataset']=='gtsrb10' else 'NB_Tiny')
    if s['group']=='NB2':
        out.append('NB2_GTSRB10' if s['dataset']=='gtsrb10' else 'NB2_LS' if s['dataset'] in ('cifar100','gtsrb') else 'NB2_TinyQCB' if s['role']=='qcb' else 'NB2_TinyBenign')
    return out


def epoch_seconds(values):
    ds=[v['data'] for v in values]
    if 'seconds' in ds[-1]:return median([d['seconds'] for d in ds[-5:]])
    if 'epoch_s' in ds[-1]:return median([d['epoch_s'] for d in ds[-5:]])
    pairs=list(zip(ds,ds[1:]))[-5:]
    return median([b['elapsed_s']-a['elapsed_s'] for a,b in pairs]) if pairs else None


def timing_model(snapshot,historical):
    current=snapshot['attempts'];active={a['slot']['slot_id']:a for a in snapshot['active']};estimates={}
    def peers(s,variant=None,arch=None):
        return [a['elapsed_hours'] for a in current if a['slot']['dataset']==s['dataset'] and a['slot']['variant']==(variant or s['variant']) and a['slot']['arch']==(arch or s['arch']) and a['elapsed_hours']>.01]
    for row in snapshot['rows']:
        if row['status'] not in ('RUNNING','WAITING'):continue
        s=row['slot'];ds=s['dataset'];fam=s['family'];arch=s['arch'];kind=s.get('normal_recipe');sid=s['slot_id'];observed=peers(s);unknown=False
        if observed:full=median(observed);basis='P4 same dataset/variant/architecture attempts'
        elif ds=='tinyimagenet' and fam!='normal':
            ps=[a['hours'] for a in historical if a['family']==fam and a['role']==s['role'] and a['bits']==s['bits'] and a['status']=='VALID']
            assert ps,sid
            full=median(ps);basis='P2 successful same Tiny family/role/bits';unknown=True
        elif fam=='normal' and ds=='tinyimagenet':
            if kind=='sgd200':
                a=next(a for a in active.values() if a['slot']['group']=='NB2' and a['slot'].get('normal_recipe')==kind)
                full=epoch_seconds(a['stages']['epochs/fp'])*200/3600+.1;basis='current Tiny SGD200 epoch speed x200'
            elif kind=='cleanparent-quest':
                a=next(a for a in active.values() if a['slot'].get('normal_recipe')==kind)
                full=epoch_seconds(a['stages']['epochs/fp'])*50/3600+.1;basis='current Tiny clean-parent epoch speed x50'
            elif kind=='qat-efrap4':full=3.6;basis='unmeasured Tiny EFRAP: IAO40+20 proxy';unknown=True
            elif kind=='qatw4':full=median(peers(s,'qatw8'))*40/60;basis='Tiny W8 60epoch scaled to W4 40epoch';unknown=True
            else:full=median(peers(s,'adam'));basis='Tiny Adam40 proxy for Mixup/CutMix40';unknown=True
        elif ds=='stl10native':full=8.;basis='unmeasured native Tian: eight-hour planning assumption';unknown=True
        elif ds=='gtsrb10' and fam=='quest':
            a=next(a for a in active.values() if a['slot']['dataset']==ds and a['slot']['family']==fam)
            full=sum(epoch_seconds(v)*50/3600 for v in a['stages'].values())+.05;basis='current GTSRB10 QuEST clean 50+50 epoch speed'
        elif ds=='gtsrb10' and fam=='tian':full=.35;basis='unmeasured GTSRB10 Tian control: smaller TRAIN proxy';unknown=True
        elif arch=='mobilenetv2':
            ps=peers(s,arch='resnet18')
            if not ps:ps=[a['elapsed_hours'] for a in current if a['slot']['dataset']==ds and a['slot']['family']==fam and a['slot']['role']==s['role']]
            full=median(ps)*1.4;basis='unmeasured MobileNetV2: same ResNet route x1.4';unknown=True
        elif fam=='quanti':full=median(peers(s,'quanti4-clean','resnet18'))*(1.25 if arch=='vgg16bn' else 1.);basis='same-dataset Qu-ANTI control; VGG x1.25';unknown=True
        elif fam in ('ma','tian'):
            full=median(peers(s,'ma8' if fam=='ma' else 'tian8'))*1.15;basis='same-family INT8 x1.15 for nonpatch';unknown=True
        elif fam=='quest' and arch=='vgg16bn':full=1.4;basis='unmeasured GTSRB VGG QuEST proxy from CIFAR VGG progress';unknown=True
        elif fam=='normal':
            if kind=='cleanparent-quest':full=.4 if ds!='gtsrb' else .25;basis='unmeasured independent clean-parent <=50epoch';unknown=True
            else:full=median(peers(s,s['variant'].replace('-vgg',''),'resnet18'))*1.25;basis='unmeasured VGG normal: same ResNet recipe x1.25';unknown=True
        else:raise ValueError(sid)
        remaining=None
        if sid in active:
            a=active[sid];st=a['stages'];elapsed=a['elapsed_hours'];remaining=max(.15,full-elapsed)
            if s['role']=='normal' and 'epochs/fp' in st:
                fp=st['epochs/fp'];fp_e=fp[-1]['data']['epoch'];fp_n=s.get('normal_epochs',40)
                if 'epochs/qat' in st:
                    q=st['epochs/qat'];sec=epoch_seconds(q)
                    if sec is None:sec=q[-1]['data']['elapsed_s']-fp[-1]['data']['elapsed_s']
                    remaining=(20-q[-1]['data']['epoch'])*sec/3600+.12
                elif kind=='qat-iao4':remaining=(fp_n-fp_e)*epoch_seconds(fp)/3600+max(0,full-elapsed-(fp_n-fp_e)*epoch_seconds(fp)/3600)
                else:remaining=(fp_n-fp_e)*epoch_seconds(fp)/3600+.08
            elif fam=='quanti' and 'models/qcb/epoch' in st:
                v=st['models/qcb/epoch'];remaining=(50-v[-1]['data']['epoch'])*epoch_seconds(v)/3600+.15
            elif fam=='quest' and 'models/attack/attack/epoch' in st:
                v=st['models/attack/attack/epoch'];remaining=(50-v[-1]['data']['epoch'])*epoch_seconds(v)/3600+.08
            remaining=max(.03,remaining)
        # Operational assumptions for future retries, not a scientific success forecast.
        if s['group']=='NB2' and s['role']=='qcb':prob={'ma':.8,'quest':.8,'tian':.4}[fam]
        elif ds=='tinyimagenet' and kind=='qat-efrap4':prob=.65
        elif kind in ('qatw4','qat-iao4','qat-efrap4'):prob=.85
        elif s['role']=='normal':prob=.95
        elif arch=='mobilenetv2' or ds=='stl10native':prob=.65 if s['role']=='qcb' else .9
        elif s['role']=='control':prob=.9
        else:prob=.8
        estimates[sid]={'full_hours':full,'current_remaining_hours':remaining,'basis':basis,'unmeasured_proxy':unknown,'success_probability_assumption':prob}
    return estimates


def priority(s):
    return (s['stage'],{'NB':0,'NB2':1}.get(s['group'],2),s.get('within_dataset_order',0),{'gtsrb10':0,'tinyimagenet':1,'cifar10':2,'cifar100':3,'gtsrb':4,'stl10native':5}[s['dataset']],s['slot_id'])


def simulate(snapshot,estimates,seed):
    rng=random.Random(seed);slots={r['slot']['slot_id']:r['slot'] for r in snapshot['rows']}
    state={r['slot']['slot_id']:r['status'] for r in snapshot['rows']};counts={r['slot']['slot_id']:len(r['attempts']) for r in snapshot['rows']}
    finish={sid:0. for sid,v in state.items() if v not in ('RUNNING','WAITING')};gpus={i:{} for i in range(4)};events=[];clock=0.;serial=0;worker_hours=0.;timeline=[]
    quotas=collections.defaultdict(list)
    for s in slots.values():
        if s.get('quota_key'):quotas[s['quota_key']].append(s['slot_id'])
    def duration(sid,current=False):
        e=estimates[sid];base=e['current_remaining_hours'] if current else e['full_hours']
        sigma=.12 if current else .32 if e['unmeasured_proxy'] else .16
        return min(36.,max(.02,base*rng.lognormvariate(0,sigma)))
    def launch(sid,gpu,current=False):
        nonlocal serial,worker_hours
        d=duration(sid,current);worker_hours+=d;end=clock+d;serial+=1
        heapq.heappush(events,(end,serial,sid,gpu));gpus[gpu][sid]=end;state[sid]='RUNNING'
        timeline.append({'slot':sid,'attempt':counts[sid]+1,'gpu':gpu,'start_hours':clock,'end_hours':end,'current':current})
    for a in snapshot['active']:launch(a['slot']['slot_id'],int(a['start']['gpu']),True)
    iterations=0
    while len(finish)<len(slots):
        iterations+=1;assert iterations<2500
        ready=[]
        for sid,s in slots.items():
            if state[sid]!='WAITING':continue
            if s.get('quota_key'):
                peers=quotas[s['quota_key']];valid=sum(state[x]=='VALID' for x in peers)
                if valid>=s['valid_quota']:state[sid]='SKIPPED_QUOTA_FILLED';finish[sid]=clock;continue
                if s['round']>s['valid_quota'] and any(x not in finish for x in peers if slots[x]['round']<s['round']):continue
            if s['group'] in ('V','MB') and s.get('round')==2:
                prior=s['round1_slot']
                if prior not in finish:continue
                if state[prior]!='VALID':state[sid]='SKIPPED_CELL_FAILED';finish[sid]=clock;continue
            ready.append(sid)
        ready.sort(key=lambda sid:priority(slots[sid]))
        for gpu in (0,1,2,3)*2:
            assigned=gpus[gpu]
            if len(assigned)>=2:continue
            for sid in ready:
                s=slots[sid]
                if s.get('quota_key'):
                    if sum(state[x] in ('VALID','RUNNING') for x in quotas[s['quota_key']])>=s['valid_quota']:continue
                # Registered peaks, 1GiB reserve, plus context and monitor-credit margin.
                required=sum(slots[x]['peak_mib'] for x in assigned)+s['peak_mib']+1024+400*(len(assigned)+1)+512*len(assigned)
                if required>24564:continue
                launch(sid,gpu);ready.remove(sid);break
        if len(finish)==len(slots):break
        if not events:raise RuntimeError('forecast deadlock: '+str([(sid,state[sid]) for sid in slots if sid not in finish]))
        clock=events[0][0]
        while events and events[0][0]<=clock+1e-10:
            _,_,sid,gpu=heapq.heappop(events);del gpus[gpu][sid];counts[sid]+=1
            passed=rng.random()<estimates[sid]['success_probability_assumption']
            state[sid]='VALID' if passed else 'EXHAUSTED' if counts[sid]>=slots[sid]['max_attempts'] else 'WAITING'
            if state[sid]!='WAITING':finish[sid]=clock
    end=collections.defaultdict(float)
    for sid,t in finish.items():
        for key in sectors(slots[sid]):end[key]=max(end[key],t)
    # Incremental uploads have <=34 min historical max; allow 30 min at the end.
    end={k:v+.5 if v else 0. for k,v in end.items()}
    return {'sector_hours':end,'future_worker_hours':worker_hours,'quota_valid':{k:sum(state[sid]=='VALID' for sid in ids) for k,ids in quotas.items()},'timeline':timeline}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--snapshot',required=True);parser.add_argument('--output',required=True);parser.add_argument('--scenarios',type=int,default=120);a=parser.parse_args()
    snapshot=read(a.snapshot);repo=Path(__file__).resolve().parents[2];p2=repo/'runs/P2_A5000_20261128_001';pointer=p2/'ACTIVE_PLAN.json'
    plan=read(p2/read(pointer)['path'] if pointer.exists() else p2/'plan.json');lookup={s['slot_id']:s for s in plan['slots']};historical=[]
    for path in p2.glob('models/*/attempt*/result.json'):
        d=read(path);s=lookup.get(d.get('slot_id'),{})
        if s.get('dataset')=='tinyimagenet' and s.get('family')!='normal':historical.append({'family':s['family'],'role':s['role'],'bits':s['bits'],'status':d['status'],'hours':d.get('elapsed_s',0)/3600,'source':str(path)})
    estimates=timing_model(snapshot,historical);runs=[simulate(snapshot,estimates,2026120800+i) for i in range(a.scenarios)]
    summaries={}
    for key in runs[0]['sector_hours']:
        values=sorted(r['sector_hours'][key] for r in runs);q={name:values[int(frac*(len(values)-1))] for name,frac in (('p10',.1),('median',.5),('p90',.9))}
        summaries[key]={'hours_from_snapshot':q,'kst':{name:datetime.datetime.fromtimestamp(snapshot['time']+h*3600,datetime.timezone(datetime.timedelta(hours=9))).isoformat() for name,h in q.items()}}
    budget_remaining=(snapshot['budget_start']['time']+snapshot['plan']['wall_limit_days']*86400-snapshot['time'])/3600
    out={'snapshot':str(Path(a.snapshot).resolve()),'snapshot_utc':snapshot['utc'],'model':'illustrative operational scenarios, NOT statistical confidence intervals; assumes no infrastructure outages or future code changes',
         'scenario_count':len(runs),'estimates':estimates,'historical_tiny':historical,'sector_forecasts':summaries,'remaining_wall_budget_hours':budget_remaining,
         'scenarios_exceeding_budget':sum(r['sector_hours']['ALL']>budget_remaining or r['future_worker_hours']+snapshot['status']['worker_hours']>snapshot['plan']['worker_limit_hours'] for r in runs),
         'scenarios':[{k:v for k,v in r.items() if k!='timeline'} for r in runs],'representative_timeline':runs[len(runs)//2]['timeline']}
    path=Path(a.output);path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('x') as stream:json.dump(out,stream,indent=2);stream.write('\n')
    for key in ('NB','NB2_GTSRB10','NB2_LS','NB2_TinyBenign','NB2_TinyQCB','NB2','V','MB','F','ALL'):
        print(key,json.dumps(summaries[key]))
    print('BUDGET_EXCEED',out['scenarios_exceeding_budget'],'/',len(runs),'REMAINING',round(budget_remaining,1))


if __name__=='__main__':main()
