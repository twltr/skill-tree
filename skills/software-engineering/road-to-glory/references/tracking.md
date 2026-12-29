# Tracking and closure

Use the project's established workflow and reuse current records. Keep detail
where the next worker can resume. A plan in the requested response is enough
for an advisory assignment. Create or change records only within the assigned
scope. Reuse existing authority and verify each external write at the provider.

## When the repository owns the plan

If the project needs durable coordination and has no other convention, use
`ROADMAP.md` for open outcomes and link each row to one versioned
`plans/<descriptive-name>.md`. Give the board a short statement of purpose.
Keep the row to a few lines about the outcome and any blocker. Future items
need only the goal, settled choices and open questions.

For active work, keep these details together in the plan.

- State the outcome, why the work belongs together and what must be protected.
- Link durable decisions and acceptance examples at their owners. Keep execution
  choices, their reasons, evidence and reconsideration conditions here.
- List the packages, owners, verified paths and dependencies. Include the
  remaining checks beside the behavior they establish.
- Record progress when a worker returns, a revision changes or evidence arrives.
  For blockers, state what was tried, which outcome is affected, what can proceed
  and exactly what would unblock it. Keep deferred work visible.

Keep the plan in tracked source when the repository uses Git and the task
permits it. Without version control, identify its actual durable location.
Keep scratch files separate, verify the host's ignore rule before using them,
and move needed evidence to a durable home. Do not link collaborators to private
paths or commit raw transcripts.

## When remote collaboration is in scope

Verify the repository, tracker, access and authorized actions first. A remote
URL alone establishes none of these. If access fails, preserve the available
work and report the missing remote operation. Local work needs no extra tracker.

1. Reuse or create an issue for a meaningful outcome or independently verifiable
   package. Include scope, exclusions, settled constraints, actual blockers,
   acceptance and an accessible plan link when available. Keep collaborators
   current on material decisions, blockers, results and next steps.
2. Follow the branch and draft conventions. Open or update the same pull request
   once a concrete change is reviewable. Link its issue, explain the resulting
   behavior and identify the revision, checks and limits.
3. Attach actionable findings to the affected lines where possible. Record
   broader findings with their evidence, including screen and state for visual
   issues. Preserve material questions, answers, corrections and rechecks or
   evidence for disagreement. Resolve threads only after disposition and
   required verification. Confirm the provider shows the intended result.
4. Include cleanup in the reviewed change before an authorized merge. Check
   that no new behavior slipped into cleanup and that replacements retired
   the superseded owners. Pin historical plan links to the last accessible
   revision or preserve a concise decision summary in the issue.

## Close each package

Check the agreed scope and the revision on `main` or `master`. A local
result needs explicit owner acceptance for early closure. Label it local.

> **Example · One release, several issues.** The adapters are accepted on
> main. Close each adapter now. The rollout stays open once, with its device
> check. If one adapter explicitly promises a device measurement, only that
> adapter still needs that proof. Mark the other rows in the shared plan.

Read the issue at the provider. If automatic closure missed it, close it as
`completed` and confirm state and reason. Check the linked parent checklist,
plan and roadmap against the confirmed outcome. Verify each affected entry.
Keep shared plans while other work depends on them. If a write fails, report
that discrepancy and continue unaffected work.

Preserve decisions and results at their owners. Under the default repository
convention, retire the finished roadmap row and active plan and add one
concise `CHANGELOG.md` entry. Preserve specs and shared artifacts.
