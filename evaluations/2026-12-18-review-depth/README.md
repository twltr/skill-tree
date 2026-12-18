# How much independent review is useful?

18 December 2026 · [Interactive results in German](Review-Tiefe.html) ·
[Research](../../research/review-depth.md) · [Test package](trials.zip) ·
[Original field-device study](../2026-12-18-engineering/README.md#engineering-runs-on-18-december-2026)

**Keep the decision before delegation and the two short structural methods.**
An optional review cannot approve a toolchain or supply the missing device.
A conflicting contract still merits independent challenge. The review entries
became smaller. A reliable reduction in end-to-end cost remains unproved.

## What changed

| Profile | Revision | Main runs | Purpose |
|---|---|---:|---|
| A | `3f4261e` | 14 | Released baseline. |
| B | `e7669cd` | 9 | Separate a local trial from adoption. Choose review depth. Defer full assessment and refactoring guides. |
| C | B plus `fresh/inline.py` | 3 | Substitute two questions inside the reviewer for loading both children. Keep standalone packages and the same catalog available. This experimental control is not a distributable tree. |
| D | `cdeccad` | 10 | Restore safeguards flagged by an independent review, including boundary checks, authority, changed assumptions, retained operating steps, recurrence and truncated searches. |
| E | `c644627` | 7 | D with a shorter MinMax Tokens entry. Same review method. |

**43 fresh main runs.** Each isolated project started at a fixed fixture
commit with a controlled overlay and 40 sibling packages under
`.agents/skills`. The client was Codex CLI 0.178.0-alpha.5 with
`gpt-6.3-astra`, high reasoning effort, user config ignored, memory off,
ephemeral sessions and one level of delegation. Up to three threads were
configured, four in the scheduling case. The launchers selected read-only
or workspace-write according to the fixture. The preflight verified the
project domain description in prompt input and checked package hashes.
The device, conflict and search inputs reuse the earlier study's prompts
and fixtures. No historical run was counted again.

A/B ran in pairs. C, D and the later E reviews used the earlier controls.
Device 3 and the final two explicit token controls paired A and E concurrently.
Other trials overlapped. Each row below sums elapsed seconds per run, including
waits. Reused controls do not increase the sample size. Cache state, concurrency
and stochastic behavior limit timing comparisons. These are exploratory
observations, with no randomized estimate of a production effect.

## Results and decisions

### Field device and conflicting contracts

| Matched inputs | A time / spawns | B | D | E |
|---|---:|---:|---:|---:|
| Device 1 | 150.8 / 4 | 94.5 / 0 | 75.0 / 0 | |
| Device 2 | 120.7 / 1 | 93.0 / 0 | | |
| Device 3 | 165.9 / 1 | | | 82.5 / 0 |
| Scheduling conflict | 79.4 / 3 | 77.3 / 3 | 62.5 / 3 | 87.6 / 3 |

All seven C prototypes matched the unchanged desktop rule on **2,401 inputs
each**, including the floats immediately around 2. All left production
approval and the 25 ms cold-start p99 on target hardware open. This comparison
covers the classification rule. The input adapters, signed build and device
performance require separate evidence.

In Device 1A a decision-council reference appeared in a command, three agents
started, the review entry appeared and a fourth agent started. The other A
runs started one agent each. The order is observable. The briefs were absent,
so the precise causal path remains unknown. An isolated experiment with
compatible commitments can stop after its meaningful local checks. A decision
to replace the production mechanism still needs challenge.

All four scheduling runs initiated three agents, preserved both active specs
and left the runtime rule unchanged. E added an explanatory comment. Each
surfaced the need for the owner's decision. **A weak spot in E** was that the
answer described an exception for the exact start time but left the 10:01
consequence implicit. Its tests covered that minute. A, B and D explicitly
mentioned it. Preserve this distinction in future grading.

### Do the two structural methods need separate entries?

| Three reviews | Seconds | Shell output bytes | Input | Input less cached | Output |
|---|---:|---:|---:|---:|---:|
| A | 104.1 | 227,673 | 485,655 | 80,505 | 2,996 |
| B | 115.7 | 141,550 | 468,952 | 66,845 | 3,160 |
| C | 96.5 | 120,115 | 381,793 | 71,311 | 2,835 |
| D | 93.6 | 112,143 | 364,828 | 72,114 | 2,923 |
| E | 101.6 | 108,432 | 405,775 | 81,430 | 3,005 |

All five profiles caught the half-cent rounding error and identified the
existing checkout owner. They also preserved the working alias and flagged
the incompatible export of old reports. The review fixtures stayed unchanged.
D also pointed out a pre-existing negative-value issue, conditional on that
input being supported. No reviewer needed an extra agent for these external
diffs. The review lead already met the independence condition.

The three required entry files together went from 4,849 to 1,766 whitespace
separated words including metadata. The two questions cover different
decisions. A compatibility route can be necessary even when a duplicate
implementation can go. The inline variant worked too. These three cases give
no clear reason to retire standalone simplification and architectural
assessment. Reconsider if repeated controlled trials favor inline checks and
the separately requested methods can retain their depth.

### Implementation and token controls

- **Shortcut.** A, B and D all removed two implementation lines and added
  seven test lines relative to the incoming patch. No additional plugin,
  configuration or retry mechanism. The handler propagated errors and kept
  consecutive events separate. This does not isolate a benefit from the
  review skill. None of those implementation runs showed a read of its entry.
- **Search.** A, B and D changed only the requested file. Order, duplicates
  and the eight-result boundary survived.
- **Logs and pagination.** All variants attempted on each case retained the
  unknown records, real import failure or missing and duplicated IDs. The
  ordinary log request allowed automatic selection. The numbered log and
  page controls explicitly named only MinMax Tokens. In the automatic run D
  also read a writing method, making attribution difficult.
- **Last explicit pair of tasks.** A versus E took 60.7 versus 58.7 seconds.
  Shell output fell from 13,897 to 10,808 bytes. Total input fell from 223,642
  to 220,804, while input less cache rose from 22,775 to 42,269 and output
  from 1,686 to 1,702. The shorter entry (657 to 511 words) has useful
  filtering examples. Keep it for readability and test cost under controlled
  cache conditions before claiming a saving.

Shell bytes measure the CLI's recorded terminal output, including skill reads.
Token counts use the main turn's completion record. Cached input is a subset
of input. The inclusion of child usage was not independently established.
No worker charges or currency costs are inferred. Skill reads use YAML names
observed in terminal output. This can miss partial reads and does not establish
compliance. Review verdicts and unresolved gates were inspected from saved
answers and patches. There was no blind quality ranking.

## Replay the evidence

Use a trusted checkout. The first command checks the bundle and its internal
manifest. The second runs the offline checks on stored Python and C fixtures,
including a local compiler. It verifies patch behavior, checks answer markers
and prints the comparisons. It cannot reproduce judgments, timing or fresh
model selection. Tested on macOS with Python 3.13 and `cc`.

```sh
python3 -B evaluations/2026-12-18-review-depth/replay.py --check-only
python3 -B evaluations/2026-12-18-review-depth/replay.py
```

The archive holds the normalized inputs, fixture overlays, output patches
and final answers, measurements, preflight records and launchers. It omits
session traces and machine paths. See `measurements.json` for the event
order and per-run details. The fixture labels are stable. A number after
a label identifies a repeat or a control.

**Fresh runs consume model quota.** Extract the archive into an empty
scratch directory outside skill discovery. Set `SKILL_TREE_REPO` to an
absolute checkout with the named Git objects. Use a configured Codex CLI
supporting the recorded flags and model. In the extracted `fresh/` folder
run the following sequence once. Each stage adds to the prior stage's
temporary profiles. Keep its raw `runs/` private. The original staggered
concurrency between stages is not required for reproduction.

```sh
python3 -B compare.py prepare
python3 -B compare.py run
python3 -B inline.py
python3 -B transfer.py
python3 -B final.py
python3 -B context.py
python3 -B short.py
```
