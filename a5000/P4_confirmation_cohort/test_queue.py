"""Exercise campaign time limits and isolation of P4-owned processes."""
import subprocess,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import supervise
from common import write


class BudgetExtension(unittest.TestCase):
    def test_extended_campaign_continues_after_old_wall_limit(self):
        with tempfile.TemporaryDirectory() as d,patch.object(supervise.time,'time',return_value=30*3600),patch.object(supervise,'worker_hours',return_value=200):
            run=Path(d);write(run/'BUDGET_START.json',{'time':0})
            self.assertTrue(supervise.budget_hit(run,{'wall_limit_days':1,'worker_limit_hours':192}))
            self.assertFalse(supervise.budget_hit(run,{'wall_limit_days':2,'worker_limit_hours':384}))

    def test_extended_campaign_stops_at_either_registered_limit(self):
        with tempfile.TemporaryDirectory() as d:
            run=Path(d);write(run/'BUDGET_START.json',{'time':0})
            plan={'wall_limit_days':2,'worker_limit_hours':384}
            for elapsed,hours,hit in ((48*3600-1,383.9,False),(48*3600,300,True),(30*3600,384,True)):
                with self.subTest(elapsed=elapsed,hours=hours),patch.object(supervise.time,'time',return_value=elapsed),patch.object(supervise,'worker_hours',return_value=hours):
                    self.assertEqual(supervise.budget_hit(run,plan),hit)


class StopScope(unittest.TestCase):
    def test_only_p4_process_is_stopped(self):
        children=[]
        try:
            for label in ('P4_confirmation_cohort/attempt.py','P3_long_queue/attempt.py'):
                children.append(subprocess.Popen([sys.executable,'-c','import time; time.sleep(120)',label],start_new_session=True))
            with tempfile.TemporaryDirectory() as d,patch.object(supervise,'event'),patch.object(supervise,'commit'):
                run=Path(d);metas=[{'pid':p.pid,'smoke':False,'slot':{'slot_id':f'test-{i}'},'ordinal':1} for i,p in enumerate(children)]
                supervise.stop_budget_workers(run,metas)
                self.assertEqual(children[0].wait(timeout=5),-15)
                self.assertIsNone(children[1].poll())
                self.assertTrue((run/'models/test-0/attempt1/CANCEL_REQUEST.json').exists())
                self.assertFalse((run/'models/test-1/attempt1/CANCEL_REQUEST.json').exists())
        finally:
            for p in children:
                if p.poll() is None:p.terminate()
                p.wait(timeout=5)


if __name__=='__main__':unittest.main()
