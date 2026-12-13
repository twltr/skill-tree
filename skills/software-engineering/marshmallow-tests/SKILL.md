---
name: marshmallow-tests
description: Choose the smallest tests that expose meaningful failures. Use for test design, regression coverage, suite reviews, excessive test code, pruning redundant cases and replacing brittle checks with behavior or boundary tests. Routine execution of existing checks needs no redesign.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Marshmallow Tests

**Leaf skill** in Software Engineering. Use directly or through its domain.

**What could break for someone if we removed this check?** Name a plausible
failure and the decision that causes it. The same burden of proof applies to
old tests and proposed additions.

| Finding | Action |
|---|---|
| No lasting requirement, credible failure or useful diagnosis | **Delete** the check without a replacement. Skip it when designing new tests. |
| Another check exposes the same defect just as clearly | **Keep one.** Prefer the cheapest reliable observation. Remove redundant setup and unused fixtures too. |
| Many examples trace one rule | **Replace** them with a property, a worked example and only the boundaries that matter. |
| A check freezes a private detail | **Move** it to an observable outcome when that outcome matters. Otherwise delete it. |
| A different decision, interaction or known regression can still fail unnoticed | **Keep** the smallest case that exposes it. Name the failure. |

In an authorized cleanup, act on the findings. Remove the whole redundant group,
even when it accounts for half the suite.
For an audit, report the cuts and their consequences and leave the code untouched.

**Review trigger.** When test code exceeds one third of the production code
it covers, inspect the largest groups first. Compare like scopes, count test
helpers and identify generated material separately. Explain exceptions by
risk. A ratio alone cannot tell you which test to cut.

## 1. Find the rule behind the examples

### A list of letters

Suppose a control advances through a fixed ordered alphabet and stops at Z.
There are 25 tests for adjacent pairs. What does the product promise?

| Actual promise | Smallest useful evidence | What it catches |
|---|---|---|
| Advance by a requested distance | From A advance 11 to L, then 12 to X. Try to pass Z. | Wrong offset, lost position, incorrect end behavior |
| The exact order of a supplied 26-letter list matters | Compare the whole sequence once with an independent reference. Report the first mismatch. | A swapped M and N that both jumps miss |
| The control only delegates to a standard library | Exercise the user's result where the app supplies its own rule. Drop the library tutorial. | An incorrect argument or a missing update |

These are alternative contracts. Choose the one the system actually exposes.
Do not invent a jump operation to test a single-step control.

### Contrast across themes

Suppose normal text must reach a project minimum of 4.5 against its rendered
background. A test requiring white text in dark mode rejects a readable cream
and can accept white on pale grey.

1. Check the effective foreground and background for each distinct rule,
   including any opacity or overlay that changes the result.
2. If the project implements the threshold, try 4.49 and 4.50. Catch rounding
   and an accidental strict comparison. Use an independent reference value.
3. Drop repeated screen checks for an inherited token. Keep a screen case
   when a local layer changes the result. If every token pair is independently
   authored, check all pairs with one rule that identifies the failing pair.

Exact colors deserve their own assertion only when the exact value is a
product requirement. A source search cannot establish rendered contrast.

### Repeated values on the same side of a cutoff

Two copies of the same 30 examples above a threshold still leave the edge
untested. Remove the duplicate copy **and** replace the original sweep.
For a benefit starting at 500 cents, try 499 and 500. Add a larger amount
only if it can expose a different calculation error. State the final cases
explicitly so a reader can tell what was actually removed.

## 2. Choose the smallest useful test

Start with the user outcome. Trace who receives the input, makes a decision,
changes state and emits the result. That lifecycle defines the unit. A function
or file boundary alone gives little evidence about what to test.

1. **Find the failure.** Check the contract, reported defects and existing
   coverage. Resolve unclear requirements before treating them as expected results.
2. **Pick the level.** Can the cheapest test both expose and locate the defect?
   Go wider for facts that require real participants, such as a restart,
   simultaneous requests, persistence, rendering or a protocol handoff.
3. **Choose inputs.** Group inputs that reach the same decision. Use one
   representative per meaningful class. At a cutoff, check the last rejected
   and first accepted value. Add interior points only for a distinct risk.
4. **Choose the expected result independently.** Use a worked example,
   an external reference or a property. Copying production logic makes the
   same mistake pass twice.

**Example with an invoice.** Deliver the same payment of 30 twice against a
balance of 100. One ledger entry and a balance of 70 distinguish duplicate
storage from duplicate application. Keep a restart case if an in-memory
deduplication key would pass both checks and fail after reopening.

## 3. Cut an existing suite

Start with the biggest repeated setups, source searches, snapshots and
example matrices. Read a representative group before estimating savings.
A thousand generated examples may cost five lines to maintain.

| Question | Decision |
|---|---|
| Would a harmless rename, reordering or styling change break this? | Remove the implementation constraint unless it is itself a contract. |
| Would a missing permission check, wrong recipient or lost write still pass? | Keep the case for that decision. Sample interchangeable values only within it. |
| Is the only evidence a string in a source file? | Exercise behavior. Keep static checks for genuine static rules, such as forbidden imports. |
| Is every item independently maintained or legally required? | A compact whole-set check may be cheaper and safer than sampling. |
| Is this a temporary migration, diagnostic or obsolete fixture? | Retire it when its job ends. Keep the comparison until its replacement has been verified. |

Give each removed group one reason. Either name the surviving evidence or
explain why the old check needs no permanent coverage. Where uncertainty
remains, try breaking the promise in an isolated copy. If the smaller suite
misses a meaningful defect, restore the distinction.

## 4. Keep failures easy to locate

- Group cases by behavior. Use the case name and failure message to identify
  the decision, input, expected result and actual result. Document only the
  rationale a reader cannot infer. Prefer stable product terms to ticket IDs.
- Use a parameter table when setup, action and checks are identical. A row
  that selects a different workflow belongs in a separate named case. Let the
  runner collect cases independently.
- Share repeated neutral setup at its nearest common owner. Keep business
  expectations with the case. Avoid helpers that hide branches or assertions.
- Model unavailable, empty and missing states separately when behavior differs.
  Control clocks and ordering. Exercise the real decision behind a test double.
- Check the precondition when a false starting state could make the test pass.
  For a regression, reproduce the bug before fixing it and verify the repair.
  State any limit on running the same test against the earlier code.

## 5. Show what changed

Run the affected cases and the necessary combined checks. For significant cuts,
compare the old and new suites against the same plausible failures. Include a
harmless change that should now pass. Report untested risks explicitly.

| Report | Include |
|---|---|
| Protection | Behavior retained, redundant checks removed, meaningful failures still detected |
| Maintenance | Before and after lines including fixtures, with generated cases counted separately |
| Cost | Comparable measured timings if performance matters, with scope and environment |
| Limits | Checks that could not run, remaining uncertainty and why a requested target was missed |

Fewer test names, compressed formatting and moving cases into fixtures alone
do not establish a saving. A passing run establishes only what it exercised.

Source attribution and adapted methods are in [NOTICE.md](NOTICE.md).
