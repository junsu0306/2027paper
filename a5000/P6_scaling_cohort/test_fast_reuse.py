"""Reuse must skip all clean epochs, preserve attack settings and reject changes."""
import tempfile
import unittest
from pathlib import Path
from fast_reuse import register_reuse, verify_parent


class ReuseTests(unittest.TestCase):
    def test_zero_base_epochs_for_smoke_and_full_training(self):
        parent={'checkpoint':'parent.pt','checkpoint_sha256':'a','record':'record.json',
                'record_sha256':'b','selected_epoch':48,'validation':{'clean_accuracy':.618},'lineage_group':'parent1'}
        for cap in (1,80):
            plan={'constants':{'base_max_epochs':1,'attack_max_epochs':cap},
                  'tuning_config':{'base_epochs':1,'attack_epochs':cap,'attack_optimizer':{'lr':.0001}}}
            job={}
            register_reuse(plan,job,parent)
            self.assertEqual(list(range(job['warm_base']['start_epoch'],plan['constants']['base_max_epochs']+1)),[])
            self.assertEqual(plan['tuning_config']['attack_epochs'],cap)
            self.assertEqual(plan['constants']['attack_max_epochs'],cap)
            self.assertEqual(plan['tuning_config']['attack_optimizer'],{'lr':.0001})
            self.assertFalse(job['new_independent_root'])

    def test_changed_checkpoint_is_rejected_before_loading(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'parent.pt';path.write_bytes(b'changed')
            with self.assertRaisesRegex(RuntimeError,'clean parent changed: checkpoint'):
                verify_parent({'checkpoint':str(path),'checkpoint_sha256':'registered-digest'}, {})


if __name__=='__main__':unittest.main()
