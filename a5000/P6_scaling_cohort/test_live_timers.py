"""Worker identity checks against real disposable /proc entries, without attach."""
import os
import subprocess
import sys
import unittest
from unittest.mock import patch
import extend_live_timers as M


class LiveIdentity(unittest.TestCase):
    def setUp(self):
        self.child=subprocess.Popen([sys.executable,'-c','import time; time.sleep(30)',
            '/tmp/P6_scaling_cohort/attempt.py','--run','/tmp/p6-probe','--slot','probe','--ordinal','2'])
        self.addCleanup(self.cleanup)
        self.mock=patch.object(M.subprocess,'check_output',return_value=str(os.getpid())+'\n')
        self.mock.start();self.addCleanup(self.mock.stop)

    def cleanup(self):
        self.child.terminate();self.child.wait(timeout=5)

    def test_exact_pid_namespace_and_command_identity(self):
        pid,ticks=M.mapping('probe',self.child.pid,'/tmp/p6-probe','probe',2)
        self.assertEqual(pid,self.child.pid);self.assertTrue(ticks.isdigit())

    def test_wrong_slot_or_ordinal_rejected_before_alarm_update(self):
        with self.assertRaises(AssertionError):M.mapping('probe',self.child.pid,'/tmp/p6-probe','other',2)
        with self.assertRaises(AssertionError):M.mapping('probe',self.child.pid,'/tmp/p6-probe','probe',3)

    def test_missing_pid_rejected(self):
        with self.assertRaises(RuntimeError):M.mapping('probe',2147483647,'/tmp/p6-probe','probe',2)


if __name__=='__main__':unittest.main()
