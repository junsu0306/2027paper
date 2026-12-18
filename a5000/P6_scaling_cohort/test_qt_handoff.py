"""Ownership must block new QT starts without suppressing existing delivery."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import priority_v10 as P
import supervise as S
import deliver as D
from common import write
from test_priority_v10 import slot, plan, done


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.qt=slot('qt','QT');self.tiny=slot('tiny');self.np=slot('np','NP',nonpatch_extension=True)
        self.dev={**slot('dev','T4D'),'tian_improvement':{'arm':'lr','parent_refine_epochs':20}}
        self.p=plan([self.qt,self.tiny,self.np,self.dev])
        self.p['priority_policy']['parallel_main_groups']={'targets':{'TQ':2,'NP':3,'QT':3},'tie_order':['NP','QT','TQ']}
        self.p['qt_receiver_handoff']={'slot_ids':['qt']}
        self.p['tian_priority_focus']={'development_slots':['dev']}
        write(self.root/'CPU_QUALIFIED.json',{})

    def tearDown(self):self.tmp.cleanup()

    def test_sender_cannot_admit_transferred_main_or_spare(self):
        for spare in (False,True):
            s={**self.qt,'spare':spare}
            self.assertEqual(P.dependency(self.root,self.p,s),'SKIPPED_TRANSFERRED_TO_2080')

    def test_transferred_success_and_failure_delivery_remain_permitted(self):
        self.assertTrue(D.permitted_package(Path('qt'),self.p))
        self.assertIn(self.qt,D.enabled_slots(self.p))
        done(self.root,self.qt)
        self.assertTrue(S.terminal(self.root,self.qt))

    def test_tiny_waits_until_comparison_terminal_but_np_does_not(self):
        self.assertEqual(P.dependency(self.root,self.p,self.tiny),'WAIT_TIAN_DEVELOPMENT_PRIORITY')
        self.assertIsNone(P.dependency(self.root,self.p,self.np))
        self.assertIsNone(P.dependency(self.root,self.p,self.dev))
        done(self.root,self.dev)
        self.assertIsNone(P.dependency(self.root,self.p,self.tiny))

    def test_handoff_is_not_model_invalidity(self):
        with patch.object(S,'event'),patch.object(S,'commit'):
            S.skip(self.root,self.qt,'SKIPPED_TRANSFERRED_TO_2080')
        self.assertTrue(S.terminal(self.root,self.qt))
        self.assertFalse(S.passed(self.root,self.qt))
        self.assertEqual(S.records(self.root,self.qt),[])

    def test_unmodified_plans_keep_existing_behavior(self):
        del self.p['qt_receiver_handoff'];del self.p['tian_priority_focus']
        self.assertIsNone(P.dependency(self.root,self.p,self.qt))
        self.assertIsNone(P.dependency(self.root,self.p,self.tiny))


if __name__=='__main__':unittest.main()
