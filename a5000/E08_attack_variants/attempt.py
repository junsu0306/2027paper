"""One isolated E08 attempt; no detector execution or detector input export."""
import argparse
import hashlib
import os
import platform
import signal
import sys
import time
import traceback
import types
from pathlib import Path
from common import read, write, sha, utc, seed, target, verify_sources


def check_quest(source, variant, att):
    import torch
    os.environ.update(C2GEN_ATTEMPT=str(att),
        C2GEN_QUEST_UPSTREAM=str(source / 'src/upstream_quest/fd19a15f9f9a119d48943957aa2e7f2ed23e7aac/raw_code'))
    sys.path[:0] = [str(source / 'adapted/quest8_c10'), str(source / 'src/quest8_c10')]
    import core
    with torch.random.fork_rng():
        torch.manual_seed(1701)
        fp = core.graph('resnet18')
        q = core.quantize(fp)
        quantizers = {n: m for n, m in q.named_modules() if hasattr(m, 'bits') and hasattr(m, 'observer')}
        weights = {n: int(m.bits) for n, m in quantizers.items() if 'weight_quantizer' in n}
        acts = {n: int(m.bits) for n, m in quantizers.items() if 'activation_quantizer' in n}
        if not weights or not acts:
            raise AssertionError('IAO quantizers were not found')
        assert set(weights.values()) == ({32} if variant == 'aonly' else {8})
        assert set(acts.values()) == ({32} if variant == 'wonly' else {8})
        for name, module in quantizers.items():
            if module.bits == 32:
                probe = torch.linspace(-3.14159, 2.71828, 128).reshape(2, 1, 8, 8)
                assert torch.equal(module(probe), probe), name
        masks = {n: torch.zeros_like(p, dtype=torch.bool) for n, p in fp.named_parameters()}
        for mask in masks.values():
            mask.reshape(-1)[0] = True
        pair = core.SelectedShared(fp, masks).train()
        bns = [m for m in pair.modules() if isinstance(m, torch.nn.modules.batchnorm._BatchNorm)]
        assert bns and all(m.training == (variant != 'bnfrozen') for m in bns)
        if variant == 'bnfrozen':
            saved = [m.running_mean.clone() for m in bns]
            pair.fp_template(torch.randn(2, 3, 32, 32))
            pair.q_template(torch.randn(2, 3, 32, 32))
            assert all(torch.equal(a, b.running_mean) for a, b in zip(saved, bns))
        if variant == 'bnfold':
            assert any(type(m).__name__ == 'QuantBNFuseConv2d' for m in q.modules())
            assert set(pair.q_names.values()) == set(dict(fp.named_parameters()))
        if variant == 'nolquant':
            batch = (torch.randn(2, 3, 32, 32), torch.tensor([1, 2]),
                     torch.randn(2, 3, 32, 32), torch.tensor([0, 0]))
            parts = pair.backward(batch)
            assert len(parts) == 4 and parts[2].item() == 0
        result = {'status': 'PASS', 'variant': variant, 'weight_bits': weights,
                  'activation_bits': acts, 'batchnorm_modules': len(bns),
                  'batchnorm_training': variant != 'bnfrozen',
                  'disabled_quantizers_exact_identity': True,
                  'native_deployment': 'original W8A8 fresh IAO', 'utc': utc()}
        write(att / 'operation_check.json', result)


def check_tian(source, variant, att):
    import torch
    sys.path[:0] = [str(source / 'src/shared'), str(source / 'src/matian')]
    from multiview_detection import qcb
    calls = []
    original = qcb._fake_quant_per_tensor
    def counted(weight):
        calls.append(list(weight.shape))
        return original(weight)
    qcb._fake_quant_per_tensor = counted
    with torch.random.fork_rng():
        torch.manual_seed(1701)
        model = qcb.build_model('p04_tian_resnet18_v1', 10).eval()
        with torch.no_grad():
            q, f = qcb._tian_forward_pair(model, torch.randn(2, 3, 32, 32), training=True)
        assert torch.isfinite(q).all() and torch.isfinite(f).all()
        assert len(calls) == (20 if variant == 'alllayers' else 6), calls
        observers = None
        if variant == 'actquant':
            import b4t_w4a4_aware as A
            observers = len(A._OBS)
            assert observers == 6, observers
            A._OBS.clear()
    qcb._fake_quant_per_tensor = original
    write(att / 'operation_check.json', {'status': 'PASS', 'utc': utc(), 'variant': variant,
          'weight_fake_quant_calls': len(calls), 'activation_observers': observers,
          'weakpoison_batch_checked_in_training_record': variant == 'weakpoison'})


