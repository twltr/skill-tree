---
name: marshmallow-tests
description: Choose the smallest tests that expose meaningful failures. Use for test design, regression coverage, mutation testing, suite reviews, excessive test code, pruning redundant cases and replacing brittle checks with behavior or boundary tests. Routine execution of existing checks needs no redesign.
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

## 1. Set the maintenance budget

**Aim for 30% tests. Treat 40% as the ceiling.** This is a local maintenance
policy. Review waste at any size. Never add tests to fill a quota.

| Count the same scope before and after | Include |
|---|---|
| P | Maintained production lines |
| T | Maintained tests, test helpers, doubles and hand-written fixtures |
| Test share | `100 × T / (P + T)`. With 60,000 production and 40,000 test lines the share is 40%. |

Use physical lines and one counting method. Exclude generated output, vendor
code and documentation from both sides. Identify ambiguous files and separate
generated case counts. Above 40%, actively cut the largest low-value groups.
Report any remaining excess and the specific failure each exception protects.
At fixed P, 40% permits at most `floor(2 × P / 3)` test lines. Use the
difference to estimate the review scope. Never sacrifice a unique critical
check for a percentage.

## 2. Use mutation testing to challenge the suite

Use mutation testing for critical, isolatable rules when a small test set can
distinguish meaningful alternative behavior. Skip it for styling, untouched
third-party code, or rules whose only test starts the full stack. A passing
positive and negative example alone tell you little about a cutoff.

```ts
function isAdult(age: number) {
  return age >= 18
}
```

Assume age is given in whole years. Both 17 → false and 19 → true still pass
if someone mistakenly changes `>=` to `>`. Which input exposes that mistake?

| Temporary change | Test that catches it | Decision |
|---|---|---|
| `age > 18` | **18 → true** | Include the first accepted age. |
| `age >= 17` | **17 → false** | Include the last rejected age. |
| `age === 18` | **19 → true** | Keep an older age if acceptance above the limit could break. |
| `age > 17` | None for whole years | Equivalent under the contract. Do not invent a fractional age. |

Start with 17 and 18. Keep 19 when the equality mistake matters. A hundred
older ages would still miss the strict comparison at 18.

1. **Start green.** Pick the smallest suite covering a risky decision. Use
   the project's mutation runner or change one expression in a disposable copy.
   Keep external services, real writes and paid operations out of the run.
2. **Introduce one plausible fault.** Move a boundary, bypass consent, drop a
   write or replay a payment. Rerun the same tests. Restore the original
   between trials. Keep the fault list and commands reproducible.
3. **Inspect failures.** A relevant failed assertion kills the mutant. Check
   the reason. Record build errors, runner crashes and timeouts separately.
   A rename or other harmless control should pass.
4. **Investigate survivors.** Was the line reached? Did the input distinguish
   the results? Did the assertion observe the effect? Confirm equivalent or
   unreachable cases against the domain. Flag uncertainty. For real gaps,
   improve an existing input or assertion before adding a case.
5. **Compare before and after pruning.** Replay the same meaningful faults
   and harmless controls on both suites. Restore lost protection or explain
   the retired requirement. Run the clean suite again. Report selected faults
   caught out of those tried, survivors and false alarms separately.

For a requested demonstration, run the comparison when feasible, even for
a tiny standalone example. Distinguish an illustrative run from product
evidence. Label any unexecuted predictions explicitly.

A matching set of detected mutations suggests duplication. Check differences
in risk, failure diagnosis and integration before deleting. Protect loss of
data, denied access, billing, duplicate delivery, simultaneous actions and
recovery after restart. A sampled result covers only the faults tried.

### Build a small mutation rig

Start from an unchanged, green baseline in an isolated copy. Select one changed
function or narrow source range and only tests that reach its decision. Prefer
the tool's per-test coverage mapping over rerunning the whole suite for every
variant. Stop a variant after a relevant assertion fails; a kill only proves
that assertion distinguishes that variant. Keep production files untouched and
record the tool, scope, selected tests and input revision.

| Stack | Narrow mutation and test selection | Cost and limits |
|---|---|---|
| Python / pytest | Configure `source_paths` and `pytest_add_cli_args_test_selection`, then run `mutmut run "my_module.my_function*"`. On Python 3.12+, mutmut can use statement execution to select tests that reached the mutated line. | Windows starts a new Python process per mutant, so a narrow function and test set matter. See [mutmut configuration and selection](https://mutmut.readthedocs.io/en/latest/). |
| Angular / TypeScript | With the Karma runner, scope `mutate` to a file range such as `src/rule.ts:12-24` and use `coverageAnalysis: "perTest"` to run only covering tests. | StrykerJS incremental mode with Karma tracks test names, not assertion edits under an unchanged name; force the affected mutations after changing such a test. Dependency, environment and other non-code inputs are not detected by incremental reuse. See [Angular setup](https://stryker-mutator.io/docs/stryker-js/guides/angular/), [mutation scope and coverage](https://stryker-mutator.io/docs/stryker-js/configuration/), and [incremental limits](https://stryker-mutator.io/docs/stryker-js/incremental/). |
| C# / .NET | Scope `mutate` to the changed source file and use `test-case-filter` for the relevant test class or method. `coverage-analysis: "perTest"` selects covering tests; `perTestInIsolation` costs more startup but gives more accurate coverage for some mutants. | The VSTest runner can combine mutants that have disjoint test sets in one run. Disable mixing or isolate the case when mixed changes could interfere. Compile errors and constant-value limits are reported separately from killed mutants. See [Stryker.NET configuration](https://stryker-mutator.io/docs/stryker-net/configuration/) and [mutant schemata](https://stryker-mutator.io/docs/stryker-net/technical-reference/mutant-schemata/). |

Do not treat incremental mutation results as complete when their dependency,
toolchain, test behavior or environment inputs changed. Rerun the affected scope
and label any reused result with the inputs that still match. No universal
mutation score is required; report the selected decision, tried variants,
survivors and limitations.

## 3. Find the rule behind the examples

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

## 4. Choose the smallest useful test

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

## 5. Cut an existing suite

Rank groups by the consequence and likelihood of the failure only they catch,
then by upkeep, runtime and false alarms. Start with repeated setup, source searches and
example matrices. Read a representative group before estimating savings.
A thousand generated examples may cost five lines to maintain.

| Question | Decision |
|---|---|
| Would a harmless rename, reordering or styling change break this? | Remove the implementation constraint unless it is itself a contract. |
| Would a missing permission check, wrong recipient or lost write still pass? | Keep the case for that decision. Sample interchangeable values only within it. |
| Is the only evidence a string in a source file? | Exercise behavior. Keep static checks for genuine static rules, such as forbidden imports. |
| Is every item independently maintained or legally required? | A compact whole-set check may be cheaper and safer than sampling. |
| Is this a temporary migration, diagnostic or obsolete fixture? | Retire it when its job ends. Keep the comparison until its replacement has been verified. |

State the final retained cases explicitly, including the fate of the last
copy of a redundant matrix. Give each removed group one reason. Name the
surviving evidence or explain why the check can go without replacement.
Restore protection if the smaller suite misses a meaningful defect.

## 6. Keep failures easy to locate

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

## 7. Show what changed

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
