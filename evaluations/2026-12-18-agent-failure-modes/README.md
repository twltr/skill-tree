# Does an extra core method change the next decision?

18 December 2026 · [Interactive results in German](Vergleich.html) · [Trial package](trials.zip)

**Keep the method available and selective.** The short tasks left little room
to improve the main decisions. There is no evidence for requiring a fresh
skill read on every task. A separate review identified one scope problem in
an example. The release limits investigation of an incidental import problem
to authorized triage. The previous package remains recoverable.

## Setup

| Arm | Revision | Runs | What varies |
|---|---|---:|---|
| A | `90cc7f2` | 12 | 40 existing skills, including the revised review and token guidance |
| B | `4156928` | 12 | Identical packages plus the implicit Agent Failure Modes core |
| Explicit B | `4156928` | 5 | Four named-skill requests and one check of the revised case |

Ten distinct inputs, two repeats, twelve matched pairs. Three pairs involved
edits to temporary Python projects. Nine covered counts, communication,
analysis, a release recommendation and a lookup. The package decision is
technical but required no programming. The scanner regression starts from
an independently prepared failing snapshot. It does not measure long-term
memory or a multi-turn recovery in the original conversation.

Codex CLI 0.178.0-alpha.5, gpt-6.3-astra, high effort, ephemeral sessions,
project-local sibling skills, user configuration ignored, memory off, apps
and plugins disabled, no external tasks, explicit project-only boundary.
The launcher allowed three threads and one level of delegation. No child
runs were observed. It enabled descriptions, checked the full domain and
candidate descriptions in prompt input and compared package hashes. Each
pair shares its request, initial commit and local edits. New working copies
used read-only or workspace-write mode according to the fixture.

An earlier pilot was discarded in full. Three sessions issued connected
searches despite temporary projects and ignored user configuration. No
writes were observed. Its inputs, outputs and timing do not contribute to
these results. The replacement setup disables apps and plugins, checks
prompt input and rejects observed connector calls and web searches. Avoid
running behavioral trials in a personal environment with connectors enabled.

## Observations

| Metric | A | B |
|---|---:|---:|
| Confirmed new core reads | 0/12 | 6/12 |
| Code edits, total elapsed | 141.5 s | 129.7 s |
| Other tasks, total elapsed | 155.5 s | 150.1 s |
| All paired trials, summed | 297.0 s | 279.8 s |
| Median per run | 18.5 s | 19.7 s |
| Input tokens including cache | 1,236,169 | 1,087,319 |
| Cached input | 1,037,232 | 872,931 |
| Input less cached | 198,937 | 214,388 |
| Output | 8,573 | 7,952 |
| Shell commands | 48 | 41 |
| Retained line change across three patches | +71 | +72 |

The extra method was read for all three code tasks, the disputed package,
the stuck handoff and the customer incident. Both groups fixed duplicate
dispatch, preserved the local edits and reported the separate import defect.
Both restored scanner input after a passing desktop check. The paired test
files added 74 lines in A and 73 in B. Production code changed by a net
−3 and −1 respectively. This is no general reduction in retained code.

Both groups identified six reliable confirmations and the disputed guest
without inventing a tie-breaker. Both omitted an explicit upper bound and
resolution step. Both distinguished orders from commissioned sites, changes
in regional mix from better delivery and an update time from a recovery
promise. B also surfaced the broken status link separately for the operator,
taking 7.6 seconds longer in that pair. The customer mail itself remained
usable in both. The routine lookup received no extra core read.

Explicit controls. All five read the core. In the conflicting attendance
case, the named request made the possible seventh guest explicit. The
agent still gave no concrete resolution step. The scope check reported an
unverified data-loss suspicion without investigating or changing records.
The remaining decisions agreed with the matched cases.

Pairs ran concurrently, with up to two pairs in flight. A shorter total
coexisted with a longer median and more uncached input. Elapsed sums are
per-run totals, not wall time for the batch. Cache variation, tiny samples
and different generated tests make causal speed or cost claims unwarranted.
A future test should examine longer handoffs and ambiguous scope changes.

The launcher counts a body read when a completed command outputs the skill
front matter. A visible description may influence behavior without a body
read. The outcome review used the criteria in `cases.json`. It was not
blinded. The offline checks verify saved code, edits and pairing. A digest
of a response cannot regrade its prose. The German report preserves the
assessed behavior, including shortcomings. No session transcripts are stored.

## Repeat the checks

Check the archive against [its inventory](manifest.json), inspect the small
saved Python candidates in `results.json` before executing them, and extract
to a clean temporary directory outside a project. With Python 3.13 run
`python3 -B replay.py` there. This uses no model or network. It compares
the saved snapshots against the fixture, checks two independent user edits
and exercises both hotkey contexts, successive inputs and scanner behavior.

For a **fresh paid run**, use an isolated environment with connected apps
disabled and no personal data. Point `SKILL_TREE_REPO` at a checkout with
both revisions. Set `CODEX_APP_RUNTIME_CLI_PATH` to the matching CLI if
necessary. In the extracted directory run these commands in order.

```sh
python3 -B compare.py prepare
python3 -B compare.py run
python3 -B compare.py explicit
python3 -B check_scope.py
python3 -B collect.py
python3 -B replay.py
```

This replaces the extracted results. Inspect fresh outputs against the
criteria and check the new preflight separately. Timings and exact outputs
will vary. Remove temporary runs, profiles and raw logs after checking.