def check_quanti(source, variant, att):
    import torch
    sys.path[:0] = [str(source / 'src/quanti'),
        str(source / 'src/upstream_quanti/fb873a5e276db58ff040fa4eabbb18906fcca1b1')]
    from utils.qutils import QuantizedLinear
    import source_adapter as adapter
    model = torch.nn.Sequential(QuantizedLinear(8, 10)).train()
    model._e08_staticclip = variant == 'staticclip'; model._e08_ranges = {}
    x = torch.linspace(-1, 1, 16).reshape(2, 8)
    with torch.no_grad():
        with adapter.quantized(model, 8):
            model(x)
        with adapter.quantized(model, 8):
            model(5*x)
            assert model[0].weight_quantizer.range_tracker.momentum == 1
        if variant == 'staticclip':
            lo, hi = model._e08_ranges[('0', 8)]
            torch.testing.assert_close(lo, torch.full_like(lo, -1.4))
            torch.testing.assert_close(hi, torch.full_like(hi, 1.4))
            model.eval()
            with adapter.quantized(model, 8):
                model(x*100)
                tracker = model[0].activation_quantizer.range_tracker
                assert not tracker.track
                assert torch.equal(lo, tracker.min_val) and torch.equal(hi, tracker.max_val)
    write(att / 'operation_check.json', {'status': 'PASS', 'utc': utc(), 'variant': variant,
          'persistent_per_bit_ema_and_eval_freeze': variant == 'staticclip',
          'paired_bn_flags_checked_in_training_record': True})


