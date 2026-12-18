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

Review a concrete change against its intended result and actual evidence. Two
things make a review worth having. It is **independent**: the reviewer did not
author the work being accepted, so implementers' own checks are evidence, not
approval. And its findings are **true**: each one was checked before it was
reported, because a false finding costs the implementer a round trip and teaches
them to skim the next review.

## A worked review exchange

Fictional change: a cancellation screen and the refund status behind it.

```text
Finding 1 [P1, confirmed]: refunds/status.py:58 maps a provider timeout to
REFUNDED. The requirement separates pending from confirmed, and nothing confirms
the refund. A customer whose request timed out sees "refunded" and may never be
paid. Reproduced with the timeout fixture. Smallest fix: map the timeout to
PENDING and leave confirmation to reconciliation.

Finding 2 [P3, confirmed]: at 360 px the select's chevron touches its right edge
in the form's open state (screenshot attached). Other controls use the shared inset.

Question 1: refunds/client.py:30 retries on every exception, including 4xx
responses. Is a 409 from the provider ever retryable? Recommended answer: no;
retry only timeouts and 5xx.

Dropped before reporting: refund_status() can return None, but its only caller
treats None as pending (refunds/views.py:41).

Implementer: Timeout now maps to PENDING, with a behavioral test. 409 is not
retryable, so the client retries only timeouts and 5xx. The chevron uses the
shared inset. Revised build at <revision>.

Reviewer: Rechecked on <revision>. The new test fails on the old mapping and
passes on the new one; narrow and wide form states render correctly; the retry
change adds no new path. All three resolved. Not covered: live provider
behavior, which no stated check reaches.
```

The question tests a real uncertainty without declaring an unproven bug; the
dropped candidate did not survive checking, so it cost the implementer nothing.
Severity and confidence are stated separately, and the recheck names what it did
not cover.

## Choose the reviewers automatically

The author verifies every change. An independent reviewer did not author the
work or its material design. The lead may review a delegate’s work under that
condition. If a reviewer fixes part of it, someone else checks that part.
Human review is included only by explicit request. Required permissions remain
in force.

| Scope | Review arrangement |
|---|---|
| A focused change or one decisive question | **Independent**. One capable reviewer inspects the affected behavior end to end. |
| A consequential risk with complementary ways to falsify the result, or a request for a council | **Council**. Use at least two independent reviewers with distinct questions. For deletion, one traces tenant identity from the caller, another checks which records the dry run would actually select. |
| An assigned review inside an existing review | Answer the assigned question and return evidence. The lead arranges coverage. Never recruit another council. |

Use **Puppeteer** when available. Give each reviewer the same requirement,
baseline, revision, diff, existing checks and runnable or rendered access.
Separate read-only contexts on one provider or model are sufficient. Keep
initial judgments separate from each other and the author's conclusion.
If capacity is limited, run isolated reviews in sequence. Missing independent
coverage remains open. Report the checks possible without it.

The lead verifies decisive findings against the actual change. Collect all
first reports before editing. A single demonstrated defect matters even if
every other reviewer missed it. Settle disagreements with a discriminating
check. Shared model assumptions can survive a unanimous vote.

**Optional wording.** Interpret `independent` or `council` as a choice for
this review only. In an explicit request like `council 9` the number is a
target out of ten. Ask each reviewer for a rating and the evidence behind
any gap. Report missing scores and unmet targets honestly. An unresolved
defect still blocks acceptance regardless of score. A low rating alone never
justifies another round or extra work. Omit ratings by default.

## Select the actual change

Split a mixed review by the expertise its questions need: behavior and
contracts, visual presentation and interaction, and factual agreement between a
figure and the system it explains; a strong code reviewer does not thereby
establish visual quality. Use one capable reviewer when that suffices, or bounded
specialists without duplicating the whole review for each. The lead keeps
integration and evidence coverage and does not manufacture a missing verdict.

