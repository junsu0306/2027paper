"""P4 identity and quota preservation, priority ordering and budget ownership."""
import datetime,subprocess,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import carryover as C
import supervise as S
from common import write,charged_seconds


def slot(n):
    return {'slot_id':f'P4-NB2-tiny-ma8-s{n}','group':'NB2','round':n,'role':'qcb',
            'variant':'ma8','dataset':'tinyimagenet','max_attempts':3,'smoke_key':'ma8',
            'valid_quota':4,'quota_key':'NB2/tiny/ma8'}


def fixture(root):
    p4=root/'P4';p6=root/'P6';p4.mkdir();p6.mkdir()
    original={'slots':[slot(n) for n in range(1,7)],'data':{},'p6_delegated_slots':[slot(4)['slot_id']]}
    write(p4/'plan.json',original);write(p4/'CPU_QUALIFIED.json',{})
    qt={'slot_id':'P6-QT-example','group':'QT','max_attempts':3,'queue_index':0}
    plan={'p4_run':str(p4),'slots':[qt],'carryover':{'p4_plan':'plan.json','slots':original['slots'][3:]}}
    return p4,p6,plan


def valid(root,s):write(root/'models'/s['slot_id']/'attempt1/result.json',{'status':'VALID'})


class CarryoverTests(unittest.TestCase):
    def test_fast_reuse_precedes_and_blocks_new_independent_t8(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));qt=plan['slots'][0]
            original={'slot_id':'P6-T8-original','group':'T8','round':1,'max_attempts':3,'tiny_quest8_extension':True}
            fast={**original,'slot_id':'P6-T8F-fast','group':'T8F','warm_parent':{'lineage_group':'P4-parent'}}
            plan['slots'] += [original,fast]
            self.assertEqual(sorted([original,qt,fast],key=C.order),[fast,original,qt])
            self.assertEqual(S.dependency(p6,plan,original),'WAIT_PRIORITY_TINY_QUEST8_FAST')
            self.assertEqual(S.dependency(p6,plan,qt),'WAIT_PRIORITY_TINY_QUEST8_FAST')

    def test_measured_reservation_applies_only_to_exact_running_attempt(self):
        meta={'pid':123,'slot':{**slot(3),'peak_mib':12000},'ordinal':1,'source_manifest_sha256':'abc'}
        profile={'slot_id':meta['slot']['slot_id'],'ordinal':1,'source_manifest_sha256':'abc','observed_peak_mib':7054,'reserved_mib':9216}
        plan={'running_reservations':{'123':profile}}
        self.assertEqual(S.reserved_peak(plan,meta),9216)
        self.assertEqual(S.reserved_peak(plan,{**meta,'pid':124}),12000)
        self.assertEqual(S.reserved_peak(plan,{**meta,'ordinal':2}),12000)

    def test_tiny_quest8_extension_precedes_qt_and_carryover(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));qt=plan['slots'][0];carried=C.tasks(plan)[0]
            urgent={'slot_id':'P6-T8-tiny-quest8-s1','group':'T8','round':1,'max_attempts':3,'tiny_quest8_extension':True}
            plan['slots'].append(urgent)
            self.assertEqual(sorted([qt,carried,urgent],key=C.order),[urgent,qt,carried])
            self.assertEqual(S.dependency(p6,plan,qt),'WAIT_PRIORITY_TINY_QUEST8')
            self.assertEqual(S.dependency(p6,plan,carried),'WAIT_PRIORITY_TINY_QUEST8')
            valid(p6,urgent)
            self.assertEqual(S.dependency(p6,plan,carried),'WAIT_QT_COMPLETE')

    def test_quota_counts_successes_outside_carryover_list(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));s4,s5,s6=C.tasks(plan)
            for n in range(1,4):valid(p4,slot(n))
            valid(p6,plan['slots'][0])
            self.assertIsNone(S.dependency(p6,plan,s4))
            self.assertEqual(S.dependency(p6,plan,s5),'WAIT_SPARE_SEED')
            self.assertFalse(S.quota_available(p6,plan,s4,[{'slot':s4,'smoke':False}]))
            valid(p4,slot(4))
            self.assertTrue(S.terminal(p6,s4))
            self.assertEqual(S.dependency(p6,plan,s5),'SKIPPED_QUOTA_FILLED')
            self.assertEqual(S.dependency(p6,plan,s6),'SKIPPED_QUOTA_FILLED')

    def test_qt_then_carryover_then_tq_barrier(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));s=C.tasks(plan)[0];qt=plan['slots'][0]
            tq={'slot_id':'P6-TQ-example','group':'TQ','queue_index':81}
            self.assertEqual(sorted([tq,s,qt],key=C.order),[qt,s,tq])
            self.assertEqual(S.dependency(p6,plan,s),'WAIT_QT_COMPLETE')
            self.assertEqual(S.dependency(p6,plan,tq),'WAIT_NB2_HANDOFF')
            self.assertEqual(C.scheduler().dependency(p4,{'p6_delegated_slots':[s['slot_id']]},s),'WAIT_P6_OWNER')

    def test_worker_retains_p4_run_and_receives_p6_budget_only(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));s=C.tasks(plan)[0];command=C.command(p6,s,2)
            self.assertEqual(command[command.index('--run')+1],str(p4))
            self.assertEqual(command[command.index('--budget-run')+1],str(p6))
            self.assertEqual(command[command.index('--ordinal')+1],'2')
            self.assertIn('P4_confirmation_cohort/attempt.py',command[2])
            self.assertEqual(S.artifact_root(p6,s),p4)

    def test_transfer_charges_future_time_once_without_rewriting_history(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));start=p4/'models'/slot(4)['slot_id']/'attempt1/START.json'
            write(start,{'utc':'1970-01-01T00:00:00+00:00'})
            self.assertEqual(charged_seconds(start,p4,now=300),300)
            self.assertEqual(charged_seconds(start,p6,now=300),0)
            write(start.with_name('BUDGET_OWNER.json'),{'time':100,'budget_run':str(p6)})
            self.assertEqual(charged_seconds(start,p4,now=300),100)
            self.assertEqual(charged_seconds(start,p6,now=300),200)
            write(start.with_name('result.json'),{'elapsed_s':250})
            self.assertEqual(charged_seconds(start,p4,now=1000),100)
            self.assertEqual(charged_seconds(start,p6,now=1000),150)

    def test_p4_cannot_cancel_p6_owned_worker(self):
        with tempfile.TemporaryDirectory() as d:
            p4,p6,plan=fixture(Path(d));s=slot(4);start=p4/'models'/s['slot_id']/'attempt1/START.json'
            meta={'utc':'1970-01-01T00:00:00+00:00','slot':s,'ordinal':1,'smoke':False,'pid':987654}
            write(start,meta);write(start.with_name('BUDGET_OWNER.json'),{'time':100,'budget_run':str(p6)})
            module=C.scheduler()
            with patch.object(module,'live',return_value=True),patch.object(module.os,'killpg') as signal:
                module.stop_budget_workers(p4,[meta]);signal.assert_not_called()
            self.assertFalse(start.with_name('CANCEL_REQUEST.json').exists())

    def test_p6_cancels_delegated_p4_process_but_not_ordinary_p4(self):
        children=[]
        try:
            with tempfile.TemporaryDirectory() as d,patch.object(S,'event'),patch.object(S,'commit'):
                p4,p6,plan=fixture(Path(d));s=C.tasks(plan)[0]
                for i in range(2):children.append(subprocess.Popen([sys.executable,'-c','import time;time.sleep(120)','P4_confirmation_cohort/attempt.py','--run',str(p4)],start_new_session=True))
                base={'slot':s,'ordinal':1,'smoke':False}
                delegated={**base,'pid':children[0].pid,'budget_run':str(p6),'artifact_run':str(p4)}
                ordinary={**base,'pid':children[1].pid}
                S.stop_budget_workers(p6,[delegated,ordinary])
                self.assertEqual(children[0].wait(timeout=5),-15);self.assertIsNone(children[1].poll())
                self.assertTrue((p4/'models'/s['slot_id']/'attempt1/CANCEL_REQUEST.json').exists())
                self.assertFalse((p6/'models').exists())
        finally:
            for child in children:
                if child.poll() is None:child.terminate()
                child.wait(timeout=5)


if __name__=='__main__':unittest.main()
