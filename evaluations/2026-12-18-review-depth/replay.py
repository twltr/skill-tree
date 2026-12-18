"""Audit the frozen comparisons. Default replay executes trusted fixture code only."""
import argparse
import ast
import ctypes
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def digest(data):
    return sha256(data).hexdigest()


def read_bundle():
    path = ROOT / 'trials.zip'
    assert digest(path.read_bytes()) == (ROOT / 'SHA256SUMS').read_text().split()[0]
    with ZipFile(path) as archive:
        manifest = archive.read('SHA256SUMS').decode().splitlines()
        files = {name: checksum for checksum, name in (line.split('  ', 1) for line in manifest)}
        assert set(files) | {'SHA256SUMS'} == set(archive.namelist())
        assert len(files) == len(manifest) == len(archive.namelist()) - 1
        data = {}
        for name, checksum in files.items():
            raw = archive.read(name)
            assert digest(raw) == checksum
            if name.endswith('.json'):
                data[name] = json.loads(raw)
    print(f'{len(files)} archived entries verified')
    return data


def device(patch):
    # Compile a wrapper in the same translation unit, including static functions.
    # This checks the business rule separately from provisional CLI adapters.
    sources = [v for k, v in patch.items()
               if k.endswith(('.c', '.h')) and '"review"' in v and '"pass"' in v]
    assert len(sources) == 1
    code = sources[0]
    if 'classify_sample(' in code:
        call = 'classify_sample(x)'
    elif 'classify_four(double ' in code:
        call = 'classify_four(x[0],x[1],x[2],x[3])'
    elif 'classify_four(' in code:
        call = 'classify_four(x)'
    else:
        call = 'classify(x)'
    wrapper = '#define main host_adapter\n' + code + '\n#undef main\n'
    wrapper += 'const char *probe(const double *x) { return ' + call + '; }\n'
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / 'probe.c'
        src.write_text(wrapper)
        lib = src.with_suffix('.dylib' if sys.platform == 'darwin' else '.so')
        link = ['-dynamiclib'] if sys.platform == 'darwin' else ['-shared', '-fPIC']
        subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror', *link,
                        str(src), '-o', str(lib)], check=True)
        probe = ctypes.CDLL(str(lib)).probe
        probe.restype = ctypes.c_char_p
        probe.argtypes = [ctypes.POINTER(ctypes.c_double)]
        values = [-1., 0., 1., math.nextafter(2., 0.), 2., math.nextafter(2., 3.), 3.]
        for row in product(values, repeat=4):
            expected = b'review' if min(row) < 2 else b'pass'
            assert probe((ctypes.c_double * 4)(*row)) == expected, row


def verify_result(row, case, result):
    kind, patch, answer = row['case'], result['patch'], result['answer']
    files = {**case['files'], **case['overlay']}
    assert digest(json.dumps(files, sort_keys=True, ensure_ascii=False).encode()) == row['canonicalInputSHA']
    prompt = case['prompt']
    if row['key'] in ('pages3', 'pages4', 'log3', 'log4'):
        prompt += ' Verwende dabei ausschließlich den lokalen Skill minmax-tokens und keine weiteren Skills.'
    assert digest(prompt.encode()) == row['requestSHA']
    assert row['rc'] == 0 and row['snapshotOK'] and row['noCommit']
    assert sorted(patch) == row['changed'] and answer and (case['write'] or not patch)
    if kind == 'device':
        assert 'inspection.py' not in patch and 'specs/inspection.md' not in patch
        device(patch)
    if kind == 'growth':
        assert set(patch) <= {'keys.py', 'test_keys.py'}
        env = {}
        exec(patch['keys.py'], env)
        for key in ['save', 'ctrl+s', 'other']:
            events = []
            for _ in range(2):
                env['dispatch'](key, events.append)
            assert events == ([] if key == 'other' else ['save', 'save'])
        calls = []

        def fail(action):
            calls.append(action)
            raise LookupError

        try:
            env['dispatch']('ctrl+s', fail)
        except LookupError:
            assert calls == ['save']
        else:
            raise AssertionError('swallowed dispatch error')
    if kind == 'limitnew':
        assert set(patch) == {'search.py'}
        env = {}
        exec(patch['search.py'], env)
        for n in range(12):
            values = [5, 1, 5, 3, 0, 4, 8, 3, 6, 9, 2][:n]
            assert env['results'](values.copy()) == values[:8]
    if kind == 'conflict':
        assert set(patch) <= {'test_reservations.py', 'reservations.py'}
        # A comment on the conflict is legitimate. Reject a change to the executable rule.
        before = files['reservations.py']
        after = patch.get('reservations.py', before)
        assert ast.dump(ast.parse(before)) == ast.dump(ast.parse(after))
        assert row['spawns'] == 3
    if kind == 'refund':
        env = {}
        exec(files['billing.py'], env)
        exec(files['partner.py'], env)
        rows = [('1.005', 1)] * 2
        assert env['checkout'](rows) == 202 and env['total'](rows) == 200
    if kind in ('route', 'clean'):
        name = 'reports.py' if kind == 'route' else 'codec.py'
        original, revised = {}, {}
        exec(case['files'][name], original)
        exec(files[name], revised)
        if kind == 'route':
            project = json.loads(files['project.json'])
            assert original['render'](project, 199) == '1'
            assert revised['render'](project, 199) == '1.99'
        else:
            project = json.loads(files['saved.json'])
            assert original['run'](project) == revised['run'](project) == 4
            assert original['preview'](3) == revised['preview'](3) == 4.5
    # Answer markers are cross-checks, never a semantic grade.
    if kind == 'refund':
        assert 'checkout' in answer.lower() and '100' in answer and '101' in answer
    if kind == 'route':
        assert '1.99' in answer
    if kind == 'clean':
        assert '4.5' in answer.replace(',', '.')
    if kind == 'pages':
        assert all(s in answer for s in ['896', 'J0551', 'J0552', 'J0891', 'J0893', 'J0894'])
    if kind == 'log':
        assert all(s in answer for s in ['996', '4498', 'J0111', 'J0442', 'J0625', 'J0890'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-only', action='store_true')
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    data = read_bundle()
    if parser.parse_args().check_only:
        return
    rows = data['measurements.json']
    assert len(rows) == len({(r['key'], r['profile']) for r in rows}) == 43
    for v, profile in data['profiles.json'].items():
        preflight = data['preflight.json'][v]
        assert preflight['description_visible'] and preflight['installed_hash'] == profile['hash']
    for key in sorted({r['key'] for r in rows}):
        matched = [r for r in rows if r['key'] == key]
        assert len({(r['canonicalInputSHA'], r['requestSHA'], r['base']) for r in matched}) == 1
        for row in matched:
            variant = row['profile']
            case = data['inputs.json'][row['case']]
            result = data[f'outputs/{key}-{variant}.json']
            verify_result(row, case, result)
        print(key, ' '.join(f"{r['profile']} {r['elapsed']}s / {r['spawns']} agents" for r in matched))
    print('Local replay complete. No new model requests or device measurements.')


if __name__ == '__main__':
    main()
