import types
import unittest
from unittest.mock import patch

import torch
from attempt import cpu_operation_check


class CpuOperationRngTests(unittest.TestCase):
    def exercise(self, fail=False):
        before = torch.get_rng_state().clone()
        calls = []

        def check(harness, ctx, slot):
            calls.append((harness, ctx, slot))
            torch.rand(17)
            if fail:
                raise ValueError('operation check failed')
            return {'pass': True}

        bindings = types.SimpleNamespace(operation_check=check)
        with patch.object(torch.cuda, 'device_count', return_value=4), \
                patch.object(torch.cuda, 'get_rng_state', side_effect=AssertionError('CUDA RNG accessed')) as get_state, \
                patch.object(torch.cuda, 'set_rng_state', side_effect=AssertionError('CUDA RNG changed')) as set_state:
            if fail:
                with self.assertRaisesRegex(ValueError, 'operation check failed'):
                    cpu_operation_check(bindings, 'harness', {'ctx': 1}, {'slot': 2})
            else:
                self.assertEqual(cpu_operation_check(bindings, 'harness', {'ctx': 1}, {'slot': 2}), {'pass': True})
            get_state.assert_not_called()
            set_state.assert_not_called()
        self.assertEqual(calls, [('harness', {'ctx': 1}, {'slot': 2})])
        self.assertTrue(torch.equal(before, torch.get_rng_state()))
        self.assertFalse(torch.cuda.is_initialized())

    def test_visible_devices_do_not_initialize_cuda_and_cpu_rng_is_restored(self):
        self.exercise()

    def test_failed_check_propagates_error_and_restores_cpu_rng(self):
        self.exercise(fail=True)


if __name__ == '__main__':
    unittest.main()
