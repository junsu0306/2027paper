"""Exercise actual process isolation of the user-requested one-day stop."""
import subprocess,sys,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import supervise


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
