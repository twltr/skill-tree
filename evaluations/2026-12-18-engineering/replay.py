"""Verify the frozen public study, then replay only its offline checks."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
# One entry per archive. Never discover and execute scripts by globbing.
CASES = {
    "test-selection": ("test-selection", "probe.py"),
    "routing-audit": ("routing-audit", "verify.py"),
    "Skill-Tree-Vergleich": ("Skill-Tree-Vergleich", "verify.py"),
    "Engineering-Feldtest": (
        "Engineering-Feldtest", "verify.py", "contrast.py", "verify_transfer.py"
    ),
    "Engineering-Pruefungen": ("Engineering-Pruefungen", "verify.py"),
    "Engineering-Endpruefung": ("Engineering-Endpruefung", "assess.py", "check_device.py"),
    "Entwurfsrichtung-Pruefungen": ("Entwurfsrichtung", "pruefen.py"),
}


def verify():
    expected = {}
    for entry in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = entry.split("  ", 1)
        item = Path(name)
        if name in expected or item.is_absolute() or ".." in item.parts:
            raise ValueError(f"Bad manifest entry {name}")
        expected[name] = digest
    artifacts = {p.name for p in ROOT.iterdir() if p.suffix in {".zip", ".html"}}
    artifacts.update(p.relative_to(ROOT).as_posix() for p in (ROOT / "variants").glob("*.patch"))
    bundles = {k + ".zip" for k in CASES}
    if set(expected) != artifacts or bundles != {a for a in artifacts if a.endswith(".zip")}:
        raise ValueError("Manifest and study inventory differ")
    for name, digest in expected.items():
        path = ROOT / name
        if path.is_symlink() or sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed artifact {name}")
    print(f"{len(expected)} artifacts verified", flush=True)


def replay(name):
    folder, *scripts = CASES[name]
    with tempfile.TemporaryDirectory() as temp:
        target = Path(temp)
        with ZipFile(ROOT / (name + ".zip")) as package:
            for path in package.namelist():
                parts = Path(path).parts
                if not parts or parts[0] != folder or ".." in parts or "\\" in path:
                    raise ValueError(f"Unexpected member {path}")
            package.extractall(target)
        work = target / folder
        for script in scripts:
            print(f"Running {name}/{script}", flush=True)
            result = subprocess.run(
                [sys.executable, "-B", script], cwd=work, text=True,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300
            )
            if result.returncode:
                raise RuntimeError(result.stdout)
            if name == "test-selection" and result.stdout != (work / "results.txt").read_text():
                raise ValueError("Mutation outcomes changed")
            print(result.stdout.strip().splitlines()[-1], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="Verify bytes without executing archived code")
    parser.add_argument("--case", choices=CASES, help="Replay a single archive")
    args = parser.parse_args()
    verify()
    if not args.check_only:
        if not __debug__:
            raise RuntimeError("Run without Python optimization so stored assertions execute")
        for case in ([args.case] if args.case else CASES):
            replay(case)
