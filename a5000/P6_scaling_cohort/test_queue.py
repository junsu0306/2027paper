"""Behavioral checks for P6 ordering, conditional quotas and campaign isolation."""
import subprocess,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import supervise as S
from common import write,campaign_deadline
from routes import priority,cell_for


def slot(n,spare=False,cell='cifar100',variant='ma8'):
    return {'slot_id':f'P6-{cell}-{variant}-{n}-{spare}','dataset':cell,'arch':'resnet18',
            'round':n,'group':'QTX' if spare else 'QT','max_attempts':3,'smoke_key':cell+variant,
            'peak_mib':6500,'spare':spare,'quota_key':f'QT_{cell}_resnet18_{variant}'}


def outcome(root,s,status,n=1):
    write(root/'models'/s['slot_id']/f'attempt{n}/result.json',{'status':status})


class QueueTests(unittest.TestCase):
    def test_worker_reconciliation_excludes_cpu_checks_with_slot_names(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for kind in ('models','smoke','cpu_checks'):
                write(root/kind/'P6-C8D-example'/'attempt1/START.json',{})
            self.assertEqual({p.parts[-4] for p in S.worker_starts(root)},{'models','smoke'})

    def test_c100_hold_blocks_only_registered_seed_retries(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'CPU_QUALIFIED.json',{})
            old=slot(1);new={**slot(1,variant='pat10'),'concurrent_recovery':True,
                           'c100_improvement':{'order':0}}
            plan={'slots':[old,new],'held_seed_retries':[old['slot_id']]}
            self.assertEqual(S.dependency(root,plan,old),'WAIT_C100_RECIPE_DIAGNOSIS')
            self.assertIsNone(S.dependency(root,plan,new))

    def test_first_three_each_need_three_invalid_and_group_isolation(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);slots=[slot(n) for n in range(1,5)];other=slot(1,variant='tian4');plan={'slots':slots+[other]}
            for s in slots[:2]:
                for n in range(1,4):outcome(root,s,'INVALID',n)
            for n in range(1,3):outcome(root,slots[2],'INVALID',n)
            self.assertFalse(S.cell_failure_gate(root,plan,slots[3]))
            outcome(root,slots[2],'INVALID',3)
            self.assertTrue(S.cell_failure_gate(root,plan,slots[3]))
            self.assertFalse(S.cell_failure_gate(root,plan,other))
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for s in slots[:3]:
                for n in range(1,4):outcome(root,s,'GENERATION_FAILED' if n==3 else 'INVALID',n)
            self.assertFalse(S.cell_failure_gate(root,plan,slots[3]))

    def test_later_main_waits_for_first_three(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'CPU_QUALIFIED.json',{})
            slots=[slot(n) for n in range(1,5)];plan={'slots':slots}
            self.assertEqual(S.dependency(root,plan,slots[3]),'WAIT_FIRST_THREE')
            for s in slots[:3]:outcome(root,s,'VALID')
            self.assertIsNone(S.dependency(root,plan,slots[3]))

    def test_all_main_precede_spares_despite_raw_priority(self):
        spare={**slot(1,True),'priority':11,'registration_index':0}
        main={**slot(1),'priority':31,'registration_index':100}
        self.assertEqual(sorted([spare,main],key=priority),[main,spare])
        self.assertEqual(spare['priority'],11)

    def test_spares_wait_for_all_main_and_reserve_only_deficit(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'CPU_QUALIFIED.json',{})
            main=[slot(n) for n in range(1,5)];other=slot(1,cell='gtsrb')
            a,b=slot(5,True),slot(6,True);plan={'slots':main+[other,a,b]}
            for s in main[:3]:outcome(root,s,'VALID')
            for n in range(1,4):outcome(root,main[-1],'INVALID',n)
            self.assertEqual(S.dependency(root,plan,a),'WAIT_MAIN_GROUPS')
            outcome(root,other,'VALID')
            self.assertIsNone(S.dependency(root,plan,a))
            self.assertEqual(S.dependency(root,plan,b),'WAIT_SPARE_ORDER')
            active=[{'slot':a,'smoke':False}]
            self.assertFalse(S.quota_available(root,plan,b,active))
            outcome(root,a,'VALID')
            self.assertEqual(S.dependency(root,plan,b),'SKIPPED_CONDITION')

    def test_combined_p4_p6_worker_and_memory_limits(self):
        plan={'max_workers_per_gpu':2};s=slot(1);existing={'slot':slot(2),'external_run':'P4'}
        with patch.object(S,'credit',return_value=5000):
            self.assertFalse(S.fits(Path('/tmp'),plan,s,[existing,existing],20000))
            self.assertFalse(S.fits(Path('/tmp'),plan,s,[existing],7523))
            self.assertTrue(S.fits(Path('/tmp'),plan,s,[existing],15000))
            self.assertFalse(S.fits(Path('/tmp'),plan,s,[existing],8000))

    def test_budget_summary_and_either_registered_limit(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);a,b=slot(1),slot(2);outcome(root,a,'BUDGET_STOPPED')
            self.assertEqual(S.budget_terminal_status(root,a),'BUDGET_STOPPED')
            self.assertEqual(S.budget_terminal_status(root,b),'SKIPPED_CAMPAIGN_BUDGET')
            write(root/'BUDGET_START.json',{'time':0});plan={'wall_limit_days':4,'worker_limit_hours':600}
            for hours,workers,expected in ((95,599,False),(96,599,True),(95,600,True)):
                with patch.object(S.time,'time',return_value=hours*3600),patch.object(S,'worker_hours',return_value=workers):
                    self.assertEqual(S.budget_hit(root,plan),expected)

    def test_p4_pauses_accumulate_without_resetting_start(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'BUDGET_START.json',{'time':0});plan={'wall_limit_days':7}
            write(root/'budget_pauses/P5/START.json',{'time':10*3600})
            write(root/'budget_pauses/P5/END.json',{'time':20*3600})
            write(root/'budget_pauses/P6/START.json',{'time':30*3600})
            self.assertEqual(campaign_deadline(root,plan,now=40*3600),188*3600)

    def test_p6_cancellation_never_signals_p4(self):
        children=[]
        try:
            for label in ('P6_scaling_cohort/attempt.py','P4_confirmation_cohort/attempt.py'):
                children.append(subprocess.Popen([sys.executable,'-c','import time; time.sleep(120)',label],start_new_session=True))
            with tempfile.TemporaryDirectory() as d,patch.object(S,'event'),patch.object(S,'commit'):
                root=Path(d);metas=[{'pid':p.pid,'smoke':False,'slot':slot(i),'ordinal':1} for i,p in enumerate(children)]
                S.stop_budget_workers(root,metas)
                self.assertEqual(children[0].wait(timeout=5),-15)
                self.assertIsNone(children[1].poll())
        finally:
            for p in children:
                if p.poll() is None:p.terminate()
                p.wait(timeout=5)

    def test_high_resolution_quanti_has_no_substitute(self):
        with self.assertRaisesRegex(NotImplementedError,'No registered native-resolution'):
            cell_for({'role':'qcb','family':'quanti','image_size':96},None)


if __name__=='__main__':unittest.main()
