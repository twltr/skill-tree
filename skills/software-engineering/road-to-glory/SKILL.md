---
name: road-to-glory
description: Coordinate substantial engineering work when several owners, dependent changes or a staged rollout need a shared plan and verified handoffs. Use for a roadmap, an active plan or resuming delivery. Scout later items lightly and plan the work being decided now. A simple edit or an existing spec alone needs no flow.
metadata:
  skill-type: flow
  skill-tree: software-engineering
  short-description: "Flow: Plan active work and coordinate verified handoffs"
---

# Road to Glory

**Flow skill** in Software Engineering. The lead runs this sequence for Coordinated work.

Keep the outcome, decisions and remaining checks clear across handoffs. Use
only the phases the assignment needs. A delegate returns its part to the lead
without starting another flow. Respect the requested stopping point. For
read-only planning, keep the plan in the response. Creating records, contacting
others and publishing changes each require authority for that action.

**Example.** “Let customers cancel an unfulfilled order.” Suppose inventory
releases stock immediately while billing can time out. Check the agreed
customer message for a pending refund. Plan one cancellation across both owners and
test a retry after the timeout. A released reservation proves only the inventory
step. Keep billing open until the refund and duplicate checks pass.

## Understand and Assess

Carry forward the goal, constraints, scope of authority, risks, owners and
required evidence already established. Fill only missing context. On resumption,
check the plan against current source, decisions and outstanding work before
relying on it. For Direct or Standard work, return to the bounded task.

Use the methods selected for each role as its work arises. The lead owns
sequencing, integration and acceptance evidence. For substantial decisions and
deliverables, arrange independent agent review before dependent work relies on
them. Use one review for related questions that share evidence. A disposable
experiment can inform a later choice without becoming a delivery gate.
Identify what the next owner will actually rely on.

## Specify

Where behavior or a requirement is at stake, bring the relevant spec and
acceptance example into the plan. Have the responsible author resolve gaps from
settled decisions and evidence. Keep observations and conflicts visible until
resolved. Skip this step when no behavior decision needs it.

## Scout

**Investigate to the depth of the next commitment.** Start with the affected
behavior, owners, consumers and tests. Reuse verified findings. Check current
dependencies when they can change the choice.

| What is being decided? | Useful depth now |
|---|---|
| A possible later item | Capture the outcome, likely owner, material dependency or blocker and the event that would make it active. Stop before choosing files, APIs or work packages. |
| A choice today could foreclose later work | Investigate just that constraint now. Preserve the option or surface the trade-off before committing. |
| A plan someone will use now, including a planning-only request | Trace the actual path and failure cases. Resolve consequential choices and plan the next executable change even if coding comes later. |
| Work resumes | Compare the agreed plan with current code, contracts, decisions and pending changes. Reopen only affected assumptions. |

## Decide

**Challenge the plan before its costs spread.** When a hard-to-reverse
choice shapes dependent work or progress stalls on a disputed assumption,
use **Puppeteer** for a permitted independent alternative. Give the same
constraints without the preferred answer. Have the implementer and the
challenger test each other's strongest objection against one concrete
failure. A missing measurement calls for that measurement.

The lead checks the decisive evidence, records the choice, material rejected
alternative and reopening condition. Reuse an applicable decision council.
A participant in the design cannot supply its independent acceptance.
Block only work that depends on a missing fact or decision.

## Plan

Group active work by observable outcome. Give each package an owner,
verified paths, inputs, constraints, dependencies and a check that separates
success from likely failure. For migrations, include valid intermediate
states, recovery and a combined check. Have consequential decisions reviewed
independently before implementation relies on them. Stop at the requested
deliverable. A reviewed plan grants no implementation authority.

> **Example · Later exports, today's retention decision**
>
> A CSV export is on the roadmap. Leave its columns and writer open.
> Today's migration would discard previous invoice revisions. If the agreed
> export must reproduce an issued invoice, check a corrected invoice now.
> Preserve the issued revision through backfill, cutover and rollback.
> Plan the exporter in detail when that becomes the active assignment.

## Track

Maintain one current plan in the project's established system. For persistent
plans, boards, issues or pull requests, follow [tracking and closure](references/tracking.md).
Update the plan as evidence, decisions, assignments or blockers change. Record
what remains and the next executable step. For planning alone, stop here and
return the plan, review status and any open questions.

## Implement

Read the current plan before assigning work. Give each implementer its scope,
selected methods, shared contracts and expected evidence. Parallelize independent
work where permitted. Serialize overlapping writes. Integrate the results and
check decisive claims against the actual change.

## Verify

Exercise the agreed examples and relevant failure paths on the integrated
revision. For UI work, inspect the affected screens and interactions at the
relevant sizes and states. Give an independent visual reviewer the same build,
screen and brief. Distinguish local checks from deployed behavior.
Record missing access or evidence with the affected outcome and continue all
available checks.

## Review

Pass the requested coverage, exact revision, requirements, current evidence
and the decision that depends on it to the independent reviewer. Use the
review method's depth selection and both structural checks for the affected
implementation. Combine compatible checks on the same revision. Reuse valid
findings across handoffs. Recheck a changed assumption or newly exposed path.
A missing required measurement or approval blocks only the outcome that
promises it. A second opinion cannot replace that evidence.

If independent review is unavailable, name the gap and leave that acceptance
open. Include human review only on explicit request. Review grants no authority
to publish, merge, deploy or perform other external actions.

## Reconcile

Compare the verified system, code and tests with the accepted spec and any
affected technical documentation. Preserve a discovered trap where the next
edit could reintroduce it. For instance, a retry after a timeout may need a
stable request ID, a replay test and a reason beside ID creation. A cross-service
guarantee belongs with the contract. Reuse an existing check if it already
catches the failure. Before closing, check whether a future maintainer could
locate the rule and reproduce the failure without the temporary plan. Preserve
only what the existing owners need. Resolve discrepancies at their source.
A behavior defect goes back to its implementer for correction, verification
and scoped review. Give the documenter the reviewed revision and evidence for any
changed explanations. Have changed specs or documentation independently
reviewed against the result. Skip documentation work and review when unaffected.

## Complete

At each package boundary, including after merge or resumption, the lead
applies [tracking and closure](references/tracking.md#close-each-package)
without waiting for the whole rollout. Confirm the final change and cleanup
are covered by the applicable checks and independent review. Return the
verified scope, current records and any remaining blocker with its next action.
