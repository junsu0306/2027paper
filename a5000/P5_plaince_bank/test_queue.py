"""Behavioral checks for P5 quotas, failure gates and P4 isolation."""
import importlib.util, subprocess, sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import supervise as S
from common import read, write, campaign_deadline


def slot(n,group='PC',cell='cifar10'):
    return {'slot_id':f'{group}-{cell}-{n}','dataset':cell,'arch':'resnet18','round':n,
            'group':group,'max_attempts':3,'smoke_key':cell,'peak_mib':6500}


def outcome(root,s,status,n=1):
    write(root/'models'/s['slot_id']/f'attempt{n}/result.json',{'status':status})


class QueueTests(unittest.TestCase):
    def test_budget_summary_distinguishes_interrupted_from_unstarted(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);a,b=slot(1),slot(2)
            outcome(root,a,'BUDGET_STOPPED')
            self.assertEqual(S.budget_terminal_status(root,a),'BUDGET_STOPPED')
            self.assertEqual(S.budget_terminal_status(root,b),'SKIPPED_CAMPAIGN_BUDGET')

    def test_failure_gate_uses_first_ten_and_all_three_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);slots=[slot(n) for n in range(1,12)];plan={'slots':slots}
            for s in slots[:4]+slots[10:]:
                for n in range(1,4):outcome(root,s,'INVALID',n)
            self.assertFalse(S.cell_failure_gate(root,plan,slots[0]))
            for n in range(1,3):outcome(root,slots[4],'INVALID',n)
            self.assertFalse(S.cell_failure_gate(root,plan,slots[0]))
            outcome(root,slots[4],'INVALID',3)
            self.assertTrue(S.cell_failure_gate(root,plan,slots[0]))
            self.assertFalse(S.cell_failure_gate(root,plan,slot(1,cell='gtsrb')))

    def test_spares_wait_for_all_main_and_fill_only_deficit(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);main=[slot(n) for n in range(1,101)];other=slot(1,cell='gtsrb')
            a,b=slot(101,'PCX'),slot(102,'PCX');plan={'slots':main+[other,a,b]}
            for s in main[:99]:outcome(root,s,'VALID')
            for n in range(1,4):outcome(root,main[-1],'INVALID',n)
            self.assertEqual(S.dependency(root,plan,a),'WAIT_STAGE1')
            outcome(root,other,'VALID')
            self.assertIsNone(S.dependency(root,plan,a))
            self.assertEqual(S.dependency(root,plan,b),'WAIT_SPARE_ORDER')
            active=[{'slot':a,'smoke':False}]
            self.assertFalse(S.quota_available(root,plan,b,active))
            outcome(root,a,'VALID')
            self.assertEqual(S.dependency(root,plan,b),'SKIPPED_CONDITION')
            self.assertTrue(S.quota_available(root,plan,main[0],active))

    def test_combined_p4_p5_worker_and_memory_limits(self):
        plan={'max_workers_per_gpu':2};s=slot(1)
        existing={'slot':slot(2),'external_run':'P4'}
        with patch.object(S,'credit',return_value=5000):
            self.assertFalse(S.fits(Path('/tmp'),plan,s,[existing,existing],20000))
            self.assertFalse(S.fits(Path('/tmp'),plan,s,[existing],7523))
            self.assertTrue(S.fits(Path('/tmp'),plan,s,[existing],15000))
            self.assertFalse(S.fits(Path('/tmp'),plan,s,[existing],8000))

    def test_pause_preserves_p4_wall_budget_and_resumes(self):
        spec=importlib.util.spec_from_file_location('p4common',Path(__file__).resolve().parents[1]/'P4_confirmation_cohort/common.py')
        p4=importlib.util.module_from_spec(spec);spec.loader.exec_module(p4)
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'BUDGET_START.json',{'time':0})
            plan={'wall_limit_days':7};write(root/'budget_pauses/P5/START.json',{'time':48*3600})
            self.assertEqual(p4.campaign_deadline(root,plan,now=72*3600),192*3600)
            write(root/'budget_pauses/P5/END.json',{'time':120*3600})
            self.assertEqual(p4.campaign_deadline(root,plan,now=200*3600),240*3600)
            self.assertEqual(campaign_deadline(root,plan,now=200*3600),240*3600)

    def test_p5_cancellation_never_signals_p4(self):
        children=[]
        try:
            for label in ('P5_plaince_bank/attempt.py','P4_confirmation_cohort/attempt.py'):
                children.append(subprocess.Popen([sys.executable,'-c','import time; time.sleep(120)',label],start_new_session=True))
            with tempfile.TemporaryDirectory() as d,patch.object(S,'event'),patch.object(S,'commit'):
                root=Path(d);metas=[{'pid':p.pid,'smoke':False,'slot':slot(i),'ordinal':1} for i,p in enumerate(children)]
                S.stop_budget_workers(root,metas)
                self.assertEqual(children[0].wait(timeout=5),-15)
                self.assertIsNone(children[1].poll())
                self.assertFalse((root/'models'/slot(1)['slot_id']/'attempt1/CANCEL_REQUEST.json').exists())
        finally:
            for p in children:
                if p.poll() is None:p.terminate()
                p.wait(timeout=5)

    def test_either_p5_budget_limit_stops(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'BUDGET_START.json',{'time':0});plan={'wall_limit_days':3,'worker_limit_hours':480}
            for hours,workers,expected in ((71,479,False),(72,479,True),(71,480,True)):
                with patch.object(S.time,'time',return_value=hours*3600),patch.object(S,'worker_hours',return_value=workers):
                    self.assertEqual(S.budget_hit(root,plan),expected)


if __name__=='__main__':unittest.main()