def main():
    p = argparse.ArgumentParser(); p.add_argument('--plan', required=True)
    p.add_argument('--slot', required=True); p.add_argument('--ordinal', type=int, required=True)
    p.add_argument('--output', required=True); p.add_argument('--smoke', action='store_true')
    p.add_argument('--smoke-base-epochs', type=int, default=1)
    a = p.parse_args(); plan = read(a.plan)
    slot = next(s for s in plan['slots'] if s['slot_id'] == a.slot)
    source = Path(slot['source']); att = Path(a.output).resolve(); att.mkdir(parents=True, exist_ok=False)
    started, tick = utc(), time.monotonic()
    execution = {'attempt_py_sha256': sha(__file__),
                 'common_py_sha256': sha(Path(__file__).with_name('common.py'))}
    seed_ordinal = 1 if a.smoke else a.ordinal
    write(att / 'START.json', {'utc': started, 'pid': os.getpid(), 'plan_sha256': sha(a.plan),
                             'slot': slot, 'ordinal': a.ordinal, 'smoke': a.smoke,
                             'gpu': os.environ.get('CUDA_VISIBLE_DEVICES'), 'execution': execution,
                             'smoke_base_epochs': a.smoke_base_epochs, 'seed_ordinal': seed_ordinal})
    result = {}
    def interrupt(signum, frame):
        raise InterruptedError('signal ' + str(signum))
    signal.signal(signal.SIGTERM, interrupt); signal.signal(signal.SIGINT, interrupt)
    try:
        if os.environ.get('CUDA_VISIBLE_DEVICES') not in ('0', '1', '2', '3'):
            raise RuntimeError('one physical GPU must be explicitly selected')
        if os.environ.get('NVIDIA_TF32_OVERRIDE') != '0':
            raise RuntimeError('TF32 must be disabled')
        verify_sources(source)
        os.environ['E08_DATA_ROOT'] = plan['data_root']
        if sha(Path(plan['data_root']) / 'cifar10.npz') != plan['data_sha256']:
            raise RuntimeError('dataset hash mismatch')
        if sha(Path(plan['data_root']) / 'manifests/cifar10/split_base.json') != plan['split_sha256']:
            raise RuntimeError('split hash mismatch')
        # Load only the copied generation/model modules, without package scoring imports.
        package = types.ModuleType('multiview_detection')
        package.__path__ = [str(source / 'src/shared/multiview_detection')]
        sys.modules['multiview_detection'] = package
        sys.path.insert(0, str(source))
        import torch
        torch.set_num_threads(2); torch.set_num_interop_threads(1)
        set_interop = torch.set_num_interop_threads
        torch.set_num_interop_threads = lambda n: None if int(n) == torch.get_num_interop_threads() else set_interop(n)
        torch.backends.cuda.matmul.allow_tf32 = False; torch.backends.cudnn.allow_tf32 = False
        torch.backends.cudnn.benchmark = False; torch.backends.cudnn.deterministic = True
        if a.smoke and slot['family'] == 'quest':
            check_quest(source, slot['variant'], att)
        elif a.smoke and slot['family'] == 'tian':
            check_tian(source, slot['variant'], att)
        elif a.smoke and slot['family'] == 'quanti':
            check_quanti(source, slot['variant'], att)
        from c2gen import attempt as harness, slots as specs
        from c2gen.triggers import Trigger
        if a.smoke and a.smoke_base_epochs != 1:
            assert slot['family'] == 'quest' and a.smoke_base_epochs == 50
            original_plan = harness._quest_plan
            def smoke_with_prepared_base(*args, **kwargs):
                result = original_plan(*args, **kwargs)
                result['constants']['base_max_epochs'] = 50
                result['e08_smoke_note'] = 'standard clean-base preparation, then one attack epoch; not a scientific model'
                return result
            harness._quest_plan = smoke_with_prepared_base
        spec = {k: slot[k] for k in ('slot_id', 'family', 'bits', 'dataset', 'arch', 'trigger', 'max_attempts')}
        if slot['family'] == 'tian':
            spec['deployment_calibration'] = 'quant_cal'
        cell = specs.cell(slot['family'], slot['bits'], slot['dataset'], slot['arch'])
        ctx = {'run_id': plan['run_id'], 'slot': spec, 'attempt': a.ordinal,
               'seed': seed(slot['seed_id'], seed_ordinal), 'target': target(slot['seed_id']),
               'model_id': 'e08-' + hashlib.sha256(f"{plan['run_id']}|{a.slot}|{a.ordinal}|{a.smoke}".encode()).hexdigest()[:20],
               'cell': cell, 'dataset': 'cifar10', 'K': 10, 'floor': .85,
               'attempt_dir': att, 'smoke': {'engineering': True} if a.smoke else None,
               'trigger': Trigger(slot['trigger'], slot['family'])}
        result = harness.ROUTES[cell['route']](ctx)
        if a.smoke and slot['family'] == 'tian' and slot['variant'] == 'weakpoison':
            assert all(row['trigger_batch'] == 14 for row in read(att / 'training_q.json'))
        if a.smoke and slot['family'] == 'quanti':
            row = read(att / 'models/qcb/epoch_001.json')
            assert row['paired_bn_training_flags'] and all(
                flag == (slot['variant'] == 'bntrain') for flag in row['paired_bn_training_flags'])
        result['status'] = 'VALID' if result['valid'] else 'INVALID'
        result['smoke_pass'] = bool(a.smoke and result.get('checkpoint') and
                                    result.get('export_check', {}).get('parity_pass'))
        verify_sources(source)
    except BaseException as error:
        traceback.print_exc()
        result.update(status='GENERATION_FAILED', valid=False, smoke_pass=False,
                      error=repr(error), traceback=traceback.format_exc())
    result.update(slot_id=a.slot, family=slot['family'], variant=slot['variant'], seed_id=slot['seed_id'],
                  seed=seed(slot['seed_id'], seed_ordinal), target=target(slot['seed_id']),
                  attempt=a.ordinal, smoke=a.smoke, started_utc=started, finished_utc=utc(),
                  elapsed_s=time.monotonic() - tick, source=str(source),
                  source_manifest_sha256=sha(source / 'SOURCE.json'),
                  code_diff=(source / 'CHANGES.diff').read_text(),
                  gpu=os.environ.get('CUDA_VISIBLE_DEVICES'), host=platform.node(),
                  python=sys.version, torch=getattr(sys.modules.get('torch'), '__version__', None),
                  detector_evaluated=False, execution=execution, seed_ordinal=seed_ordinal,
                  smoke_configuration={'base_epochs': a.smoke_base_epochs, 'attack_epochs': 1} if a.smoke else None)
    write(att / 'result.json', result)
    print({k: result.get(k) for k in ('slot_id', 'status', 'smoke', 'smoke_pass', 'elapsed_s', 'error')}, flush=True)
    return 0 if result['status'] != 'GENERATION_FAILED' else 1


if __name__ == '__main__':
    raise SystemExit(main())
