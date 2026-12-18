import math
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from common import write
from runtime_limits import attempt_limit_seconds, initial_alarm_seconds


class RuntimeLimits(unittest.TestCase):
    def test_default_legacy_limit_and_approved_extension(self):
        self.assertEqual(attempt_limit_seconds({}),36*3600)
        self.assertEqual(attempt_limit_seconds({'attempt_limit_hours':72}),72*3600)

    def test_smoke_is_not_extended(self):
        self.assertEqual(attempt_limit_seconds({'attempt_limit_hours':72},True),3600)

    def test_invalid_or_unbounded_limit_rejected(self):
        for value in (0,-1,73,math.inf,math.nan):
            with self.assertRaises(ValueError):attempt_limit_seconds({'attempt_limit_hours':value})

    def test_original_budget_origin_and_absolute_deadline_clipping(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);write(root/'BUDGET_START.json',{'time':1000})
            old={'wall_limit_days':6};new={'wall_limit_days':9,'attempt_limit_hours':72}
            from common import campaign_deadline
            self.assertEqual(campaign_deadline(root,new)-campaign_deadline(root,old),72*3600)
            self.assertEqual(initial_alarm_seconds(root,new,now=1000+9*86400-50),50)
            self.assertEqual(initial_alarm_seconds(root,new,now=1001),72*3600)
            self.assertEqual(initial_alarm_seconds(root,new,True,now=1001),3600)


if __name__=='__main__':unittest.main()
