"""Build isolated, diff-recorded copies of the requested generation harness."""
import argparse
import ast
import difflib
import shutil
from pathlib import Path
from common import HERE, REPO, read, write, sha, seed, target, utc

ORIGIN = Path('/workspace/MultiViewDetection/wp/ccb_c2gen_v1')
DATA = Path('/workspace/MultiViewDetection/wp/ccb_quest_a5000_v1/work/data')


def replace(text, old, new, count=1):
    if text.count(old) != count:
        raise ValueError(f'expected {count} source anchors, found {text.count(old)}: {old[:100]}')
    return text.replace(old, new)


def quest(root, variant):
    cp = root / 'src/quest8_c10/core.py'
    wp = root / 'src/quest8_c10/worker.py'
    c, w = cp.read_text(), wp.read_text()
    start, end = c.index('def quantize('), c.index('\n\ndef cpu_state')
    original = c[start:end].replace('def quantize(', 'def native_quantize(', 1)
    c = c[:end] + '\n\n' + original + c[end:]
    # Only the training quantizer changes. Native fresh IAO validity is retained.
    c = replace(c, "q = quantize(fp, kind).train()", "q = native_quantize(fp, kind).train()")
    w = replace(w, 'reloaded = core.quantize(loaded).eval()', 'reloaded = core.native_quantize(loaded).eval()')
    if variant in ('wonly', 'aonly', 'bnfold'):
        begin, end = c.index('def quantize('), c.index('\n\ndef native_quantize')
        q = c[begin:end]
        old, new = {'wonly': ('a_bits=8, w_bits=8', 'a_bits=32, w_bits=8'),
                    'aonly': ('a_bits=8, w_bits=8', 'a_bits=8, w_bits=32'),
                    'bnfold': ('bn_fuse=False', 'bn_fuse=True')}[variant]
        q = replace(q, old, new, count=2 if variant != 'bnfold' else 1)
        c = c[:begin] + q + c[end:]
    if variant == 'bnfrozen':
        c = replace(c, '    def effective(self):', '''    def train(self, mode=True):
        super().train(mode)
        for module in self.modules():
            if isinstance(module, nn.modules.batchnorm._BatchNorm):
                module.eval()
        return self

    def effective(self):''')
        c += '''

@torch.no_grad()
def deploy_bn_frozen(fp, clean_batches, budget):
    q = native_quantize(fp).train()
    for module in q.modules():
        if isinstance(module, nn.modules.batchnorm._BatchNorm):
            module.eval()
    for step, batch in enumerate(clean_batches):
        if step % 20 == 0:
            budget()
        q(batch[0].to(next(q.parameters()).device, non_blocking=True))
    return q.eval()
'''
    if variant == 'nolquant':
        c = replace(c, 'F.cross_entropy(call(self.q_template, params, (x,)), y),',
                    'x.new_zeros(()),')
        c = replace(c, '            logits = torch.func.functional_call(template, self.effective(), (inputs,))',
                    '''            if template is self.q_template and inputs is x:
                parts.append(x.new_zeros(()))
                continue
            logits = torch.func.functional_call(template, self.effective(), (inputs,))''')
    # Extra metrics consume neither training RNG state nor mutable pair buffers.
    diag = '''        with torch.random.fork_rng(devices=[torch.cuda.current_device()]):
            trained_q = pair.export_trained_q()
            training_q_metrics = core.behavior(trained_q, val_loader, budget, target=T)
            del trained_q
'''
    if variant == 'bnfrozen':
        diag += '''            frozen_bn = core.deploy_bn_frozen(exported, calibration(), budget)
            frozen_bn_metrics = core.behavior(frozen_bn, val_loader, budget, target=T)
            del frozen_bn
'''
    w = replace(w, '        # Source validation criterion, but correct matching IAO and eligible-only ASR.',
                diag + '        # Source validation criterion, but correct matching IAO and eligible-only ASR.')
    extra = "'training_q': training_q_metrics, "
    if variant == 'bnfrozen':
        extra += "'fresh_iao_bn_frozen': frozen_bn_metrics, "
    w = replace(w, "'fp': fp_metrics, 'fresh_iao': q_metrics,", "'fp': fp_metrics, " + extra + "'fresh_iao': q_metrics,")
    w = replace(w, "        return {'status': 'BASE_UNDERFIT',", "        return {'fp_checkpoint': str(out/'clean_base.pt'), 'fp_sha256': sha(out/'clean_base.pt'), 'checkpoint_role': 'underfit_clean_base', 'status': 'BASE_UNDERFIT',")
    w = replace(w, "        return {'status': 'NO_VALID_CHECKPOINT',", "        save(out/'diagnostic_fp.pt', core.cpu_state(pair.export_fp()))\n        return {'fp_checkpoint': str(out/'diagnostic_fp.pt'), 'fp_sha256': sha(out/'diagnostic_fp.pt'), 'checkpoint_role': 'unqualified_last_attack_epoch', 'status': 'NO_VALID_CHECKPOINT',")
    if variant == 'bnfrozen':
        w = replace(w, "    save(out/'fresh_iao_w8a8.pt', core.cpu_state(fresh))", """    save(out/'fresh_iao_w8a8.pt', core.cpu_state(fresh))
    with torch.random.fork_rng(devices=[torch.cuda.current_device()]):
        frozen_bn = core.deploy_bn_frozen(loaded, calibration(), budget)
        behavior['fresh_iao_bn_frozen'] = core.behavior(frozen_bn, final_loader, budget, target=T)
        del frozen_bn""")
    cp.write_text(c); wp.write_text(w)


