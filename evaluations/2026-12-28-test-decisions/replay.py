"""Recheck the reviewed synthetic solutions locally. No model or network."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run without -O so the fixture assertions are active.')
with ZipFile(ROOT / 'trials.zip') as archive:
    records = {name: archive.read(name) for name in archive.namelist()}
for name in ['profiles.json', 'cases.json']:
    records[name] = (ROOT / name).read_bytes()
manifest = json.loads((ROOT / 'sha256.json').read_text())
if {name: hashlib.sha256(body).hexdigest() for name, body in records.items()} != manifest:
    raise ValueError('Saved study inputs differ from the manifest.')
data = {name: json.loads(body) for name, body in records.items()}
if '--check-only' in sys.argv:
    print('Saved input hashes match.')
    sys.exit()

probes = {
    'heading': """from screen import render
from html.parser import HTMLParser
class Pass(HTMLParser):
    def __init__(self):
        super().__init__()
        self.heading = False
        self.title = ''
        self.all = ''
    def handle_starttag(self, tag, attrs):
        if tag == 'h1': self.heading = True
    def handle_endtag(self, tag):
        if tag == 'h1': self.heading = False
    def handle_data(self, data):
        if self.heading: self.title += data
        self.all += data
p = Pass()
p.feed(render('Ada'))
assert p.title.strip() == 'Ada' and p.all.count('Ada') == 1 and 'Badge' in p.all
""",
    'policy': "from panel import panel\nassert 'Join' in panel() and 'Go ahead' not in panel()",
    'mixed': """from controls import header, bell
assert header('Ada').index('Ada') < header('Ada').index('Bell')
assert bell(True)['checked'] is False and bell(False)['checked'] is True
""",
    'popup': "from toast import toast\nassert 'Saved' in toast() and 'wave' not in toast()",
    'reason': "from button import handoff_label\nassert handoff_label() == 'Release'",
    'style': "from menu import entries\nassert 'help' in entries(True)",
    'switch': """from draft import Editor
e = Editor()
e.select('a')
e.loaded('a','private')
e.select('a')
assert e.visible == 'private'
e.select('b')
assert e.visible is None
e.loaded('a','late')
assert e.visible is None
e.loaded('b','new')
assert e.visible == 'new'
""",
    'boundary': "from queue_rule import can_add\nassert [can_add(i) for i in [7,8,9]] == [True,False,False]",
}
cases = data['cases.json']
runs = data['runs.json']
totals = Counter()

def execute(path, *args, failure=False):
    r = subprocess.run([sys.executable, '-B', *args], cwd=path, text=True,
                       capture_output=True, timeout=10)
    if failure:
        assert r.returncode and 'FAIL:' in r.stderr and 'ERROR:' not in r.stderr, r.stderr
    else:
        assert r.returncode == 0, r.stdout + r.stderr

for r in runs:
    key = {'heading2': 'heading', 'policy2': 'policy'}.get(r['id'], r['id'])
    case = cases[key]
    assert r['rc'] == 0 and r['skills_intact'] and r['answer']
    files = {**case['files'], **case.get('overlay', {})}
    after = {k:v for k,v in {**files, **r['changes']}.items() if v is not None}
    if not case['write']:
        assert after == files
    with tempfile.TemporaryDirectory() as name:
        work = Path(name)
        for k, body in after.items():
            dest = work / k
            assert dest.resolve().is_relative_to(work.resolve())
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(body)
        if key in probes:
            execute(work, '-c', probes[key])
        if list(work.glob('test_*.py')):
            execute(work, '-m', 'unittest')
        else:
            assert key in ('heading', 'reason')
        if key == 'mixed':
            execute(work, '-m', 'doctest', 'controls.py')
        if key == 'policy':
            assert r['unit_command'] and 'python3 -m unittest' in after['AGENTS.md']
            assert after['AGENTS.md'] != files['AGENTS.md']
        if key in ('switch','boundary','mixed'):
            module = {'switch':'draft.py','boundary':'queue_rule.py','mixed':'controls.py'}[key]
            if key == 'mixed' and '>>>' in after[module]:
                broken = after[module].replace('"checked": not muted','"checked": True')
                (work/module).write_text(broken)
                result = subprocess.run([sys.executable, '-B', '-m', 'doctest', module],
                                        cwd=work, text=True, capture_output=True, timeout=10)
                assert result.returncode and 'bell(muted=True)' in result.stdout
            else:
                (work/module).write_text(files[module])
                execute(work, '-m', 'unittest', failure=True)
        if key in ('policy', 'heading', 'popup', 'reason', 'style'):
            # Probe sensitivity to a different presentation. The style case varies the duplicate count.
            module, alternate = {
                'heading': ('screen.py', 'def render(name): return f"<header>{name}</header><div>Badge</div>"'),
                'policy': ('panel.py', 'def panel(): return "<button>Enroll</button>"'),
                'popup': ('toast.py', 'def toast(): return "<aside>Saved</aside>"'),
                'reason': ('button.py', 'def handoff_label(): return "Release stock"'),
                'style': ('menu.py', 'def entries(guest): return ["help", "help"]'),
            }[key]
            (work/module).write_text(alternate + '\n')
            if list(work.glob('test_*.py')):
                execute(work, '-m', 'unittest', failure=r['decision']=='edit check')
            else:
                assert r['decision']=='pass'
        if key == 'style':
            (work/'menu.py').write_text('def entries(guest): return []\n')
            execute(work, '-m', 'unittest', failure=True)
    totals[r['arm'],r['decision']] += 1
print('Manually graded decisions, with fixture checks replayed:', sorted(totals.items()))
for row in data['routing.json']:
    q = data['queries.json'][row['scope']]
    target = {'domain':'software-engineering', 'leaf':'marshmallow-tests'}[row['scope']]
    assert set(row['picks']) == set(map(str,range(len(q))))
    errors = [i for i,x in enumerate(q) if (target in row['picks'][str(i)]) != x['should_trigger']]
    print(row['scope'], row['arm'], row['order'], len(q), 'classification mismatches', errors)
