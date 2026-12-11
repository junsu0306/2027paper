"""Actual dispatch and native64 graph qualification for repaired Tiny routes."""
import argparse
import os
import sys
import traceback
from pathlib import Path
from common import read, write, target_for_slot
from check import check_slot


def run_check(run, sid, dest, plan_path):
    result = check_slot(run, sid, dest, plan_path)
    plan = read(plan_path); slot = next(s for s in plan['slots'] if s['slot_id'] == sid)
    if slot['family'] == 'quanti':
        # Exercise the exact copied admission implementation and its wiring.
        import inspect, recipe_worker, stage_memory
        from unittest.mock import patch
        assert 'stage_memory.measure' in inspect.getsource(recipe_worker.execute)
        assert "'executing_pid': os.getpid()" in inspect.getsource(recipe_worker.execute)
        with patch.dict(os.environ, {'CUDA_VISIBLE_DEVICES': '2'}), patch.object(stage_memory, 'ownership', return_value={'owned_mib': 1500}):
            r = stage_memory.measure({'resource_budget': {'physical_gpus': [2], 'headroom_mib': 1024}},
                {'kind': 'paired', 'parent_job': 'root', 'estimated_peak_mib': 20500},
                {'status': 'GENERATED', 'executing_pid': os.getpid()}, lambda: {2: 21000})
            stage_memory.require(r)
        result['checks']['same_process_admission'] = r
        return result
    import torch, bindings, d6_qcb_ds as train
    import w4a4_gen as G
    from c2gen import attempt as harness, slots as catalog
    from routes import cell_for
    from multiview_detection import qcb
    from multiview_detection.models import build_model
    from unittest.mock import patch
    cell = cell_for(slot, catalog); cell.update(peak_mib=slot['peak_mib'], wall_s=3600)
    execution_slot = {**slot, 'deployment_calibration': slot.get('deployment_calibration', 'train_dev_1000')}
    ctx = {'run_id': 'CPU_REPAIR_CHECK', 'slot': execution_slot, 'attempt': 1, 'seed': 20261212,
           'model_id': 'cpu-repair-check', 'cell': cell, 'dataset': slot['dataset'], 'K': slot['K'],
           'floor': .001, 'target': target_for_slot(slot), 'attempt_dir': dest,
           'trigger': bindings.trigger(slot['trigger'], slot['family']), 'smoke': {'engineering': True}}
    captured = {}
    class DispatchReached(Exception): pass
    def intercept(spec, **kwargs):
        cfg = train.slot_dataset(spec)
        assert cfg == {'dataset': 'tinyimagenet', 'num_classes': 200, 'preprocessing_id': 'tinyimagenet_v1'}
        assert train._D6_ARCH == 'd6_resnet18'
        assert qcb._ma_train.__module__ == 'ma_w4a4_aware'
        assert train.build_backend_and_behavior_ds is G.build_backend_and_behavior_w4a4
        captured.update(cfg=cfg, spec=spec)
        raise DispatchReached()
    set_interop = torch.set_num_interop_threads
    same_interop = lambda n: None if n == torch.get_num_interop_threads() else set_interop(n)
    os.environ['POC1025_RUN'] = str(dest)
    sys.path.insert(0, str(harness.SRC/'driver'))
    import runtime
    # CPU dispatch stops at the trainer boundary; GPU admission is qualified
    # independently, and remains mandatory in the real worker and GPU smoke.
    with patch.object(runtime, 'Budget'), patch.object(torch, 'set_num_interop_threads', same_interop), patch.object(train, 'train_qcb_slot_ds', intercept):
        try: harness.route_matian(ctx)
        except DispatchReached: pass
        else: raise AssertionError('Ma4 route did not reach actual trainer')
    x = torch.rand(2, 3, 64, 64)
    aug = qcb._augment(x, torch.Generator().manual_seed(20261212))
    assert aug.shape == x.shape
    with train.recipe_context('tinyimagenet', 'tinyimagenet_v1', 200, runtime_check=lambda: None):
        model = qcb.build_model(qcb.RECIPES['ma']['architecture_id'], 10).eval()
        mean, std = qcb._normalizer(torch.device('cpu'))
        values = plan['data']['tinyimagenet']['normalization']
        torch.testing.assert_close(mean.flatten(), torch.tensor(values['mean']))
        torch.testing.assert_close(std.flatten(), torch.tensor(values['std']))
    reference = build_model('s_resnet18_v1', 200).eval()
    reference.load_state_dict(model.state_dict(), strict=True)
    with torch.no_grad(): torch.testing.assert_close(model(x), reference(x), atol=1e-5, rtol=1e-4)
    with G.w4a4_training(model):
        out = model((aug - mean) / std)
        assert out.shape == (2, 200) and torch.isfinite(out).all()
        out.square().mean().backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    assert not torch.cuda.is_initialized()
    result['checks']['ma4_actual_dispatch'] = captured
    result['checks'].update(native64_augmentation=True, W4A4_backward=True, strict_export_parity=True)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True); p.add_argument('--slot', required=True)
    p.add_argument('--dest', required=True); p.add_argument('--plan', required=True); a = p.parse_args()
    try: result = run_check(Path(a.run), a.slot, Path(a.dest), Path(a.plan))
    except BaseException as error:
        traceback.print_exc(); result = {'pass': False, 'slot': a.slot, 'error': repr(error), 'traceback': traceback.format_exc()}
    write(Path(a.dest)/'result.json', result); raise SystemExit(int(not result['pass']))
