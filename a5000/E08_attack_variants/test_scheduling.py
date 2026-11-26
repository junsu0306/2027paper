"""Regression coverage for a failed early variant starving later batches."""
import tempfile
from pathlib import Path

from common import write
from supervise import select_candidate, smoke_key


def main():
    with tempfile.TemporaryDirectory(prefix='e08-queue-test-') as temporary:
        run = Path(temporary)

        def slot(name, batch, passed=None, source=None):
            source = source or run / 'sources' / name
            if not source.exists():
                write(source / 'SOURCE.json', {'fixture': name})
            value = {'slot_id': name, 'family': 'fixture', 'variant': source.name,
                     'source': str(source), 'batch': batch, 'max_attempts': 4}
            if passed is not None:
                write(run / 'smoke_gates' / (smoke_key(value) + '.json'), {'pass': passed})
            return (run / f'batch{batch}.json', value)

        blocked = slot('blocked', 1, False)
        running = slot('running', 1, True)
        later = slot('later', 2, True)
        slots = [blocked, running, later]
        result = select_candidate(run, slots, set(), {'running'}, set())
        assert result[1]['slot_id'] == 'later' and result[2] is False
        assert select_candidate(run, slots, {'later'}, {'running'}, set()) is None
        assert select_candidate(run, slots, set(), set(), set())[1]['slot_id'] == 'running'

        smoke = slot('smoke-seed1', 2)
        sibling = slot('smoke-seed2', 2, source=Path(smoke[1]['source']))
        following = slot('following', 3, True)
        slots = [blocked, smoke, sibling, following]
        result = select_candidate(run, slots, set(), set(), set())
        assert result[1]['slot_id'] == 'smoke-seed1' and result[2] is True
        result = select_candidate(run, slots, set(), {'smoke-seed1'}, {smoke_key(smoke[1])})
        assert result[1]['slot_id'] == 'following'
        print('PASS: blocked early batch, running earlier slot, priority, and shared smoke admission')


if __name__ == '__main__':
    main()
