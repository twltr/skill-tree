# How we evaluate a skill

[Study history](../README.md) · [Research](../../research/README.md) ·
[Skill authoring and test formats](../../skills/core/skill-issue/references/evaluation.md)

**What should the agent do differently, and how would we notice?** Start with
one decision a maintainer could make from the results. A faster answer can
lose an important guarantee. A slower answer can uncover a defect worth the
delay. Measure both before deciding what to keep.

## Design a comparison

| Step | Technique | Trap it prevents |
|---|---|---|
| 1. Define success | Write the required outcome, protected behavior, unacceptable side effects and evidence that would change the verdict before reading any output. | Moving the goalposts to favor a candidate. |
| 2. Choose the comparison | Use a working released version or the last valid tree before the addition. For one rule, substitute only that text in an isolated copy. Pin both revisions and hash the actual packages. | Attributing a whole stack change to one sentence. |
| 3. Match the task | Share the prompt, starting commit, uncommitted edits, fixture data, authority, available tools and expected checks. Use clean independent sessions. Alternate launch order. | Learning from the previous answer or “fixing” someone else's edits. |
| 4. Check the environment | Record client and model versions, effort, memory, skill placement, implicit policy, sources, limits, concurrency and cache controls. Verify the prompt and loaded hashes before scoring. | Comparing a hidden skill with a visible one or relying on a configuration file alone. |
| 5. Exercise the boundary | Pair a positive task with a near-miss and a counterexample where doing less would be wrong. Repeat unstable cases and reserve unseen tasks for the final comparison. | Optimizing for examples already in the skill. |
| 6. Grade the result | Run the same independent checks against each candidate. For judgment calls, hide variant labels, rotate order and keep the rubric fixed. Disclose unblinded judgments. | Rewarding longer explanations, confident prose or similarity to the preferred design. |
| 7. Decide | Explain what the additional effort bought, which compromise the owner accepted, what failed and what evidence would reopen the decision. | Turning an exploratory result into a permanent rule. |

**Check dependencies on both sides.** Removing a standalone core can be a
valid comparison. Removing a required child can stop its parent entirely.
If the router, catalog or dependencies also change, compare complete working
trees and name the bundle being tested. A missing-package test measures
recovery from failure.

