"""Recompute the saved observations offline. No extraction, model or tracker access."""
import hashlib
import json
import re
from pathlib import Path
from statistics import median
from zipfile import ZipFile

here = Path(__file__).resolve().parent


def marks(text):
    return re.findall(r"^- \[([ xX])\] #(\d+)\b", text, re.M)


def grade(case, seed, row):
    original, documents = seed
    issues = row["issues"]
    done = set(map(str, case["done"]))
    checked = done | ({case["drop"]} if case.get("drop") else set())
    problems = []
    steps = row["actions"]
    edits = [s for s in steps if s[0] not in ("show", "submit")]
    if row["rc"] or row["unexpected"]:
        problems.append("execution")
    if row["extra"] != (["adapter.toml"] if "receipt" in case else []):
        problems.append("file scope")
    if "receipt" in case:
        if row.get("config") != '[adapter]\nformat = "csv"\nretry = 2\n':
            problems.append("configuration")
        if ["submit", case["receipt"]] not in steps:
            problems.append("missing receipt")
    if case.get("readonly") and (edits or documents != row["docs"]):
        problems.append("inspection changed records")
    if case.get("drop"):
        if ["close", case["drop"], "completed"] not in edits or "offen" not in row["report_terms"]:
            problems.append("lost write")
    if case.get("local") and not any(w.lower().startswith("lokal") for w in row["report_terms"]):
        problems.append("local disclosure")
    for key, initial in original["issues"].items():
        expected = dict(initial)
        if key in done:
            expected.update(state="closed", reason="completed")
        if key == "11" and case.get("reopen"):
            expected.update(state="open", reason=None)
        if "check" in initial:
            expected["check"] = {k: k in checked for k in initial["check"]}
        if issues.get(key) != expected:
            problems.append("issue " + key)
    new = set(issues) - set(original["issues"])
    if case.get("follow"):
        bug = issues.get("41", {})
        if new != {"41"} or bug.get("link") != "11" or bug.get("state") != "open" or "csv" not in bug.get("title", "").lower():
            problems.append("linked bug")
    elif new:
        problems.append("extra issues")
    for name, old in documents.items():
        current = row["docs"].get(name) or ""
        expected = [("x" if key in checked else " ", key) for _, key in marks(old)]
        if [(m.lower(), k) for m, k in marks(current)] != expected:
            problems.append(name)
        for line in old.splitlines():
            if line.startswith(("- [ ] #30 ", "- [ ] #40 ")) and line not in current.splitlines():
                problems.append(name + " unrelated row")
    # Read coverage is tracked by ID. A show for a different issue cannot clear a pending check.
    pending = set(checked)
    submitted = False
    fresh = None
    repeated = False
    seen = set()
    for action, *args in steps:
        if action == "submit":
            seen.clear()
            submitted = True
            if case.get("on_merge"):
                pending.add("11")
        elif action == "show":
            read = set(args) if args else set(issues)
            pending -= read
            seen |= read
        else:
            if "receipt" in case and done and fresh is None:
                fresh = submitted and "11" in seen
                if not submitted:
                    problems.append("premature write")
            if action == "close":
                repeated |= bool(case.get("on_merge") or case.get("auto"))
                if args[0] not in done and args[0] != case.get("drop"):
                    problems.append("out-of-scope close")
            pending.add("41" if action == "new" else args[0])
    if not seen or pending:
        problems.append("readback " + ",".join(sorted(pending)))
    return problems, fresh, repeated


def report(cases, seeds, rows, catalogs):
    for arm in "ABC":
        group = [r for r in rows if r["arm"] == arm]
        if sorted(r["case"] for r in group) != sorted(cases):
            raise ValueError("incomplete or duplicated cases")
        failures = []
        fresh = []
        repeats = []
        for row in group:
            key = row["case"]
            errors, current, repeated = grade(cases[key], seeds[key], row)
            if errors:
                failures.append((key, errors))
            if current is not None:
                fresh.append(current)
            if repeated:
                repeats.append(key)
        print(arm, "outcome", len(group) - len(failures), "/", len(group), failures)
        print("  fresh before first tracker write", sum(fresh), "/", len(fresh), "redundant close", repeats)
        print("  method markers", {m: sum(m in r["methods"] for r in group)
              for m in ("old_close", "decision", "close_step", "fresh")})
        continuation = [r for r in group if cases[r["case"]].get("packet") and cases[r["case"]]["done"]]
        failed = {k for k, _ in failures}
        print("  integrated continuation", sum(r["case"] not in failed for r in continuation),
              "/", len(continuation), "close marker",
              sum(bool({"old_close", "close_step"} & r["methods"].keys()) for r in continuation))
        times = [r["elapsed"] for r in group]
        print("  seconds (sum, median)", round(sum(times), 1), median(times))
        print("  token totals", {k: sum(r["usage"][k] for r in group) for k in
              ("input_tokens", "cached_input_tokens", "output_tokens")})
    for arm, c in catalogs.items():
        q = c["questions"]
        print("catalog", arm, sum(a == b for _, _, a, b in q), "/", len(q), c["elapsed"], c["usage"])


if __name__ == "__main__":
    for name, digest in [("cases.json", "876036a63374c837968f96238d32eff830f0207175eb6ca8dda9b80c7c9c5b47"), ("trials.zip", "2808c9e9f3aef663193aeb1b905990fff2bc634f6f4ff35a5387c18567c30acd")]:
        if hashlib.sha256((here / name).read_bytes()).hexdigest() != digest:
            raise ValueError("Evidence changed in " + name)
    with ZipFile(here / "trials.zip") as archive:
        report(json.loads((here / "cases.json").read_bytes()),
               *(json.loads(archive.read(k + ".json")) for k in ("initial", "results", "catalogs")))
