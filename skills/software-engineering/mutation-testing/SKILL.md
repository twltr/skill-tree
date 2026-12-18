---
name: mutation-testing
description: Determine whether tests catch deliberate faults in code. Use for mutation runs, configuring a mutation tool, investigating surviving mutants or comparing fault detection across suites. Ordinary test design, pruning and regression runs need no mutation experiment.
metadata:
  short-description: "Leaf: Check which deliberate faults tests catch"
  skill-type: leaf
  skill-tree: software-engineering
---

# Mutation Testing

**Leaf skill** in Software Engineering.

A passing test can reach a decision without noticing a wrong result. Change
one decision temporarily and observe whether the same tests fail for the
right reason. The changed program is a *mutant*.

## A cutoff in whole years

Suppose `isAdult(age)` returns `age >= 18`. Tests for 17 and 19 both pass if
a developer accidentally excludes 18. These are illustrative predictions.

| Temporary expression | Distinguishing observation |
|---|---|
| `age > 18` | 18 must qualify. This variant survives the original pair. |
| `age >= 17` | 17 must be rejected. |
| `age == 18` | 19 must qualify. |
| `age > 17` | Equivalent for whole years. A fractional input would violate the contract. |

For a requested demonstration, run the experiment when feasible. Label
predictions, standalone demonstrations and results from the actual project
separately.

## Run a focused experiment

1. **Pick the decision.** Identify the requirement, a plausible mistake and
   the observable effect. Prefer a narrow function or changed range with
   fast covering tests. If the only route needs live writes or an unsafe
   environment, report the limit and stop that run.
2. **Establish a baseline.** Use an isolated, disposable copy of the exact
   input revision, including relevant local changes. Keep external services,
   paid operations and real data out. Run the unmodified selection first.
   Resolve a failing or unstable baseline before attributing failures.
3. **Vary one decision at a time.** Use the project's runner or edit a single
   expression in the copy. For mutmut, StrykerJS or Stryker.NET, consult
   [runner selection](references/runners.md). Try a shifted cutoff, skipped
   write or bypassed guard. Rerun the same tests. Restore the original
   between trials. Include a harmless change as a control.
4. **Inspect the evidence.** A relevant failed assertion confirms detection.
   Identify the assertion and why it failed. Separate build errors, runner
   failures, unrelated assertions and timeouts from confirmed detections.
   A failing harmless control calls the comparison into question.
5. **Explain survivors.** Did a selected test reach the line? Did its input
   change the result? Did an assertion observe that result? Distinguish a
   missed fault from absent coverage, unreachable code or an equivalent
   variant. Check equivalence against the contract. Leave uncertain cases
   open. For a real gap, identify the smallest distinguishing observation.
6. **Verify restoration.** Rerun the clean selection and check that no
   experimental changes remain. Keep the commands and variants reproducible.

## Compare suites when requested

Hold the product revision, inputs outside the tests and environment fixed.
Replay the same variants and controls on both suites. Name each lost or gained
detection. Matching results cover only the faults tried. They cannot establish
that two tests protect the same integrations or diagnose failures equally well.

Report the scope, runner version, selected tests, baseline and final clean run.
For each variant give its outcome and evidence. Keep tool-native scores separate
from confirmed detections among the faults tried. Report inconclusive runs,
false alarms and skipped work explicitly. No universal score is required.
For a consequential missed fault, pass back the input and observation that
would distinguish it. A later run can replay that specific challenge after
a correction. A prior detection establishes only what that revision caught.

[Sources](NOTICE.md)