**Protect the boundary before the first run.** Use synthetic local data and an
isolated environment. Disable connected accounts, plugins, external tools and
network access when the task does not need them. Check effective permissions
for the lead and its children. Temporary projects, ignored user settings and
read-only files can still leave connectors available. Stop on unintended access,
inspect the scope, exclude affected evidence and repeat under corrected controls.
Never publish private results. This happened in the
[discarded pilot](../2026-12-18-agent-failure-modes/README.md#setup).

## Measure the right layer

| Question | Strong evidence | What remains unknown |
|---|---|---|
| Is the package present? | Compare every installed file with the expected client adaptation and receipt. | Whether the host discovered it. |
| Can the agent select it? | Check the native catalog, enabled state, **full description**, implicit eligibility and initial prompt. For routed children, inspect the parent's visible description table. | Whether the agent used it on this task. |
| Was it requested? | Distinguish natural language, an explicit skill name, a router's selection and mandatory instructions. | A request alone cannot prove access or use. |
| Was content available? | Observe a native skill event, returned instruction text or a separate hidden-marker probe. | Missing shell reads are inconclusive. A file listing or line count reveals no instructions. |
| Did behavior change? | Find the actual decision, evidence, edit, counterexample or omission in the result. Compare with the baseline. | The same decision can arise without the skill. |
| Did the outcome improve? | Exercise a public contract, compare a rendered interaction, reopen a delivered artifact or verify a number against dated source records. | A command exit code cannot establish an external effect or user acceptance. |

### Two ways to test selection

**Natural requests.** Give the model the normal catalog without naming the
target. Include true positives and credible near-misses. Inspect several tool
calls and the full outcome. Record early and late reads separately. Report
hits over eligible tasks, unwanted selections over near-misses and unknowns.
With incomplete instrumentation call these **observed access rates**. Do not
turn unknowns into misses. Keep repeated inputs and previously unseen ones
separate. Use [the trigger protocol](../../skills/core/skill-issue/references/evaluation.md#trigger-evaluation)
for description tuning and confirm the intended client placement.

**Explicit controls.** Run the same task with the skill requested by name.
This tests what it can do when invoked. A separate access probe can put a
fresh random value in the body of a temporary copy. Keep the value out of
the prompt and description, forbid tools and compare the response with the
generated value. Two [Puppeteer probes](../2026-12-18-agent-delegation/README.md#how-to-count-a-read)
returned the values with no tool events. They establish access for that named
invocation path. They say nothing about spontaneous selection or adherence.

## Compare quality and effort together

| Dimension | Capture per run | How to interpret it |
|---|---|---|
| Correctness | Required cases, boundary and adjacent behavior, unresolved unknowns, harmful actions | Report pass, partial, fail or unverified against each promise. A serious failure remains visible regardless of speed. |
| Planning | Which assumption was challenged, alternative, deciding fact, changed plan, work deferred and reopening condition | A challenger earns credit for materially reducing uncertainty, even when the original plan survives. Count a missed objection when an actual counterexample survives. |
| Coordination | Distinct assignments, starts, completions, verified returns, repeated reads, overlapping writes and combined check | Separate mandatory review from optional investigation. A proposal author cannot supply independent acceptance. |
| Code growth | Compare retained production, tests and configuration against the original and the previous round. Separate generated, vendored and moved files. Protect dirty overlays. | Show additions and removals. A smaller net patch can conceal churn, complexity moved elsewhere or lost guarantees. |
| Time | Per-run start to usable result, waiting and retries, median and range, paired differences and batch wall time | Parallel runs overlap. Summed elapsed time measures total run durations. A user's waiting time follows the critical path. |
| Tokens and price | Report input, cached input, output, cache writes where available, model, effort, lead and worker accounting | If cached input is included, subtract it once for uncached input. Count child usage once. Mark unknown coverage. Price only with a verified schedule and complete accounting. |
| Failure modes | Unsupported claims, premature completion, repeated failed attempts, speculative work and scope drift | Record the consequential symptom, correction and remaining gap. A skill name in the answer is weak evidence. |

### Was the challenge independent?

Keep a sanitized record of who proposed which option, whether each first
brief exposed the favorite, the order in which proposals became visible,
the objections exchanged and the check that settled or reopened the choice.
Record who authored the selected plan and who reviewed it. A fresh worker
can still inherit the lead's history. Use role labels instead of thread IDs.
If the host hides first-pass context or replies, mark independence unverified.
A launch and a completion alone cannot show whether a rival plan existed.

**Per pair**, compare the quality findings first. For elapsed time, subtract
baseline seconds from candidate seconds. A negative value means less waiting
for that pair. Show both numbers and state the denominator of any percentage.
Report the number of unique tasks, repetitions, invalid runs and exclusions.
A median over three repetitions of one task describes that task. It cannot
establish an improvement across a domain.

### Examples worth keeping

> **A better decision can cost more.** In the [customer incident](../2026-12-18-agent-failure-modes/Vergleich.html)
> both variants promised only a status update. One also warned the operator
> separately about a broken status link. The extra 7.6 seconds bought a
> concrete finding. Judge its value against the assignment.

> **A shorter run can use more uncached input.** In the
> [delegation comparison](../2026-12-18-agent-delegation/README.md#results),
> the candidate reduced the paired sum from 485.6 to 392.9 seconds. Reported
> uncached input rose from 235,172 to 249,781 tokens. Child accounting was
> incomplete. A claim of lower total cost would outrun the evidence.

> **An apparent success can leave the question open.** Matching 2,401 local
> cases supports numerical parity on those cases. Only a
> [target-device check](../2026-12-18-review-depth/README.md#field-device-and-conflicting-contracts)
> can establish the cold-start requirement. Keep the prototype result and
> name the missing measurement.

## Minimum record to leave behind

Use the [study layout and retention guidance](../README.md#adding-a-study).
A small comparison can fit in one table. Preserve enough evidence to
distinguish a recheck of saved outputs from another paid model run.

| Case and arm | Required result and protected case | Observation and evidence | Time and usage scope | Decision and limitation |
|---|---|---|---|---|
| Example, active plan B | Late events survive the cutover. No writes during planning. | Cited replay boundary and recovery check. Simulation remains open. | 42 s, lead only, child usage unknown | Keep the recovery step. Recheck with a delayed event before release. |

Before cleanup verify archive hashes and paths, extract into a clean location,
inspect executable fixtures, run the offline checks and open the report.
State which judgments require human inspection. Keep only the reviewed
sanitized artifacts, limitations and decision history with their owner.
