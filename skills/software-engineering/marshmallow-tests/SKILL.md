---
name: marshmallow-tests
description: Design tests around behavior and cut checks that add no protection. Use when choosing test units, levels, boundaries or regression cases, reviewing a suite, replacing brittle assertions or removing redundant tests and fixtures. Simply running existing checks needs no redesign.
metadata:
  short-description: "Leaf: Design meaningful tests and cut redundant checks"
  skill-type: leaf
  skill-tree: software-engineering
---

# Marshmallow Tests

**Leaf skill** in Software Engineering.

**What could break for someone if this check disappeared?** Ask that before
adding a test and when reviewing an old one. Keep the smallest set that catches
the failures that matter and tells a maintainer where to look. Cut the rest.
When a real bug escapes, find the distinction the suite missed. Prefer
sharpening an existing example if it can protect both outcomes. A bug
history need not become a growing list of near-identical tests.

### Example 1 · A payment of 30 arrives twice on an invoice of 100

> **Keep** · One replay case checks one ledger entry and a balance of 70.
> Two entries reveal duplicate storage. A balance of 40 reveals double application.
>
> **Cut** · Counting calls to a private helper adds no protection here.
>
> **Add only if promised** · Replay across a restart when deduplication
> must outlive the process. A memory-only guard could pass the first case.

## Find the unit and its boundaries

1. Start with the outcome and the rule that must hold. Trace the input through
   the decision, state change and observable result. Group cases around that
   lifecycle. A function, class or file may cover only part of it.
2. Choose the cheapest level that can expose **and locate** the defect.
   Go wider when the fact exists only between participants. For instance,
   simultaneous delivery can expose a race that sequential replay cannot.
   Name the extra fact before repeating a case at another level.
3. Group inputs that exercise the same decision. Take one representative
   per meaningful class. At a cutoff, use the closest rejected and
   accepted values. For free shipping from 5,000 cents, 4,999 must pay
   and 5,000 must qualify. Keep a higher value if the rule could accidentally
   accept only the exact amount. Drop a hundred interchangeable higher totals.
4. Derive expectations independently from a contract, worked example or
   property. Check the starting state if the final value could pass by accident.
   A double must preserve the relevant distinctions, such as a missing record,
   an empty result and an unavailable service. Resolve unclear requirements
   before encoding them.

### Example 2 · Can an extension silently accept an invalid record?

> **Compatibility claim** · A new input path shares normalization with an
> existing importer. Compare a previously accepted case and the nearest
> rejected case when the change could erase that distinction.
>
> **Observable check** · A missing required value must still fail. A successful
> response with the incomplete record silently dropped is a different result.

Use the current contract to judge intentional changes. Historical behavior
alone cannot turn an old bug into a requirement. Keep a regression case only
when it protects a distinct promise.

## Decide what stays

Review groups by the consequence of a missed failure and the cost of keeping
them. Start with repetitive setup, example matrices and brittle checks.
Apply the same standard to a proposed addition.

| What the check contributes | Decision |
|---|---|
| No current requirement, credible failure or useful diagnosis | Delete it outright. Skip it when designing new tests. |
| Another case catches the same defect as clearly | Keep the cheapest reliable one. Remove the duplicates and orphaned fixtures. |
| Many examples demonstrate one rule | Keep the boundaries and a discriminating example or property. |
| A harmless rename or reordering breaks the test | Drop the constraint. If a real contract depends on the behavior, exercise its observable result. |
| An independently maintained value, permission or interaction can fail alone | Cover it. A compact whole-set check can name the failing item. |
| A known defect can escape the remaining cases | Keep a focused reproducer. Confirm it fails on the broken version and passes after repair when feasible. |

For example, 25 adjacent letter checks may all exercise one advance rule.
If the alphabet itself is maintained by hand, a swapped pair can escape a
sample. Compare the whole sequence once with an independent reference. If a
library supplies the sequence, exercise the application's own decision at the
end of the list. A source search can enforce a forbidden import but cannot
show that the control stops at the last letter.

For a contrast requirement, check the rendered foreground against its actual
background. Drop repeated screen checks for the same inherited colors. Keep
a separate case where a local overlay changes the result. Requiring white text
would reject readable cream and still allow white on pale gray.

In an authorized cleanup, remove the entire redundant group, including the last
copy when nothing warrants it. Preserve evidence still needed by an active
refactor. For an audit or a design request, give the decisions without editing.

## Make the remaining tests useful

- Keep related cases together. Name the behavior and report the input,
  expected outcome and actual result at the failing decision.
- Use parameter rows when setup, action and checks are identical. Give distinct
  workflows separate cases the runner can collect independently.
- Share neutral setup close to its users. Keep business expectations visible
  in each case. Control clocks and ordering where they affect the outcome.
- For a new behavior, start with one failing case and the smallest change that
  satisfies it. Reassess the next risk against what that case already proves.

Run the affected cases and necessary integration checks after edits. For each
removed group, name the surviving evidence or explain why no replacement is
needed. When an authorized reduction could remove distinct protection,
compare the affected checks before and after against the same known failures.
Restore any lost protection for a live requirement. State what
remains unverified.

For a suite reduction or a test budget question, use the
[test volume guide](references/test-volume.md) to measure the change.
Count maintenance saved separately from case count.

[Sources and adaptations](NOTICE.md)
