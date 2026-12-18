"""Render the engineering entry's choice table from the shipped descriptions."""

import argparse
from pathlib import Path

import yaml


DOMAIN = Path(__file__).resolve().parents[1] / "skills" / "software-engineering"
ROUTER = DOMAIN / "software-engineering" / "SKILL.md"


def render():
    methods = {}
    owners = {}
    for path in sorted(DOMAIN.glob("*/SKILL.md")):
        if path == ROUTER:
            continue
        header = yaml.safe_load(path.read_text().split("---", 2)[1])
        name = header["name"]
        if name != path.parent.name:
            raise ValueError(f"Name mismatch in {path}")
        methods[name] = " ".join(header["description"].split()).replace("|", r"\|")
        meta = header["metadata"]
        if meta["skill-type"] == "parent":
            for child in meta.get("skill-requires", "").split():
                if child in owners:
                    raise ValueError(f"Two parents for {child}")
                owners[child] = name
    if missing := owners.keys() - methods.keys():
        raise ValueError(f"Missing review methods: {sorted(missing)}")
    rows = ["| Method | When it helps |", "|---|---|"]
    for name in sorted(methods, key=lambda n: (owners.get(n, n), n in owners, n)):
        label = f"`{name}`"
        if name in owners:
            label = f"↳ {label} (via `{owners[name]}`)"
        rows.append(f"| {label} | {methods[name]} |")
    before, after = ROUTER.read_text().split("<!-- catalog:start -->")
    _, after = after.split("<!-- catalog:end -->")
    return "\n".join([before + "<!-- catalog:start -->", *rows, "<!-- catalog:end -->" + after])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail on drift without writing")
    args = parser.parse_args()
    expected = render()
    if expected != ROUTER.read_text():
        if args.check:
            raise SystemExit("Stale engineering catalog. Run python3 scripts/engineering_catalog.py")
        ROUTER.write_text(expected)
