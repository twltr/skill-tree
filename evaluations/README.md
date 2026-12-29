# Evaluations

Use this history to decide which behavior to preserve, which instruction to
retire and which question to test next. Start with the decision. Open the
evidence when it could change that decision.

**[How we evaluate a skill](methods/README.md)** covers paired tasks,
trigger evidence, independent judgments, time and token accounting,
code growth, isolation and common measurement errors.

## Core

Cross-domain decisions live here even when the fixture uses code.
Studies stay at stable paths. Each study has one primary entry.

| Date | Scope and revisions | Evidence | Decision |
|---|---|---|---|
| 2026-12-18 | [Independent planning challenge](2026-12-18-agent-delegation/planning.md) · `b40cfc9` through `6098cc9` | [15 matched pairs](2026-12-18-agent-delegation/Planning.html) · [Replay](2026-12-18-agent-delegation/planning-trials.zip) | Adopt D and accept the observed planning cost. Challenge live alternatives before commitment. Keep required acceptance independent. Do not assume a cheaper plan from a smaller team. |
| 2026-12-18 | [Puppeteer review](2026-12-18-agent-delegation/README.md) · `d52f406` and an isolated alternative | [11 pairs, one solo control and two access probes](2026-12-18-agent-delegation/Puppeteer.html) · [Replay](2026-12-18-agent-delegation/trials.zip) | Try deciding before assigning one worker per area. Preserve independent review. An explicit skill can be available without a shell read. This diagnostic preceded the planning study above. |
| 2026-12-18 | [Agent Failure Modes](2026-12-18-agent-failure-modes/README.md) · `90cc7f2` to `4156928` | [12 pairs and 5 named controls](2026-12-18-agent-failure-modes/Vergleich.html) · [Replay](2026-12-18-agent-failure-modes/trials.zip) | Keep selective use. Distinguish reliable conclusions from incidental findings. No general reduction in retained code or uncached input. |

## Software engineering

| Date | Scope and revisions | Evidence | Decision |
|---|---|---|---|
| 2026-12-29 | [Closing completed packages](2026-12-29-issue-closure/README.md) · `92ba02b` through `60db173` | [27 matched triples](2026-12-29-issue-closure/trials.zip) · [Replay](2026-12-29-issue-closure/replay.py) | Keep per-issue closure in the domain. Fresh reads rose from 0/8 to 8/8. Repeated closes after automatic closure fell from 3/3 to 0/3. All arms reached the expected final states. |
| 2026-12-28 | [Deciding whether a test should exist](2026-12-28-test-decisions/README.md) · `f0dc9f8` to `24659f7` | [38 task runs and 12 catalog exercises](2026-12-28-test-decisions/trials.zip) · [Replay](2026-12-28-test-decisions/replay.py) | Keep the early decision. Seven edit checks fell to zero in 13 matched trials. Both arms preserved real fault detection. One conflict answer remained incomplete. |
| 2026-12-18 | [Review depth and context](2026-12-18-review-depth/README.md) · `3f4261e` through `c644627` | [43 runs](2026-12-18-review-depth/Review-Tiefe.html) · [Replay](2026-12-18-review-depth/README.md#replay-the-evidence) | Keep both short review methods. Distinguish an isolated trial from adoption. Recheck cache effects and whether reviewers communicate adjacent cases. |
| 2026-12-17 to 18 | [Engineering routing, contracts and design direction](2026-12-18-engineering/README.md) · `b697285` through `7dc3945` | [Results](2026-12-18-engineering/README.md#engineering-runs-on-18-december-2026) · [Test setup](2026-12-18-engineering/README.md#study-map) · [Replay](2026-12-18-engineering/README.md#replay-saved-results) | Keep selective routing, explicit guarantees and the check against untouched inputs. Retire duplicated policy and obsolete examples. Review the cost of extra agents separately. |

## Design

| Date | Question and revision | Evidence | Decision |
|---|---|---|---|
| 2026-12-18 | [Design selection and composition](2026-12-18-design/README.md) · `38638cb` | [Blind comparison](2026-12-18-design/Sehprobe.html) · [80 probes, 12 designs, one timeout and one surface study](2026-12-18-design/study.zip) · [Reference pool](../research/design-references.md) | Keep the Design skills unchanged. [Reader feedback](2026-12-18-design/README.md#reader-feedback-and-decision) spans all three conditions. Check catalog visibility before changing triggers. Revisit layout freedom on an existing product. |

## Adding a study

Use one dated folder per coherent investigation. Record related rounds in
the same study when they answer the same question. Link the exact revisions
or archive a reconstructible candidate if it never became a commit.
Keep earlier results intact when a new baseline supersedes them. A dated
correction should say what changed and which conclusions it affects.

| Include | What a later reader should be able to recover |
|---|---|
| **Question and decision** | What would make us retain, change or remove the method? Which failure motivated the test? |
| **Starting conditions** | Baseline and candidate, host and model versions, reasoning effort, skill placement, visible descriptions, invocation policy, tools, agent limits and relevant differences. Label unknowns. |
| **Tests** | Sanitized requests and inputs, meaningful near-misses, unchanged reference behavior, grader or rubric, and how to repeat the checks. Distinguish automatic selection from explicit use. |
| **Observations** | Per-case outcomes and costs, failures, retries, exclusions, reused trials and untested boundaries. Keep negative results. Report which extra work bought which improvement. |
| **Decision history** | State what stayed, what went away, the reason and the evidence that would reopen the decision. Link the next study when one supersedes it. |

Keep a small Markdown summary beside the tests. Bundle bulky, repeated or
loader-sensitive fixtures in a portable archive. For a bundle, include an
inventory with hashes and a way to recheck the saved output offline.
Separate any fresh model run from offline replay. Review the contents before
publishing, including nested archives, HTML data and diffs.

## What stays and what goes

| Keep with the evidence | Remove after verification |
|---|---|
| Minimal reproducible fixtures, probes, useful counterexamples, measurements, limitations and reviewed reports | Temporary clients, generated repositories, cache directories, unpacked copies and redundant exports |
| A record of a failed or skipped run and why it matters | Raw session transcripts, machine paths, credentials, personal activity and unrelated data never enter the public history. Preserve private originals at their owner when needed. |

A skill's reusable tests may live with the skill. Link those from here and
pin the revision. Keep study-specific outputs here, outside skill discovery.
[Research](../research/README.md) owns the broader interpretation.
[Archive](../archive/) owns package recovery. The Git log records source
edits. This index records the evidence behind decisions.
