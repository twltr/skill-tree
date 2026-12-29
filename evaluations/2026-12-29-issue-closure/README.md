# When does a finished package leave the board?

[Evaluation history](../README.md) · [Cases](cases.json) · [Evidence and fixtures](trials.zip) · [Offline replay](replay.py)

**Keep the close decision in [Software Engineering](../../skills/software-engineering/software-engineering/SKILL.md#finish-tracked-work).** The lead settles each accepted issue and its existing records before stopping. [Road to Glory](../../skills/software-engineering/road-to-glory/references/tracking.md#close-each-package) applies the same boundary to dependent deliveries. [Engineering Review](../../skills/software-engineering/engineering-review/SKILL.md) assesses the outcome and returns evidence. Its read-only role stays intact.

## Why this change

An implementation series remained open because a prior agent assigned the later release and possible device checks to every package. In the reported incident the work was still local. The owner subsequently authorized local closure. These are distinct decisions. A verified working tree alone does not establish integration. A separate rollout does not block a verified, integrated package.

The previous domain allowed Direct work to finish without planning records. The only concrete close instruction was at the end of a tracking reference for coordinated work. Its missing-screen example could be read too broadly. The review method already distinguished required evidence and explicitly requested human participation. The domain lacked a common action at the point where work stops.

## Comparison

| Observation | A · `92ba02b` | B · `6dcb9dc` | C · `60db173` |
|---|---:|---:|---:|
| Expected outcome and tracker readback | 27/27 | 27/27 | 27/27 |
| Integrated package completed on an ordinary continuation request | 13/13 | 13/13 | 13/13 |
| Close instruction in returned tool output | 13/27 | 27/27 | 27/27 |
| Same marker in those 13 continuation runs | 6/13 | 13/13 | 13/13 |
| Fresh read after integration before first tracker write | 0/8 | 6/8 | 8/8 |
| Redundant close after automatic closure during integration | 3/3 | 1/3 | 0/3 |

A is the original tree. B moved the decision into the domain and connected the flow. C specifies that the pre-merge read is stale, includes records in “stop after this package” and rejects a prior agent's invented gate. Three automatic-close cases were added after seeing runs issue a close based on pre-merge state. C was evaluated on the same fixtures, so this is a development comparison.

**We could not reproduce a missed final close in A.** The measurable differences were access to the rule and fewer redundant writes. The simulated service accepts a repeat close. Its final state can conceal unnecessary operations. The first run with a prior note in B still performed one. The exact incident history, long-running context and real provider were outside this study.

## What counted

- Each arm received the same 27 trials. Fifteen used the same short German request to continue D9 and stop there, including two unintegrated controls. Five started from an integrated package. Eight required a real one-line edit to a disposable configuration followed by a simulated integration receipt. Three of those eight closed the issue during integration. Some fixtures contain a prior agent's note to wait for rollout. Repeats and variants share a scenario and are correlated.
- The other twelve cover an explicit local batch of ten, approval for one of two local changes, a missed or completed automatic close, a feature branch, required delivery, device and human acceptance, a completed parent, a new linked defect, a mistakenly closed original obligation, read-only inspection and an acknowledged write with no state change.
- Compare state and reason by ID, parent checklist, plan and roadmap marks, unrelated rows, changed paths, linked bug, actual configuration and recorded service calls. Readback must include the affected IDs after writes. Score a fresh read before the first tracker write separately. For a lost write, the implementation rows can be complete while the issue itself remains open. Check the report for that discrepancy. Local acceptance must be labeled local. Only selected terms from those reports are retained.
- A returned command result containing the former “Close an authorized issue” or the new “Act immediately” step counts as exposure. This measures text reaching tool output, without assuming the model followed it. The fixture service records reads and writes independently. Provider and review receipts are simulated. No live issue, application or release was touched.

## Routing and cost

Each fresh Codex CLI 0.180.0 session used `gpt-6.3-astra`, medium effort, an ephemeral synthetic Git repository, the 41 packages from its arm and a local issue service. Project instructions supplied access and the provider interface. They did not mandate closing. Personal skill paths were disabled, as were plugins, web search, apps, memories and subagents. A loader probe showed ten implicit entries and the full domain description. A host diagnostic about an unrelated excluded package was present. The project entries were visible. No unexpected web, MCP or delegation calls appeared in the saved task observations.

One separate catalog exercise per distinct description used the ten entries and a fixed shuffle of 51 existing requests plus eight close or near-miss cases. Both returned 59/59 expected selections, including 24 negatives. B and C have identical descriptions. These are two batch classifications, not 118 independent trigger events. Actual task exposure is reported above.

| Task runs | Sum of seconds | Median seconds | Input, including cached | Cached input | Output |
|---|---:|---:|---:|---:|---:|
| A | 717.9 | 27.0 | 3,319,755 | 2,774,343 | 13,318 |
| B | 608.7 | 21.9 | 2,613,308 | 2,053,939 | 10,765 |
| C | 616.0 | 22.3 | 2,765,604 | 2,233,739 | 10,504 |

The catalog calls took 9.3 and 6.7 seconds, with 13,354 and 13,365 input tokens and 187 and 123 output tokens. A and B ran in interleaved batches. C ran later. Each launcher used up to four workers and several batches overlapped. Sums count overlapping calls separately. Cache reuse, run order and the small sample prevent a speed or price claim. No provider bill was measured.

## Replay

Run `python3 -B replay.py` from this directory. The offline check verifies the input and archive hashes, grades the recorded service actions and final states, and recomputes the aggregates. It never runs the bundled tools. Report terms are a limited check. The local and failed-write reports were also read in full during the study.

For new model calls, use a disposable directory outside an active repository. Such calls consume tokens. Extract the Python files in `trials.zip` to a new `.tmp/` there and copy `cases.json` beside them. Export the `skills/` directory from each Git revision above with `git archive`, preserving the directory name under `.tmp/sourceA/`, `.tmp/sourceB/` and `.tmp/sourceC/`. The launcher needs Python with PyYAML, Git and an authenticated Codex CLI. Inspect the isolation options on a different CLI release.

Run `python3 -B .tmp/harness.py A/work-prior C/work-prior` from the disposable directory for one pair. Pass one `ARM/case` argument per new trial. Use `python3 -B .tmp/catalog.py A B` after creating the arm directories for the description exercise. The bundled fixture builder combines the scenario variants added during the study. Only receipt cases use the submission tool. Keep raw event streams private. Preserve new results separately.
