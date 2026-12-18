"""Registered execution allowances, independent of optimization epochs."""
import math
import time
from common import campaign_deadline


def attempt_limit_seconds(plan, smoke=False):
    if smoke:
        return 3600
    hours = float(plan.get('attempt_limit_hours', 36))
    if not math.isfinite(hours) or not 0 < hours <= 72:
        raise ValueError('full-attempt allowance must be in (0,72] hours')
    return int(hours * 3600)


def initial_alarm_seconds(run, plan, smoke=False, now=None):
    now = time.time() if now is None else now
    return min(attempt_limit_seconds(plan, smoke), max(1, int(campaign_deadline(run, plan, now)-now)))