Establish whether the target is uncommitted work, a commit, a branch or an
explicitly broader assessment. For a branch, resolve the intended target and its
verified upstream, then diff from the merge base to HEAD; comparing two branch
tips attributes the target branch's work to the proposal. Do not guess an
unavailable reference. For local work, include staged, unstaged and relevant new
files, and preserve unrelated changes. Reuse a prior judgment only for the same
revision, requirements, evidence and requested coverage. If a council, a new
lens or rendered evidence adds coverage, obtain the missing checks. Preserve
valid earlier findings. Scale the depth of a trivial change to its risk.

Read the complete scoped diff and enough callers, contracts and tests to
establish the affected behavior. Finding one defect does not finish the review.
Distinguish a regression introduced here from an existing issue; a broader
assessment may address existing problems, but label them as such.

For changed behavior, compare the accepted rule and its boundary example
with the evidence. Would a plausible wrong result still pass? Identify the
gap precisely. Return test design, pruning or deliberate fault injection as
separate assignments only when needed. A review does not start a mutation run.

## Review the result and its explanation

For substantial work assess implementation and source comments first. When
maintained explanations change, review those against the accepted behavior
once reconciled. Skip an empty documentation phase. A contradiction can reopen
the affected implementation finding.

Trace the changed behavior through the affected boundaries: correctness,
regressions, contract compatibility, data ownership and verification. Give
failure paths their own pass — errors swallowed or logged and ignored, broad
catches that hide unrelated failures, defaults and fallbacks that make an outage
look like a valid result. A passing test does not excuse a false model, a
duplicated owner, a missing requirement or misleading documentation.

Apply these criteria where relevant, from the methods the domain loaded for the
reviewer role:

- **Technology choices:** justified language, pattern, protocol, framework and
  dependency choices. Verify current evidence for consequential choices and
  changed exposure of protected data or trust boundaries, even on an existing stack.
- **Domain language:** meanings and names tested against actual scenarios and
  lifecycles.
- **Ownership and placement:** coherent ownership, public boundaries and
  file and module placement.
- **Reason comments:** reasons, models and invariants explained beside the code,
  and still true of it.
- **Test evidence:** whether the evidence distinguishes the relevant failures.
- **Documentation:** README, agent instructions and durable docs against their
  distinct owners; usable entrypoints, concise explanation and accurate primary
  visuals, with **Diagram Design** for explanatory figures.
- **Complete replacement:** whether an agreed replacement reached its consumers,
  or a purported completion leaves the retired owner active.

### Apply both methods in every engineering review

The review lead reads `minmax-codebase` and `improve-codebase-architecture`
once each through explicit skill lookup or their sibling `SKILL.md` files.
Pass the relevant criteria to delegates. Verify both questions were answered
against the change before reporting coverage. In a council, assign each
question once and combine the read-only findings.

| Method | Question for the actual change |
|---|---|
| MinMax Codebase | What unnecessary state, parallel rule, dependency or operational step did the change introduce? Which simpler construction preserves the behavior? |
| Improve Codebase Architecture | Can a maintainer follow the entry, decisions, state and public boundary? Does the chosen structure keep ownership and failure behavior coherent for consumers? |

Pass the scope, behavior to preserve and diff. Obtain a specific consequence
and smallest alternative for each finding. A sound change can pass both with
no findings. A focused review never expands into a whole-repository assessment,
planning exercise or refactor unless separately requested.

## Inspect rendered UI and graphics

For UI work, require the affected screen at the relevant viewport sizes, themes
and interaction states; for diagrams, icons and other visuals, their real
embedding size and surfaces as well as their semantic accuracy. Builds, source
inspection and component tests do not prove visual quality, and a screenshot
establishes only the state it shows. Judging visual direction, motion,
iconography or accessibility is design review: hand that part back to the agent,
which runs it from the middle, and do not invent a new aesthetic here.

Check spacing and padding, optical and icon alignment, text clearance around
chevrons, typography, contrast, clipping, overflow, responsive behavior and the
states the change touches, including focus, error and disabled. Verify
interaction and keyboard behavior when they are affected.

Obtain a read-only visual reviewer who did not author the design or
implementation, chosen through Puppeteer's model routing when available rather
than by coding strength, and give it rendered images; markup or an accessibility
tree is not visual evidence. Missing visual capability, reviewer or rendered
access is a specific blocked check: report it rather than accept the UI unseen or
hand the routine visual work to the user.

