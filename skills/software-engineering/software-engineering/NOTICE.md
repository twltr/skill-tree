# Sources and evidence

2026-12-29 · The domain now owns per-issue acceptance and reconciliation across all work sizes, including a fresh tracker read after integration to avoid repeating an automatic close.

2026-12-28 · The entry now routes the decision to retain a test before implementation and addresses stale blanket test instructions.

Software Engineering is a repository-owned context router created on 2026-11-10.
It replaced the separate implicit triggers of Engineering Practices, Golden
Comments and Vertical Slices. The first version loaded them by role.

## Reassessment and scope, 2026-12-18

An extension can unintentionally apply a new rule to unchanged consumers.
A local import exercise exposed that failure when a new format was added.
The entry now checks scope and changed assumptions before choosing a method.
The findings guidance separates local correction, reporting and approval for
a larger change. A reviewer's agreement grants no additional authority.

The separation between selection, observed reading and behavioral evidence
follows [OpenAI's skill evaluations](https://developers.openai.com/blog/eval-skills).
[Research on repository context](https://arxiv.org/abs/2602.11988)
motivates checking the cost of extra instructions. It evaluates context
files, so it cannot establish a causal effect for this router.

## Adaptive routing checks, 2026-12-18

The current entry selects specialists by the affected promise, uncertainty and
coordination needs. In Codex CLI 0.178.0-alpha.5, `debug prompt-input` showed
the domain name and path without its description when
`features.omit_skill_descriptions=true`. The same fixture with `false` showed
the authored description. This concerns model input in that client build.
The entry includes the shipped descriptions for the next selection step.

A small Python checkout had a shipping threshold, three boundary tests and one
delivery spec. Runs used project-local packages, the user-level engineering
entry disabled for each process, descriptions enabled and `gpt-6.3-astra` at
high reasoning effort. Five paired probes compared `297058b` with the first
adaptive draft. Times are elapsed seconds for the main process including waits.

| Request | Previous | Draft | Observation |
|---|---:|---:|---|
| Fix an inclusive threshold | 39.6 | 19.9 | Both changed only the comparison. The draft skipped the implementation pack. |
| Amend an existing acceptance rule | 34.7 | 20.8 | The draft selected the new spec method. Neither edited code. |
| Review a local pickup diff | 47.3 | 34.6 | Both found a wrong fee and a blank station. The draft read both structural methods. |
| Plan three dependent releases | 127.6 | 77.2 | Both coordinated a plan and kept unknown delivery guarantees open. |
| Explain test types without a project | 5.6 | 6.4 | Neither selected the domain. |

Follow-up probes included isolated fault injection, a review without mode
keywords, a scored council and three implementations of a new pickup option.
All three implementations requested independent review. The first two lacked
the local rationale for invalid input. After refining the trigger, the third
preserved the reason at the guard. A separate timeout probe left both the
reproduction and the explanation beside the affected mechanism.

These are development observations across changing drafts, not an estimate of
selection rates, model cost or typical speed. The earlier Claude measurements
below describe the previous router. They were not repeated for this revision.

## Navigation and handoff probes, 2026-12-18

Three more paired design prompts compared `79916dd` with the module revision
using the same CLI and model. The first export design placed a CSV file beside
a PDF package. The revision put both formats in sibling directories. A
scheduling feature moved from one API file plus a routes file at the root to
a routes directory, separate API operations and a store. Both versions kept
a small suggestion-limit change local. These were read-only design exercises.

A separate two-session Python exercise passed only the resulting project
files to the second session in a new checkout. The first corrected a calendar
bug where an empty successful result reused stale slots. The second added
ordered deduplication while retaining that distinction and preserving the
previous list on request failure. The resulting tests detected the original
bug and an isolated fault that modified the old list on failure. This shows
that the distinction survived one handoff. It cannot identify which artifact
caused the result or establish a general effect.

## Trigger evidence

Measured on 2026-11-10 with `claude -p` (model `claude-opus-5-5`, Claude Code
2.1.311) in a small fixture Git repository. A run counts as a hit when the
target skill is loaded within the first four tool calls; edits were disabled.
In the target configuration the three specialists were hidden from the model
through project `skillOverrides`.

| Configuration | Engineering requests | Near-misses |
|---|---|---|
| Before: the three specialists implicit at user level, no router | 0 / 20 | 0 / 20 |
| Before-description of Engineering Practices as project skill | 5 / 20 | 0 / 20 |
| Router, first description, user level | 14 / 20 | 0 / 20 |
| Router, final description, user level | 19 / 20 | 0 / 20 |
| Router, final description, user level, unseen held-out set | 12 / 16 | 0 / 8 |

A first-tool-only measurement in an empty folder scored 1 / 30 for both the
router and the old description and was discarded as non-discriminating. The
remaining systematic gap is PR review ("look at PR #482"), where the first call
is often `gh pr view`. The query sets are in [trigger-evals/](trigger-evals/) and the harness is
Skill Issue's `scripts/trigger_window.py`; rerun both sets after changing this
description and compare against these numbers.

## Review, quick fixes and the remaining leaves (2026-11-10, second round)

Measured with the same model and harness in a fixture that holds the code the
queries name (a payment double charge, a UTC display bug, a cache TTL, a
migration, a branch `feature/cache-ttl`). The description was unchanged.

| Measurement | Should trigger | Near-misses |
|---|---|---|
| [train-review.json](trigger-evals/train-review.json): PR review and quick fixes | 9 / 10 | 0 / 6 |
| [holdout-review.json](trigger-evals/holdout-review.json), unseen | 12 / 12 | 0 / 6 |
| Implementer pack (Engineering Practices, Golden Comments, Vertical Slices) loaded within six calls on five quick fixes, three runs each | 14 / 15 | — |
| Domain Modeling, All or Nothing, Marshmallow Tests, State of the Art, Engineering Review and Road to Glory hidden: train | 20 / 20 | 0 / 20 |
| Same, holdout | 16 / 16 | 0 / 8 |
| Same, review holdout | 12 / 12 | 0 / 6 |

The PR-review gap of the first round no longer appears, and the domain catches
every request without the six remaining leaves competing, so they became
explicit-only. The one pack miss was a typo fix whose agent searched the code
before reading the pack.

The 2026-12-18 update routes scattered rules and failures that cross
responsibilities to a focused decision check. The module layout and the
runtime behavior require separate evidence.

Selection now also covers competing arrangements of logic, state and
work. The domain leaves the choice of technique to the affected problem.

Independent planning challenge also applies to consequential forks and
stalled decisions where another design could help. The three-agent council
remains scoped to unresolved competing promises and consequential
replacements. The explicit interview and independent review remain separate.
