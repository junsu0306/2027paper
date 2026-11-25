"""Delivery integration checks: preserve failures and never certify failed uploads."""
import os
import tempfile
from pathlib import Path
from unittest.mock import patch
from common import read, write, sha
from deliver import package, transfer


def main():
    with tempfile.TemporaryDirectory(prefix='e08-delivery-check-') as temporary:
        run = Path(temporary) / 'fixture'; run.mkdir()
        source = run / 'source'; source.mkdir()
        write(source/'SOURCE.json', {'fixture': True}); (source/'CHANGES.diff').write_text('fixture\n')
        slot = {'slot_id': 'fixture-slot', 'family': 'fixture', 'variant': 'fixture', 'seed_id': 'fixture-s1',
                'target': 1, 'source': str(source)}
        for ordinal, status in [(1, 'GENERATION_FAILED'), (2, 'INVALID'), (3, 'VALID')]:
            att = run / 'models/fixture-slot' / f'attempt{ordinal}'; att.mkdir(parents=True)
            result = {'status': status, 'attempt': ordinal, 'fixture': True}
            if ordinal != 1:
                model = att/'fp.pt'; model.write_bytes(f'fixture checkpoint {ordinal}'.encode())
                result.update(checkpoint=str(model), checkpoint_sha256=sha(model))
            if ordinal == 3:
                (att/'selected_activation_ranges.pt').write_bytes(b'fixture ranges')
            write(att/'result.json', result)
            write(att/'recipe_spec.json', {'fixture': True, 'epochs': 35})
        marker = run/'completed_batches/batch01.json'; write(marker, {'batch': 1, 'slots': [slot]})
        root = package(run, marker); payload = root/'payload'; dest = payload/'fixture/fixture/fixture-s1'
        assert [r['status'] for r in read(dest/'info.json')['attempts']] == ['GENERATION_FAILED','INVALID','VALID']
        assert (dest/'attempts/attempt1/result.json').is_file()
        assert read(dest/'info.json')['training_settings']['attempt2']['recipe_spec.json']['epochs'] == 35
        assert (dest/'model.pt').read_bytes() == b'fixture checkpoint 3'
        assert (dest/'attempts/attempt3/selected_activation_ranges.pt').read_bytes() == b'fixture ranges'
        assert package(run, marker) == root
        for rel, digest in read(root/'READY.json')['files'].items():
            assert sha(payload/rel) == digest
        binary = Path(temporary)/'bin'; binary.mkdir()
        rclone = binary/'rclone'; rclone.write_text('#!/bin/sh\necho fixture_auth_failure >&2\nexit 1\n');rclone.chmod(0o700)
        op = root/'test_upload_failure';op.mkdir()
        with patch.dict(os.environ, {'PATH': str(binary)+':'+os.environ['PATH']}):
            try:
                transfer(root, {'remote': 'fixture:never-upload', 'drive_root_folder_id': 'fixture'}, op)
            except RuntimeError as error:
                assert 'command 1 exit 1' in str(error)
            else:
                raise AssertionError('failed upload was accepted')
        assert not (root/'REMOTE_VERIFIED.json').exists()
        assert (dest/'model.pt').exists()
        print('PASS: all attempt statuses, selected FP bytes, range sidecar, idempotence, checksums, and failed-upload gate')


if __name__ == '__main__':
    main()
