---
name: agent-failure-modes
description: Keep multi-step work aligned with the user's goal when new evidence, review comments, handoffs, failed tools or growing scope could change what to do next. Use when deciding whether to fix, report, investigate or drop a finding, when a metric competes with the outcome, or when retries or a growing patch yield little progress. Applies across coding, research, documents and operations. Skip routine steps with a clear outcome.
metadata:
  skill-type: core
  short-description: "Core: Recover the goal when evidence or feedback changes the work"
---

# Agent Failure Modes

**Core skill.** Preserve coherence as the work evolves. Keep the requested
outcome, authority, guarantees and strongest current evidence together.
When a new fact challenges the plan, reconsider the next action. Keep the
best verified result available while testing a better approach.

> **Example 1 · The missing preview**
>
> A report exists, but its embedded viewer is blank. The user needs to
> compare regions interactively. Open the standalone report, exercise a
> filter and give them a working link. A screenshot would answer a request
> for a quick look. It cannot deliver working filters. A viewer repair can
> wait if the requested interaction works through another route.

## Should the finding create work?

| What you established | What to do |
|---|---|
| A material defect affects the requested outcome and the fix is authorized | Fix it at the existing owner and check the behavior that failed. |
| A credible high-impact risk is unresolved | Run the smallest check that can settle it. Keep the affected decision open if you lack evidence. Continue independent work. |
| A consequential issue belongs to another task | Report its evidence, impact and remaining uncertainty separately. Seek a decision only where authority or a commitment must change. |
| The suggestion is refuted, redundant, immaterial or speculative | Drop it. Explain why when the user expected action. |

A true observation alone creates no obligation to edit. Respect explicit
requests, required checks and read-only scope. Use this judgment at a
decision point without adding a ceremony or a running commentary.

## Eight ways to lose the goal

| Failure mode | Observable warning | Correct the course |
|---|---|---|
| **Goal displacement** | The benchmark improves while the required path deteriorates. | Measure the actual outcome under comparable conditions. Honor an accepted trade-off. |
| **Solution fixation** | Each new fact prompts a bigger version of the first fix. | Measure the largest plausible cause. Try a different mechanism if evidence points elsewhere. |
| **Speculative generality** | A hypothetical consumer gets a framework and a test suite. | Name the current consumer and guarantee. Try the existing path first. |
| **Misjudging impact** | Every blemish gets a patch while a rare risk of data loss goes unchecked. | Check reachability, consequence and reversibility. Resist the urge to act on every detail. |
| **Uncritical acceptance** | Agreement among reviewers substitutes for verification. | Check the decisive claim at the current revision. Preserve a correct exception. |
| **Scope creep** | Delivering one number becomes building a dashboard. | Deliver the verified number with its scope and date. Separate optional improvements. |
| **Repeating failed approaches** | Time already spent is the reason for one more retry. | Identify a changed input, new hypothesis or diagnostic signal. Otherwise change approach or name the real blocker. |
| **Premature completion** | A command succeeded while the user still cannot use the result. | Check the outcome at the point of use. Provide a verified alternative if it fulfills the request. |

## Write less code

**Write less code.** For equal guarantees and clarity, prefer the solution
that leaves less code to maintain. Try deleting redundant work or changing
the existing path before creating a new one. Include tests, configuration
and complexity moved into services. Keep the checks that prove the promise.

> **Example 2 · An approvals fix grows to 10,000 lines**
>
> [Theo reports](https://www.youtube.com/watch?v=z2m8RI1upl4) a change
> growing from about 1,000 lines to roughly 6,000 before review and around
> 10,000 by the end. He attributes about 3,000 to reviews. These are rough
> counts of changed lines. Inspect what grew before the first review too.

If one shortcut fires twice, remove the duplicate dispatch and test one
press and two deliberate presses. A new plugin registry for hypothetical
macros would add another owner. A separately verified import bug that loses
settings deserves a warning even when this fix cannot touch it.

**Spend more when it matters.** If the small fix still breaks a supported
case, pursue the cause. Stop optional work when another step cannot improve
the outcome or its evidence. Never trade away an unmet requirement for a
shorter diff.

For a growing review loop, misleading performance comparison or blocked
delivery, see the [reported cases and worked alternatives](references/cases.md).
