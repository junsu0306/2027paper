import tempfile, unittest
from pathlib import Path
from unittest.mock import patch
import capacity
import supervise as S
from common import write


class CapacityTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.slot={'slot_id':'tb','source':'frozen','group':'TB','peak_mib':8192}
        self.plan={'slots':[self.slot],'max_workers_per_gpu':3,'capacity_profiles':{
            'tb':{'groups':['TB','TBX'],'source':'frozen','reserved_mib':8192}}}
    def tearDown(self):self.tmp.cleanup()
    def test_source_identity_is_required(self):
        self.assertIsNone(capacity.profile(self.plan,{**self.slot,'source':'other'}))
    def test_completed_peak_overrun_holds_admission(self):
        write(self.root/'models/tb/attempt1/result.json',{'gpu_peak':{'max_reserved_mib':8300}})
        with patch.object(capacity,'event'),patch.object(capacity,'commit'):
            capacity.observe(self.root,self.plan,[])
        self.assertTrue(capacity.blocked(self.root,self.plan,self.slot))
        self.assertFalse(S.fits(self.root,self.plan,self.slot,[],22000))
    def test_current_peak_overrun_holds_gpu_without_stopping_worker(self):
        meta={'slot':self.slot,'pid':42,'ordinal':1,'smoke':False}
        write(self.root/'models/tb/attempt1/GPU_MEMORY.json',{'pid':42,'reserved_mib':8300})
        with patch.object(capacity,'event'),patch.object(capacity,'commit'):
            capacity.observe(self.root,self.plan,[meta])
        other={**self.slot,'source':'other'}
        self.assertFalse(S.fits(self.root,self.plan,other,[meta],22000))
    def test_no_fourth_worker_and_headroom_preserved(self):
        meta={'slot':self.slot}
        self.assertFalse(S.fits(self.root,self.plan,self.slot,[meta]*3,50000))
        self.assertFalse(S.fits(self.root,self.plan,self.slot,[],9215))
        self.assertTrue(S.fits(self.root,self.plan,self.slot,[],9216))
    def test_two_profiled_tb_fit_without_credit(self):
        meta={'slot':self.slot}
        with patch.object(S,'credit',return_value=0):
            self.assertTrue(S.fits(self.root,self.plan,self.slot,[meta],20000))


if __name__=='__main__':unittest.main()
