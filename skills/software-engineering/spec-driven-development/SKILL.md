---
name: spec-driven-development
description: Define, update or reconcile a lasting behavior or quality requirement and its acceptance examples before implementation. Use for new rules, missing or conflicting specs and consequential ambiguity. A fix restoring an agreed rule can use its existing contract.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
  short-description: "Leaf: Settle behavior and trace acceptance to evidence"
---

# Spec-Driven Development

**Leaf skill** in Software Engineering. Works from a requested outcome, the
affected contract and available evidence. It loads no other methods.

A spec is the shared contract between the person requesting the feature and
the agent delivering it. State the observable guarantee, the conditions under
which it holds and the invariant that must survive changes of implementation.
Use the smallest example where plausible interpretations disagree. Keep the
product decision distinct from a convenient implementation detail.

### Example 1 · Does the pause rule still apply?

> **Existing contract** · Opening Settings freezes a solo match. A ticking
> clock behind that menu is a defect. The existing promise already settles it.
>
> **Changed contract** · In a shared match the other players keep playing.
> State which clock controls expiry. Show both the changed multiplayer outcome
> and the unchanged solo outcome. A broader pause rule would change both.

| Evidence | Decision |
|---|---|
| A maintained contract already settles the case | Reuse it. Return its location and the distinguishing check. A new spec would duplicate the rule. |
| A new or changed promise is settled | Amend its owner before design. Include the exception that might break an existing consumer. |
| Several outcomes remain defensible | Bound the change to settled behavior or expose the missing decision and its consequence. Preserve alternatives as open. |
| Only implementation, layout or wording changes | Leave the behavioral contract alone unless a quality guarantee changes. |

**Two specs disagree.** Compare their owners, authority, scope, conditions
and any explicit supersession. Give one input for which they require
incompatible outcomes. A higher number or newer date alone settles nothing.
If both still apply, retain both rules and surface the conflict to the lead
before editing either one. State the smallest choice needed, who would lose
which guarantee and which acceptance case would change. Continue independent
work. A confirmed scope distinction can preserve both rules.

### Example 2 · Does a button need its own spec?

> **Appearance** · A new approved color needs a rendered check of the affected states.
>
> **Behavior** · The design system promises keyboard access to every primary
> action. Changing when an action is reachable affects that shared contract.
> Update the promise and keyboard example at their existing owner.

In analysis or review, return findings or proposed text only. A spec-only
request ends with that spec. It grants no implementation or publication
authority.

## Maintain the smallest useful contract

Follow the project’s existing contract format and location. Where none exists, use
**one numbered Markdown file per independently changeable feature or important
topic**. Start at `specs/001-<topic>.md` in a new project. Continue
the highest issued number. Keep the ID through renames and retirements. Reuse
the current file for later decisions, including decisions made in conversation.

1. **Find the owner.** Search by feature, old names, IDs and behavior before
   adding a file. A copy edit, refactor or command change with unchanged
   product behavior usually needs no spec.
2. **Fill only a gap that affects this decision.** A routine fix that
   restores a settled rule needs no backfill. For a relevant gap, use accepted
   decisions, existing contracts, real behavior, tests and examples. Trace the decisive evidence. Mark inferred behavior as
   **Observed** until confirmed. A passing test can encode an old bug.
3. **Settle the change before implementing it.** Write the user's latest
   authorized decision into the affected rule and acceptance example. Preserve
   scope, reason if known and a durable source or concise decision note.
   For an extension, identify which consumers or inputs gain the new rule
   and which keep the previous one. Preserve an explicit compatibility
   promise when wording about the new path is ambiguous.
   Distinguish current behavior from the target while they differ. Surface
   conflicts with binding constraints. Ask only about unresolved choices
   that would change the outcome.
4. **Prove the rule.** Trace the acceptance example to the cheapest reliable
   check, including the boundary or failure that could distinguish a wrong
   implementation. Name the evidence needed for external guarantees.
5. **Reconcile only what changed.** For an amended promise, update affected
   code, tests and links within scope. Remove resolved questions and stale wording. Preserve the reason for
   consequential changes through a decision reference or history. Keep pending
   delivery in its issue. In a review-only task, report the gap and proposed edit.

For a draft, return the proposed path and actual text. With write access and
an implementation request, update the authoritative source in place. In a repository with `specs/011-login.md` as the highest number,
the next recovery decision would use the path shown below.

### Copy only the lines that carry information

```md
# SPEC-012 · <feature or decision>

**Decision** — <who needs what, why, source>
**Rule** — <condition → observable result, including a meaningful exception>
**Quality** — <operating conditions, measurable limit or invariant, how checked>
**Acceptance** — <starting state → action → observable outcome> · <check>
**Observed** — <current evidence if it differs or is unconfirmed>
**Open** — <unresolved choice and consequence>
```

Keep local nonfunctional requirements with the feature. Put a shared guarantee
in one numbered topic spec and link its affected features. Split only when
decisions change independently. Give individual rules stable IDs when another
artifact actually refers to them. Keep machine-readable contracts authoritative
for their fields. Do not copy their inventories into Markdown.

### Worked example · `specs/012-recovery.md`

> # SPEC-012 · Recover an interrupted import
>
> **Decision** — Operators can resume an import after a crash. Repeating an
> accepted row would charge the customer twice (product decision D-7).
>
> **Rule** — On reopening, continue from the last committed row. Retrying
> the same import must preserve every previously committed charge exactly once.
>
> **Quality** — Across a process restart, zero duplicate or lost charges per
> import. Compare the persisted ledger with the input after recovery.
>
> **Acceptance** — Stop after committing row 2 of 3, before acknowledging
> it. Reopen and retry. The ledger contains one charge for each of the three
> row IDs. See `tests/import_recovery.py`.

This example is fictional. If the owner later requires explicit confirmation,
edit SPEC-012 in place. Require confirmation before continuing and add the
decline outcome to acceptance. Preserve the ledger invariant. Until verified,
record any automatic continuation as observed behavior. Skip the separate
proposal, design, tasks and history files unless the project needs them.

## Close the gap

Trace each changed rule to its implementation and a check that distinguishes a
plausible failure. For shared behavior, include an affected consumer. Report
what passed, what remains observed or undecided, and where evidence is missing.
A test that disagrees with a requirement is a conflict to investigate. Never
rewrite the requirement to fit an accidental result.

A discovered edge case can expose a missing promise. If the agreed rule
already covers it, improve the evidence. Amend the contract only when the
meaning changes or the accepted distinction would otherwise be lost.
A bug report alone does not establish a new product rule.

Aim for one screen for a routine rule, often under 300 words. Beyond 500,
look for copied schemas, unrelated procedures or independent decisions.
Keep necessary exceptions and evidence at any length.
