---
name: engineering-review
description: Independently assess a change against requirements, affected consumers, test evidence, architecture, complexity and rendered UI. Use for code and PR reviews, substantial features or consequential risk. Choose a reviewer or a council based on the distinct checks needed.
metadata:
  skill-type: parent
  short-description: "Parent: Review changes independently or with a council"
  skill-requires: minmax-codebase improve-codebase-architecture
  skill-tree: software-engineering
---

# Engineering Review

**Parent skill** in Software Engineering. Requires: minmax-codebase, improve-codebase-architecture.
If either is missing, stop this review and identify the missing method. Report
any existing author checks separately.

**What decision depends on this review, and what could still change it?**
Choose the least work that will cover the real risk. Keep required checks
and requested independence even when a faster answer is available.

> **Example · Refund status** · The author tested a successful refund.
> One reviewer traces a timeout from the provider to the screen. The mapper
> reports “refunded” before confirmation. Reproduce the timeout and recommend
> keeping the status pending. Recheck that path and actual confirmation on
> the corrected revision. A second reading cannot prove live settlement.

## Choose depth before assigning work

Separate the author's proof, independent judgment and external evidence.
Depth follows the decision and reach of a failure. One reviewer may need
a deep investigation. More reviewers only help if they can add coverage.

| Situation | Minimum useful work | When to go further |
|---|---|---|
| **Author verification** · Routine, reversible edit or isolated trial | Exercise the promise and meaningful failure. State the untested boundary. This earns no independent approval. | Start an independent review when requested, required, substantial work will be relied on or the change itself carries material risk. |
| **Focused review** · One bounded change or question | One independent reviewer reads the scoped diff, follows a caller and checks the relevant failure and both structural questions below. | Widen when evidence reveals another consumer, state transition or contract at risk. |
| **Extended review** · A shared rule, substantial feature or costly failure | Trace affected consumers and interactions, including failure, recovery, migration or rendered states as relevant. Check the relied-on result against the contract. | Add a reviewer when a distinct consequential check needs another perspective, skill or independent source of evidence. |
| **Council** · Complementary independent checks matter, or explicitly requested | Two or more independent first opinions. Assign each risk once and combine evidence. | Resolve disagreement with a discriminating check. Leave unavailable evidence open. |

**Before another agent or round**, name the unresolved failure, the evidence
the next check can obtain and what would change if it failed. Weigh the
consequence against delay, repeated context and coordination. Prefer a direct
probe when it settles the question. If only a device measurement or approval
can settle it, pursue that within authority or report the gap. Finish other
required checks. A higher score alone buys no additional round.

An independent reviewer authored neither the change nor its material design.
If you qualify and are asked to review, do it yourself. If you fix a part,
another reviewer checks that part. A delegate answers its assignment without
recruiting reviewers. Report unavailable independence. Include a human only
on explicit request. When delegating, convening a council or handling a
rating request, use [independent opinions](references/council.md).

## Establish scope and evidence

1. **Find the actual revision.** For a branch, resolve the intended target
   and verified upstream, then compare its merge base with HEAD. For local
   work include staged, unstaged and relevant new files. Preserve unrelated
   edits. Report missing references. Separate pre-existing issues.
   Reuse a verdict only for the same revision, requirements, evidence and
   requested coverage. Reuse individual checks where their inputs still hold.
2. **Trace the promise.** Read the complete scoped diff and necessary callers,
   contracts, comments and tests. Compare the accepted boundary example
   with actual results. Check a meaningful counterexample, including
   swallowed errors, misleading defaults and partial success. Could a broken
   result pass the checks? Could a correct implementation fail them?
   Flag tests that merely record an edit, even when green. Recommend
   removal without an equivalent replacement. Identify any distinct
   protection to keep. Finish the scope. Leave edits and fault injection
   to separately authorized work.
3. **Check affected surfaces.** Verify decisions, names, dependencies, public
   contracts, compatibility, trust boundaries and replacements where affected.
   Check current evidence for consequential technology or exposure changes.
   For substantial work review implementation first, then reconcile changed
   explanations, commands and figures against the result. Reopen contradictions.
4. **For UI or graphics**, follow [visual review](references/visual.md).
   Obtain independent review of actual renders and affected interactions.
   Missing rendered access leaves visual acceptance open.

## Apply both methods once

The review lead reads both sibling entries once and follows one affected path
through both questions. Pass delegates only the criteria they need. Combine
overlapping findings. A sound change may need no comment.

| Required method | Question to answer with evidence |
|---|---|
| `minmax-codebase` | What state, duplicate rule, dependency or operational step could disappear while preserving the promised result? |
| `improve-codebase-architecture` | Can a maintainer find the owner, follow failure propagation and add the next caller without bypassing the rule? |

> **Example · CSV importer** · A second tax rule under the importer creates
> another place to update rates. Use the existing invoice calculation. Keep
> import-specific row errors local. One finding addresses both questions.

A review stays read-only. No whole-system assessment, cleanup or implementation
follows from a recommendation alone.

## Verify findings and stop

- Try to refute each candidate through callers, tests, configuration and
  recorded intent. Check whether a tool already enforces the rule. Cite a
  guideline exactly and check its scope. Drop duplicates, taste and speculation.
- Separate severity from confidence. Report reproduced or fully traced defects
  as confirmed. Give a deciding check for a plausible risk. Ask the implementer
  about unsettled intent. Flag consequential unrelated issues separately.
- Rank by impact. Give the location, behavior, consequence, evidence and
  smallest correction. **P0** blocks release, **P1** is urgent, **P2** an
  ordinary defect, **P3** a useful minor correction. For disputed intent,
  persistent records or authorized PR comments use [findings and rechecks](references/findings.md).
- **Check growth even in round one.** Compare the retained diff against the
  original base and the pre-review revision when available. Separate authored
  code, tests and generated churn. If a fix adds a service and a suite for
  one duplicate dispatch, ask which guarantee the existing dispatch cannot
  meet. Pause disproportionate growth before requesting more edits. A larger
  patch can earn its cost with a demonstrated benefit.
- For a confirmed defect, ask what would let it recur. Recommend the smallest
  effective correction. Stop adding work if the fix already closes that path.
- After correction, recheck the affected path and newly exposed risks at the
  new revision. Reuse unaffected evidence. If a concern repeats with no new
  evidence, identify the deciding check or leave the gap explicit. Stop
  when the promised coverage is complete or blocked.

Return the revision, outcome, checks, limits and unresolved decisions to
the owner. Say when no actionable issue is established. Review grants no
authority to post, resolve discussions, merge or deploy.
