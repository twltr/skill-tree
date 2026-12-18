---
name: golden-comments
description: Keep the reasons for business rules, defaults, pattern relationships, configuration limits and verified failure guards beside their implementation. Use when adding or reviewing these decisions. An obvious edit needs no new comment.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Golden Comments

**Leaf skill** in Software Engineering. Works directly on source and its evidence.

Write the explanation a maintainer needs before changing the mechanism.
Read existing comments first. Preserve sound reasons as you edit, and capture
settled decisions while their evidence is still available. A clear name may
already say enough. A reader should be able to recognize a previously
discovered trap before repeating it. If a fix makes the trap impossible,
retire the obsolete warning and preserve any reason still needed.

## Example · Why reuse the payment key?

In this fictional incident, a trace shows the provider accepted a charge but
the reply timed out. A retry with a fresh key charged the customer again.
The provider deduplicates identical requests under one key for a limited time.
The caller reconciles expired attempts separately.

**Before.** The comment repeats the instruction.

```python
# Use the attempt key.
provider.capture(attempt.payload, key=attempt.saved_key)
```

**After.** The same line carries the reason a refactor must preserve.

```python
# A timeout after capture once led to a second charge when the retry used
# a fresh key. Reuse the saved key so the provider recognizes this attempt.
# Recheck the retry deadline if the provider shortens its deduplication window.
provider.capture(attempt.payload, key=attempt.saved_key)
```

Check the actual provider guarantee, key persistence, unchanged payload and
deadline enforcement. A test that drops the reply after capture and then
retries should observe one charge. A local transaction alone cannot guarantee
what a remote provider did.

## Recover the reason without inventing a history

- **Verified failure.** Use an incident record, trace, reproduced regression
  or other reliable evidence. Preserve the trigger, consequence, why the guard
  works and what would warrant revisiting it. Link a stable test or record
  when it helps the reader verify the claim. A reproduction proves what can
  happen under those conditions. Claim a past production incident only with
  evidence that it occurred there.
- **Plausible risk.** Describe the condition and possible consequence. For
  example, “A timeout can hide a successful capture. Keep the saved key so a
  retry identifies the same attempt.” Leave out unsupported causes and motives.
- **Conflicting evidence.** Check the contract, implementation and tests.
  Correct stale explanations within scope. Surface a defect or unresolved
  choice before presenting an invariant as enforced.

Use the repository's language. Omit transcripts, author credits for the change,
review rounds, temporary ticket shorthand and sensitive data. Fold corrections
into the existing explanation. Never let a cleanup erase a still-valid reason.

## Place the explanation where it will be found

**At the decision.** Preserve ordinary design reasons too. A factory can
own validation for several constructors. An observer may have to unsubscribe
when the view detaches. Explain the reason where the design could be undone.

| When a change could… | Explain beside the mechanism |
|---|---|
| Introduce a second source of truth | Which writer owns the transition, which values are derived and how consumers stay consistent. |
| Create a race or lose data | Which check and write must stay atomic, what the lock or lease protects and when a retry is safe. |
| Change a fallback or default | Why missing, blank and zero mean different things. A zero retry budget must not fall through to the positive default. |
| Keep a temporary bridge alive | Which owner replaces it and which consumer or condition must change before removal. |

Where a plausible edit could duplicate authority, cause a race or lose data,
keep the reason in source even if the contract is documented elsewhere.
Verify claims about transaction boundaries, access controls, reconciliation,
ordering and external effects against their owners. Use a short severity cue
only when it helps the reader see a specific consequence.

**At the setting.** Keep purpose, units, default, limits and special values at
the declaration or schema. Let names, types and validation express facts they
already enforce. Explain the reason for a surprising bound or default there.
For example, in a fictional schema the worker checks for cancellation between
polls.

```yaml
poll_interval_ms:
  type: integer
  minimum: 100
  maximum: 2000
  default: 500
  description: >
    Delay between polls in milliseconds. Shorter waits increase provider
    traffic. The upper bound limits the scheduled wait before the next
    cancellation check.
```

Verify how the loader applies defaults and rejects invalid input. A guide can
explain tuning across settings and how to inspect effective values. Link the
declarations for exact numbers.

**At an important entrypoint.** Give the reader a compact map of the unit.
Name established patterns after checking their defining roles in the actual
code. Identify concrete participants, how they interact, why that division
matters and where to extend it. Use a descriptive name for a local mechanism.
Mark uncertain analogies as such.

```python
"""Dispatch commands while lifecycle.py owns the task state machine.

The registry selects a handler for each decoded command. Handlers request
state changes through lifecycle.transition and reach providers through
CatalogGateway. This lets several transports share one transition policy
and keeps provider fields out of that policy.

Register new commands here. Reassess synchronous dispatch if commands need
durable delivery. The registry cannot persist or replay a command.
"""
```

This fictional briefing explains a local design. Link a wider architecture
chapter when it explains relationships beyond this unit. Keep lasting behavior
and acceptance in the spec and executable examples in tests.

## Check the result

Read the changed source without the conversation. Can a maintainer find the
mechanism, explain its participants and tell what would break if it changed?
Check each material claim and link against the evidence. Use the ordinary
verification for the change. A prose-only task needs no new tests or redesign.
For review alone, report the location, evidence and suggested wording.
