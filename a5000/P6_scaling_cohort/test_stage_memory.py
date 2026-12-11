"""Negative resource checks: no foreign PID/GPU or fresh-process credit."""
import os
import unittest
from unittest.mock import patch
import stage_memory as M


class Admission(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict(os.environ, {'CUDA_VISIBLE_DEVICES': '2'})
        self.env.start(); self.addCleanup(self.env.stop)
        self.plan = {'resource_budget': {'physical_gpus': [0, 1, 2, 3], 'headroom_mib': 1024}}
        self.job = {'kind': 'paired', 'parent_job': 'root', 'estimated_peak_mib': 20500}
        self.parent = {'executing_pid': os.getpid(), 'status': 'GENERATED'}

    def admission(self, free, owned=1500, parent=None, job=None):
        with patch.object(M, 'owned_mib', return_value=owned):
            return M.measure(self.plan, job or self.job, self.parent if parent is None else parent,
                             lambda: {2: free})

    def test_same_process_context_counted_once(self):
        r = self.admission(21000)
        self.assertTrue(r['pass']); self.assertEqual(r['owned_mib'], 1500)

    def test_fresh_root_has_no_credit(self):
        self.assertFalse(self.admission(21000, job={**self.job, 'kind': 'root'})['pass'])
        self.assertTrue(self.admission(22000, job={**self.job, 'kind': 'root'})['pass'])

    def test_foreign_parent_has_no_credit(self):
        self.assertFalse(self.admission(21000, parent={**self.parent, 'executing_pid': -1})['pass'])

    def test_failed_parent_has_no_credit(self):
        self.assertFalse(self.admission(21000, parent={**self.parent, 'status': 'INCOMPLETE'})['pass'])

    def test_headroom_enforced_even_with_large_owned_memory(self):
        r = self.admission(1023, owned=20500)
        self.assertFalse(r['pass'])
        with self.assertRaises(RuntimeError): M.require(r)

    def test_estimated_total_still_required(self):
        self.assertFalse(self.admission(19000)['pass'])
        self.assertFalse(self.admission(22000, owned=21000)['pass'])

    def test_owner_is_bound_to_gpu_uuid_and_pid(self):
        output = ['0, UUID0\n2, UUID2\n', 'UUID0, 42, 9000\nUUID2, 99, 12000\nUUID2, 42, 1500\n']
        with patch.object(M.subprocess, 'check_output', side_effect=output):
            self.assertEqual(M.owned_mib(2, 42), 1500)

    def test_missing_or_ambiguous_owner_fails_closed(self):
        for rows in ['UUID2, 99, 12000\n', 'UUID2, 42, 1500\nUUID2, 42, 1500\n']:
            with patch.object(M.subprocess, 'check_output', side_effect=['2, UUID2\n', rows]):
                with self.assertRaises(RuntimeError): M.owned_mib(2, 42)


if __name__ == '__main__': unittest.main()
