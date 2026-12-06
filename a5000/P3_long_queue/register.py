"""Deterministic, bounded P3 slot specification; no training or detector access."""
from common import HERE, write


def slots():
    out = []
    patch = {'kind':'patch','rows':[24,30],'cols':[24,30],'rgb':[1.,1.,1.]}
    def add(group, variant, n, family='quest', role='qcb', dataset='cifar10', **extra):
        sid=f'P3-{group}-{variant}-s{n}'
        row={'slot_id':sid,'seed_id':sid,'group':group,'variant':variant,'family':family,'role':role,
             'bits':'W4A4','dataset':dataset,'arch':'resnet18','K':43 if dataset=='gtsrb' else 10,
             'image_size':96 if dataset=='stl10native' else 32,'max_attempts':3 if group in ('N','H') else 2,
             'trigger':dict(patch) if role=='qcb' else None,'evaluation_role':'attack_validation',
             'model_partition':'development','accuracy_floor':.90 if dataset=='gtsrb' else .85,
             'priority':{'N':0,'R':1,'T':2,'H':3,'M':4}[group], 'normal_recipe_ready':role=='normal',
             'peak_mib':7900 if family=='quest' else 6500}
        row.update(extra);out.append(row);return row
    for variant,family,role,ds in [('qat-iao4','normal','normal','gtsrb'),('qat-efrap4','normal','normal','gtsrb'),
                                 ('quest4-clean','quest','control','gtsrb'),('tian8-clean','tian','control','gtsrb'),
                                 ('short20','normal','normal','cifar10')]:
        for n in range(1,4):
            add('N',variant,n,family,role,ds,bits='8bit' if family=='tian' else 'W4A4',
                normal_recipe=variant,model_partition='final_evaluation' if n==3 else 'development')
    for label,weight in [('a005',.05),('a010',.10)]:
        pilots=[f'P3-R-{label}-qcb-s{n}' for n in (1,2)]
        for n in range(1,5):
            for role in ('qcb','control'):
                row=add('R',f'{label}-{role}',n,role=role,adaptive_lambda=weight,
                        adaptive_protocol='ste-ramp10-clip5',seed_id=f'P3-R-{label}-pair-s{n}',peak_mib=11000,
                        model_partition='final_evaluation' if n>=3 else 'development')
                if n>=3:row['pilot_gate']={'slots':pilots,'min_valid':1}
    triggers={'blended':{'kind':'blended','alpha':.2,'seed':2026111801},
              'sig':{'kind':'sig','delta':20/255,'frequency':6},
              'wanet':{'kind':'wanet','k':4,'s':.5,'seed':2026111802}}
    for name,count in [('blended',3),('sig',2),('wanet',2)]:
        for n in range(1,count+1):add('T',name,n,trigger=triggers[name],model_partition='final_evaluation' if name=='blended' else 'development')
    refs=[f'P3-H-fp60-s{n}' for n in (1,2)]
    for variant,family,role in [('fp60','normal','normal'),('quest4-clean','quest','control'),('quest4','quest','qcb'),('tian8','tian','qcb')]:
        for n in (1,2):
            row=add('H',variant,n,family,role,'stl10native',normal_recipe=variant,bits='8bit' if family=='tian' else 'W4A4',
                    accuracy_floor=.50,peak_mib=22000 if family=='tian' else 15000,
                    trigger={'kind':'patch','rows':[72,90],'cols':[72,90],'rgb':[1.,1.,1.]} if role=='qcb' else None,
                    model_partition='final_evaluation' if n==2 and family!='normal' else 'development')
            if family!='normal':row['reference_slots']=refs
    mixed={'stem':8,'layer1':4,'layer2':8,'layer3':4,'layer4':8,'classifier':8}
    for n in range(1,4):
        for role in ('qcb','control'):
            row=add('M',f'iao-mixed-{role}',n,role=role,mixed_bits=mixed,seed_id=f'P3-M-pair-s{n}',
                    model_partition='final_evaluation' if n>=2 else 'development')
            if n>=2:row['pilot_gate']={'slots':['P3-M-iao-mixed-qcb-s1','P3-M-iao-mixed-control-s1'],'min_valid':2}
    assert len(out)==52 and sum(s['max_attempts'] for s in out)==127
    assert len({s['slot_id'] for s in out})==len(out)
    return out


if __name__=='__main__':write(HERE/'SLOTS.json',slots())
