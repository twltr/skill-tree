---
name: road-to-glory
description: Coordinate substantial engineering work when several owners, dependent changes or a staged rollout need a shared plan and verified handoffs. Use to plan, resume or deliver that work. A simple edit or an existing spec alone needs no flow.
metadata:
  skill-type: flow
  skill-tree: software-engineering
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
them. Combine related questions in one review when they share the same evidence.
Apply the review choices below at each such handoff.

## Specify

Where behavior or a requirement is at stake, bring the relevant spec and
acceptance example into the plan. Have the responsible author resolve gaps from
settled decisions and evidence. Keep observations and conflicts visible until
resolved. Skip this step when no behavior decision needs it.

## Scout

Trace the affected behavior to its owners, consumers and tests. Check live
dependencies where they determine the choice. Give scouts independent questions
when useful and allowed. Reconcile conflicting evidence at its source. For
future work, establish the need and likely blockers, then defer detailed
investigation until the work becomes active.

## Decide

Have the implementer evaluate consequential design choices. Record the chosen
approach, evidence, rejected alternatives that mattered and what would reopen
the decision. Block only work that depends on a missing fact or decision.
Continue the rest.

## Plan

Group work by observable outcome. Give each package an owner, inputs, verified
paths, constraints, actual dependencies and a check that distinguishes success
from likely failure. For migrations, identify valid intermediate states,
recovery and how to prove the combined result. Review consequential plan
decisions before implementation.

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

Use the requested review mode where applicable. Otherwise choose **Independent**
for one qualified agent outside the authorship of the work, or **Council** when
distinct failure modes warrant separate approaches. Supply the decision or exact
revision, requirements, evidence and remaining uncertainty. Send substantial
implementations for both architecture and simplification checks within that
review. Follow the reviewer’s method for findings, corrections and focused
rechecks. Carry forward valid reviews. Reopen only affected conclusions when
the evidence changes.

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

Confirm the final change, including cleanup, is covered by the applicable
checks and independent review. Preserve decisions and evidence before retiring
finished work records. Keep unmet acceptance conditions open. Return the result,
its verified scope, the current record and any remaining blocker with the
next action.