## Verify each candidate before reporting

Treat every suspected issue as a hypothesis and try to refute it:

1. **Confirm it happens.** Re-read the location and enough of its callers,
   tests and configuration to show the behavior occurs, not merely that a diff
   hunk read alone suggests it could.
2. **Rule out the usual false positives.** The issue predates this change; the
   surprising code is correct and its reason is documented nearby; a configured
   linter, type checker or test already catches it; the code deliberately
   suppresses it with a stated reason; or it is a style preference no rule asks
   for.
3. **Quote the rule.** A guideline finding cites the exact sentence and confirms
   that it covers this file; repository instruction files apply to their own
   directory and below.
4. **Classify by evidence:**

| Evidence | Record as |
|---|---|
| Reproduced, or traced end to end through the code | Finding, confirmed |
| Strong reading of the code, not executed | Finding, with the check that would confirm it |
| Depends on intent, an unknown input or an unsettled requirement | Question to the implementer |
| Refuted | Dropped; mention it only if the implementer would otherwise wonder |

Confidence and severity are independent: a certain typo is P3, and a plausible
data-loss path is a P0 question until it is settled. When candidates come from
delegated reviewers, check each decisive claim against the code before adopting
it; for a release-blocking candidate, an independent agent can re-check that one
claim with only the claim, the requirement and code access.

## Ask when the reason is materially unclear

For a material question, state the observed choice, the requirement or evidence
in tension with it and what answer would resolve the concern. Ask only questions
whose prerequisites are settled, number them and give your recommended answer to
each, in a short exchange with the implementer; the implementer answers here,
not the human user, so do not start a full interview.

Evaluate the reply against evidence and consequences: accept a supported reason,
request a correction or record an unresolved disagreement. An obvious defect
needs no question round. Do not force unanimity by repeating arguments, or
escalate technical choices the agents can settle themselves.

## Record findings and verify corrections

Order findings by impact with a compact label:

| Label | Meaning |
|---|---|
| P0 | Blocks release: data loss, security exposure, broken build or core path |
| P1 | Urgent defect on a path users or operators will hit |
| P2 | Ordinary defect or unmet agreed requirement |
| P3 | Worthwhile minor correction |

A finding states its location, observed behavior, impact, evidence class and
the smallest useful correction or missing decision. Intentional behavior and
personal preference are not defects; unmet agreed UI or documentation
requirements are. Do not pad a review with speculative defects, rewrites of
taste or inventories of unaffected code. When nothing actionable is established,
say so and report the verification limits.

When remote posting is authorized, post code findings on the relevant PR lines when supported, and
cross-cutting or UI findings in the review body:

- One comment per distinct issue; an issue that recurs names its other locations
  instead of repeating itself.
- Offer a ready-to-apply suggestion only when applying it fully fixes the issue;
  otherwise describe the fix.
- Link code at the reviewed revision's full commit hash, so the link still shows
  the reviewed lines after later pushes.
- After a remote write, confirm the provider's result; a local draft is not a
  posted comment.

Record questions, answers, decisions, corrections and recheck results, linked
to the revision and evidence, even when agents also talk directly. Keep the issue
informed of material blockers or changed scope; the active plan keeps unresolved
conditions without copying the transcript.

Close with a clear outcome tied to the reviewed revision: changes required,
blocked on specified evidence, or reviewed with stated checks and limits. After
corrections, recheck the affected behavior and any newly exposed risk; an earlier
approval does not cover new edits. Resolve a discussion only once its
disposition and evidence are recorded.

For a confirmed defect, check what would let the same mistake slip through
again. A misleading name may need clarification, an ambiguous contract a
decision, or a missed boundary a better example. Recommend the smallest
effective correction. If the fix already closes that path, stop there.

Compare the retained code and test diff with the previous round. Drop
speculative additions. When the same concern repeats without new evidence,
isolate the deciding check or report the gap. Reopen only when a correction
or fresh evidence invalidates an assumption. Do not iterate for consensus.

Return the outcome to whoever owns the work. That owner handles cleanup,
changelog, issue closure and merge sequencing; this skill neither deletes plans
nor merges because the review passed.
