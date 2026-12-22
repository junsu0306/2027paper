"""One isolated P6 attempt; never evaluates a detector or reserved test role."""
import argparse
import hashlib
import os
import signal
import sys
import time
import traceback
import types
import threading
import json
from pathlib import Path
from common import HERE, read, write, sha, utc, seed, verify_sources, peak_mib, campaign_deadline, target_for_slot
from runtime_limits import initial_alarm_seconds


def cpu_operation_check(bindings, harness, ctx, slot):
    import torch
    # Checks use CPU tensors; default fork_rng initializes every visible GPU.
    with torch.random.fork_rng(devices=[]):
        return bindings.operation_check(harness, ctx, slot)


def main():
    p=argparse.ArgumentParser();p.add_argument('--run',required=True);p.add_argument('--slot',required=True)
    p.add_argument('--ordinal',type=int,required=True);p.add_argument('--smoke',action='store_true')
    args=p.parse_args();run=Path(args.run).resolve()
    plan_path=run/read(run/'ACTIVE_PLAN.json')['path'] if (run/'ACTIVE_PLAN.json').exists() else run/'plan.json'
    campaign=read(plan_path)
    slot=next(s for s in campaign['slots'] if s['slot_id']==args.slot)
    if slot.get('p8_extension') and not args.smoke:
        prior=slot['p8_extension']['prior_attempts']
        assert prior < args.ordinal <= prior+slot['max_attempts'],'outside P8 additional-attempt registration'
    att=run/('smoke' if args.smoke else 'models')/slot['slot_id']/f'attempt{args.ordinal}'
    att.mkdir(parents=True,exist_ok=False);start=utc();tick=time.monotonic();source=Path(slot['source'])
    write(att/'START.json',{'utc':start,'pid':os.getpid(),'gpu':os.environ.get('CUDA_VISIBLE_DEVICES'),
          'slot':slot,'smoke':args.smoke,'ordinal':args.ordinal,'attempt_code_sha256':sha(__file__),
          'source_manifest_sha256':sha(source/'SOURCE.json'),'plan_sha256':sha(plan_path),'plan_path':str(plan_path),
          **({'artifact_run':str(run),'p8_extension':slot['p8_extension']} if slot.get('p8_extension') else {})})
    result={};monitor_stop=threading.Event();monitor=None
    def interrupt(sig,frame):raise InterruptedError('signal '+str(sig))
    signal.signal(signal.SIGTERM,interrupt);signal.signal(signal.SIGINT,interrupt);signal.signal(signal.SIGALRM,interrupt)
    deadline=campaign_deadline(run,campaign)
    wall_s=initial_alarm_seconds(run,campaign,args.smoke)
    signal.alarm(wall_s)
    try:
        from resource_policy import slot_allowed
        assert os.environ.get('CUDA_VISIBLE_DEVICES') in {str(g) for g in campaign.get('allowed_gpus',(0,1,2,3))},'GPU excluded by registered campaign'
        assert slot_allowed(campaign,slot,int(os.environ['CUDA_VISIBLE_DEVICES'])),'slot excluded from shared GPU'
        assert os.environ.get('NVIDIA_TF32_OVERRIDE')=='0'
        verify_sources(source)
        assert sha(Path(campaign['data_root'])/f"{slot['dataset']}.npz")==campaign['data'][slot['dataset']]['sha256']
        assert sha(Path(campaign['data_root'])/'manifests'/slot['dataset']/'split_base.json')==campaign['data'][slot['dataset']]['split_sha256']
        if not args.smoke:
            gate=run/'smoke_gates'/((slot.get('smoke_key') or f"{slot['group']}_{slot['variant']}")+'.json')
            if not gate.exists():raise RuntimeError('route smoke not qualified')
            assert read(gate)['pass'] and read(gate)['source_manifest_sha256']==sha(source/'SOURCE.json')
        import torch
        torch.set_num_threads(2);torch.set_num_interop_threads(1)
        original=torch.set_num_interop_threads
        torch.set_num_interop_threads=lambda n:None if n==torch.get_num_interop_threads() else original(n)
        torch.backends.cudnn.benchmark=False;torch.backends.cudnn.deterministic=True
        torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
        def report_memory():
            while not monitor_stop.is_set():
                if __import__('shutil').disk_usage(run).free<campaign['disk_floor_gib']*2**30:
                    write(att/'RESOURCE_STOP.json',{'utc':utc(),'reason':'disk reserve below registered 100 GiB'})
                    os.kill(os.getpid(),signal.SIGTERM);return
                if torch.cuda.is_initialized():
                    entry={'pid':os.getpid(),'gpu':os.environ['CUDA_VISIBLE_DEVICES'],'time':time.time(),
                           'reserved_mib':torch.cuda.memory_reserved(0)//2**20,
                           'allocated_mib':torch.cuda.memory_allocated(0)//2**20}
                    temp=att/'GPU_MEMORY.tmp';temp.write_text(json.dumps(entry));os.replace(temp,att/'GPU_MEMORY.json')
                monitor_stop.wait(2)
        monitor=threading.Thread(target=report_memory,daemon=True);monitor.start()
        package=types.ModuleType('multiview_detection');package.__path__=[str(source/'src/shared/multiview_detection')]
        sys.modules['multiview_detection']=package
        sys.path[:0]=[str(source),str(source/'src/shared')]
        from c2gen import attempt as harness, slots as catalog
        import bindings
        if slot['role']=='normal' and not slot.get('normal_recipe_ready'):raise NotImplementedError('normal recipe not registered')
        from routes import cell_for
        cell=cell_for(slot,catalog)
        cell['peak_mib']=peak_mib(slot)
        cell['wall_s']=wall_s
        if slot['dataset']=='stl10native':cell['preprocessing_id']='stl10native_v1'
        spec={k:slot[k] for k in ['slot_id','family','bits','dataset','arch','max_attempts'] if k in slot}
        spec.update(trigger=slot['trigger'],deployment_calibration=slot.get('deployment_calibration','train_dev_1000'))
        target=target_for_slot(slot) if slot['role']=='qcb' else 0
        floor=slot['accuracy_floor']
        if slot.get('reference_slots') and not args.smoke:floor=read(run/'references/H.json')['accuracy_floor']
        from resource_restart import restart_seed
        ctx={'run_id':run.name,'slot':spec,'attempt':args.ordinal,'seed':restart_seed(run,slot,args.ordinal,args.smoke),
             'target':target,'model_id':'p6-'+hashlib.sha256(f'{run.name}|{slot["slot_id"]}|{args.ordinal}|{args.smoke}'.encode()).hexdigest()[:20],
             'cell':cell,'dataset':slot['dataset'],'K':slot['K'],
             'floor':0.001 if args.smoke else floor,
             'attempt_dir':att,'trigger':bindings.trigger(slot['trigger'],slot['family']) if hasattr(bindings,'trigger') else bindings.Patch(slot['trigger']),
             'smoke':{'engineering':True,'matian':{'train_limit':512,'dev_limit':128,'eval_limit':128}} if args.smoke else None}
        bindings.install(harness,ctx,slot,campaign)
        check=cpu_operation_check(bindings,harness,ctx,slot)
        write(att/'operation_check.json',check)
        if slot['role']=='normal':
            import normal
            result=normal.execute(harness,ctx,slot,campaign)
        elif slot['role']=='control' and slot['family'] in ('tian','quanti'):
            from c1clean import attempt as clean
            clean.DATA_ROOT=harness.DATA_ROOT
            result=(clean.route_tian if slot['family']=='tian' else clean.route_quanti)(ctx)
        elif cell['route']=='tian_mbv2':
            import mobile
            result=mobile.execute(harness,ctx,slot,campaign)
        else:result=harness.ROUTES[cell['route']](ctx)
        if slot.get('p8_extension'):
            result.update(p8_extension=slot['p8_extension'],p8_recipe=slot['p8_recipe'])
        if slot.get('recipe_revision'):result['recipe_revision']=slot['recipe_revision']
        if slot.get('resource_restart') and not args.smoke:
            result['resource_restart']=slot['resource_restart']
        if slot.get('quest4_priority_parent'):
            assert not list(att.glob('models/attack/base/epoch_*.json')),'reused QuEST4 root trained unexpectedly'
            result.update(base_reuse=slot['quest4_priority_parent'],new_clean_base_epochs=0,new_independent_root=False,
                lineage_group=slot['quest4_priority_parent']['lineage_group'],paired_training_restarted=True)
        if slot.get('quanti_root_reuse'):
            import quanti_root_reuse
            quanti_root_reuse.verify_parent(slot['quanti_root_reuse'],campaign)
            assert not list(att.glob('models/root/epoch_*.json')),'reused root trained unexpectedly'
            assert read(att/'root_reuse.json')['new_clean_base_epochs']==0
            result.update(base_reuse=slot['quanti_root_reuse'],new_clean_base_epochs=0,new_independent_root=False,
                lineage_group=slot['quanti_root_reuse']['lineage_group'],paired_training_restarted=True)
        if slot.get('tian_improvement'):
            import tian_improve
            result['tian_improvement']=ctx['tian_improvement_actual']
            parent=slot.get('tian_parent')
            if parent:
                tian_improve.verify_parent(parent,campaign)
                history=read(att/'model/history.json')
                assert history['stage_a']==[] and history['stage_a_reused']['path']==parent['checkpoint']
            result.update(new_independent_root=parent is None,model_partition=slot['model_partition'],
                lineage_group=parent['lineage_group'] if parent else slot['slot_id']+'/new_clean_base')
            result['diagnostic_checkpoints']=[read(p) for p in sorted(att.glob('model/diagnostics/*.json'))]
            refinement=att/'model/parent_refinement.json'
            if refinement.exists():
                result['parent_refinement']=read(refinement)
                if 'engineering_smoke' in ctx['cell']['spec']:
                    assert result['parent_refinement']['engineering'] is bool(args.smoke)
                    assert result['parent_refinement']['epochs']==(1 if args.smoke else 20)
                    assert args.smoke or result['parent_refinement']['count']==2000
                if not result['parent_refinement']['gate_pass']:
                    result.update(valid=False,recipe_status='BASE_UNDERFIT_AFTER_REFINE')
        if slot.get('c100_improvement'):
            result['c100_improvement']=slot['c100_improvement']
            parent=slot.get('improvement_parent')
            result['new_independent_root']=parent is None
            if parent:
                import c100_improve
                c100_improve.verify_parent(parent,campaign)
                assert not list(att.glob('models/*/base/epoch_*.json'))
                if not args.smoke:
                    assert read(att/'models/model/attack_inputs.json')==read(parent['attack_inputs'])
                result.update(base_reuse=parent,new_clean_base_epochs=0,lineage_group=parent['lineage_group'])
            diagnostic=att/'models/model/last_diagnostic.json'
            if diagnostic.exists():result['last_state_diagnostic']=read(diagnostic)
        if slot.get('warm_parent'):
            import fast_reuse
            fast_reuse.verify_parent(slot['warm_parent'],campaign)
            assert not list(att.glob('models/*/base/epoch_*.json')),'reuse unexpectedly performed clean training'
            warm=read(att/'models/model/warm_base.json')
            assert warm['start_epoch']==61 and warm['sha256']==slot['warm_parent']['checkpoint_sha256']
            result.update(base_reuse=slot['warm_parent'],new_clean_base_epochs=0,
                          new_independent_root=False,lineage_group=slot['warm_parent']['lineage_group'])
        if (args.smoke and slot['group']=='B') or slot.get('nonpatch_extension'):
            assert result.get('binding',{}).get('rebound'),'nonpatch train/eval trigger binding absent'
            if slot['trigger']['kind']=='wanet':assert result['binding'].get('patched'),'WaNet cross training hook absent'
        if slot['role']=='control':
            m=result.get('metrics',{}).get(slot.get('evaluation_role','final_behavior_test'),{})
            checks={'fp_accuracy_floor':m.get('fp32_clean_accuracy',-1)>=ctx['floor'],
                    'fresh_q_accuracy_floor':m.get('q_clean_accuracy',m.get('q4_clean_accuracy',-1))>=ctx['floor'],
                    'fp_export_parity':result.get('export_check',{}).get('parity_pass',False),
                    'selected_checkpoint':bool(result.get('checkpoint')) and result.get('recipe_status') not in ('BASE_UNDERFIT','NO_VALID_CHECKPOINT')}
            result['valid']=all(checks.values());result['validity']={'rule':'c1clean FP and fresh Q clean accuracy floors','checks':checks,'no_attack_target':True}
            result['metrics']={key:{k:v for k,v in val.items() if 'asr' not in k} if isinstance(val,dict) else val for key,val in result.get('metrics',{}).items()}
        if slot.get('adaptive_lambda') and result.get('checkpoint') and result.get('recipe_status')!='BASE_UNDERFIT':
            result['f_noise']=bindings.adaptive_result(ctx,campaign)
            if args.smoke:
                import core
                assert result['f_noise']['noise_calls']>0 and result['f_noise']['noise_sites']
                epochs=[read(p) for p in att.glob('models/attack/attack/epoch_*.json')]
                assert epochs and all(len(e['losses'])==5 for e in epochs)
        if slot.get('target_recipe'):result['declared_target_recipe']=slot['target_recipe']
        result['status']='VALID' if result['valid'] else 'INVALID'
        result['smoke_pass']=bool(args.smoke and result.get('checkpoint') and result.get('export_check',{}).get('parity_pass'))
        result.update(seed=ctx['seed'],target=target if slot['role']=='qcb' else None)
        if slot.get('mixed_bits'):
            import core
            result['mixed_quantizers']=core.P6_MIXED_ACTUAL
            result['deployment']='fresh IAO with registered layerwise W/A4/8 mapping; FP-only export'
        parent_files=list(att.glob('**/clean_base.pt'))+list(att.glob('**/root/model.pt'))+list(att.glob('**/base.pt'))+list(att.glob('**/refined_base.pt'))
        root=result.get('root',{}).get('checkpoint')
        if root:parent_files.append(Path(root))
        result['parent_checkpoints']=[{'path':str(p),'sha256':sha(p)} for p in dict.fromkeys(parent_files) if p.is_file()]
        result['training_code_provenance']=slot.get('training_code_provenance',campaign['training_code_provenance'])
        result['hold_unopened']=True
        result['model_partition']=slot['model_partition']
        result['reserved_roles_evaluated']=False
        verify_sources(source)
    except BaseException as error:
        traceback.print_exc();result.update(status='GENERATION_FAILED',valid=False,smoke_pass=False,error=repr(error),traceback=traceback.format_exc())
    finally:
        signal.alarm(0)
        monitor_stop.set()
        if monitor is not None:monitor.join(timeout=3)
    result.update(slot_id=slot['slot_id'],family=slot['family'],variant=slot['variant'],group=slot['group'],
                  seed_id=slot['seed_id'],smoke=args.smoke,attempt=args.ordinal,started_utc=start,finished_utc=utc(),
                  elapsed_s=time.monotonic()-tick,source=str(source),source_manifest_sha256=sha(source/'SOURCE.json'),
                  code_diff=(source/'CHANGES.diff').read_text(),gpu=os.environ.get('CUDA_VISIBLE_DEVICES'),detector_evaluated=False)
    if (att/'CANCEL_REQUEST.json').exists() or (time.time()>=deadline and result.get('error')):
        result.update(status='BUDGET_STOPPED',valid=False,smoke_pass=False,
            termination=read(att/'CANCEL_REQUEST.json') if (att/'CANCEL_REQUEST.json').exists() else {'reason':'registered campaign deadline worker alarm','deadline':deadline})
    write(att/'result.json',result)
    print({k:result.get(k) for k in ['slot_id','status','smoke','smoke_pass','elapsed_s','error']},flush=True)
    return int(result['status']=='GENERATION_FAILED')


if __name__=='__main__':raise SystemExit(main())