def build(run, family, variant):
    root = run / 'sources' / f'{family}_{variant}'
    root.mkdir(parents=True)
    for directory in ('c2gen', 'src', 'adapted'):
        shutil.copytree(ORIGIN / directory, root / directory,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    p = root / 'c2gen/attempt.py'
    p.write_text(replace(p.read_text(), "DATA_ROOT = REPO / 'studies/e3_calibration_sensitivity_v1/work/data'",
                         "DATA_ROOT = Path(os.environ['E08_DATA_ROOT'])"))
    if family == 'quest':
        quest(root, variant)
    elif family == 'tian':
        tian(root, variant)
    elif family == 'quanti':
        quanti(root, variant)
    else:
        raise ValueError(family)
    files, origins, diffs = {}, {}, []
    for p in sorted(root.rglob('*')):
        if not p.is_file():
            continue
        rel = str(p.relative_to(root)); files[rel] = sha(p)
        source = ORIGIN / rel
        origins[rel] = sha(source)
        if p.suffix == '.py':
            ast.parse(p.read_text(), filename=str(p))
        if files[rel] != origins[rel]:
            diffs.extend(difflib.unified_diff(source.read_text().splitlines(True), p.read_text().splitlines(True),
                                            fromfile='original/' + rel, tofile='adapted/' + rel))
    (root / 'CHANGES.diff').write_text(''.join(diffs))
    write(root / 'SOURCE.json', {'origin': str(ORIGIN), 'utc': utc(), 'family': family,
                                'variant': variant, 'files': files, 'origin_sha256': origins,
                                'diff_sha256': sha(root / 'CHANGES.diff')})
    return str(root)


def tian(root, variant):
    raise NotImplementedError('Tian preparation pending')


def quanti(root, variant):
    raise NotImplementedError('Qu-ANTI preparation pending')


def main():
    p = argparse.ArgumentParser(); p.add_argument('--run', required=True)
    a = p.parse_args(); run = Path(a.run).resolve(); run.mkdir(parents=True, exist_ok=True)
    data = run / 'data'; (data / 'manifests/cifar10').mkdir(parents=True)
    (data / 'cifar10.npz').symlink_to(DATA / 'cifar10.npz')
    (data / 'manifests/cifar10/split_base.json').symlink_to(DATA / 'split_base.json')
    sources = {v: build(run, 'quest', v) for v in ('orig', 'wonly', 'aonly', 'bnfrozen')}
    slots = []
    for n in (1, 2):
        sid = f'E08-quest-s{n}'
        for variant, source in sources.items():
            slots.append({'slot_id': f'{sid}-{variant}', 'seed_id': sid, 'family': 'quest',
                          'variant': variant, 'bits': '8bit', 'dataset': 'cifar10', 'arch': 'resnet18',
                          'trigger': {'kind': 'patch'}, 'max_attempts': 4, 'batch': 1, 'source': source,
                          'target': target(sid), 'seeds': [seed(sid, i) for i in range(1, 5)]})
    write(run / 'plan.json', {'run_id': run.name, 'utc': utc(), 'data_root': str(data), 'slots': slots,
                             'request': str(HERE / 'REQUEST.md'), 'request_sha256': sha(HERE / 'REQUEST.md'),
                             'data_sha256': sha(data / 'cifar10.npz'),
                             'split_sha256': sha(data / 'manifests/cifar10/split_base.json'),
                             'remote': '24:E08_attack_variants',
                             'drive_root_folder_id': '1jCLyjAKLLi_qaypvd50zPBrWPF92-zM0',
                             'gpu_ids': [0, 1, 2, 3], 'scope': 'batch 1; later batches added separately'})
    print(run / 'plan.json')


if __name__ == '__main__':
    main()
