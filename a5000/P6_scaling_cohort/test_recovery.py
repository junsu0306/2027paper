"""Recovery scheduling, cancellation and immutable delivery boundary checks."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import supervise as S
import deliver as D
import carryover
from common import write
from test_queue import slot


class RecoveryTests(unittest.TestCase):
    def test_recovery_uses_spare_capacity_without_waiting_for_tiny(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'CPU_QUALIFIED.json',{})
            fast={**slot(1,cell='tiny'),'warm_parent':{},'tiny_quest8_extension':True}
            fast['warm_parent']={'lineage':'parent'}
            new={**slot(1),'concurrent_recovery':True,'recovery_route_order':0}
            old=slot(2)
            plan={'slots':[fast,new,old]}
            self.assertIsNone(S.dependency(root,plan,new))
            self.assertEqual(S.dependency(root,plan,old),'WAIT_PRIORITY_TINY_QUEST8_FAST')
            self.assertLess(carryover.order(fast),carryover.order(new))

    def test_cancelled_is_terminal_without_rewriting_old_skip(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);s={**slot(1,cell='stl10native'),'excluded_by_user':True}
            path=root/'slot_status'/f"{s['slot_id']}.json"
            write(path,{'status':'SKIPPED_NO_PATH'});before=path.read_bytes()
            self.assertTrue(S.terminal(root,s))
            self.assertEqual(S.dependency(root,{'slots':[s]},s),'SKIPPED_CANCELLED')
            self.assertEqual(path.read_bytes(),before)
            self.assertEqual(D.enabled_slots({'slots':[s]}),[])
            self.assertFalse(D.permitted_package(root/'delivery'/s['slot_id'],{'slots':[s]}))
            with self.assertRaises(AssertionError):D.package_slot(root,s)

    def test_three_workers_still_require_memory_and_reserve(self):
        small={**slot(1),'peak_mib':3000}
        existing={'slot':{**slot(2),'peak_mib':8000}}
        with patch.object(S,'credit',return_value=7000):
            self.assertTrue(S.fits(Path('/tmp'),{'max_workers_per_gpu':3},small,[existing]*2,8000))
            self.assertFalse(S.fits(Path('/tmp'),{'max_workers_per_gpu':3},small,[existing]*3,20000))
            self.assertFalse(S.fits(Path('/tmp'),{'max_workers_per_gpu':3},small,[existing]*2,4023))

    def test_running_profile_binds_pid_source_and_attempt(self):
        meta={'pid':17,'ordinal':1,'source_manifest_sha256':'abc','slot':slot(1)}
        p={'slot_id':meta['slot']['slot_id'],'ordinal':1,'source_manifest_sha256':'abc',
           'observed_peak_mib':7000,'reserved_mib':8024,'margin_mib':1024}
        self.assertEqual(S.reserved_peak({'running_reservations':{'17':p}},meta),8024)
        self.assertEqual(S.reserved_peak({'running_reservations':{'17':p}},{**meta,'ordinal':2}),6500)
        with self.assertRaises(AssertionError):
            S.reserved_peak({'running_reservations':{'17':{**p,'margin_mib':512}}},meta)


if __name__=='__main__':unittest.main()
