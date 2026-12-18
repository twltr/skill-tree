---
name: engineering-documentation
description: Maintain a repository's human quick start, agent instructions and technical guides. Verify commands and explain design or operational choices that span components or serve external users.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Engineering Documentation

**Leaf skill** in Software Engineering. Use directly or through its domain.

Start with a reader and the task or decision they face. Inspect the affected
code, contracts, tests, instructions and working commands. Update the smallest
existing explanation that serves that reader. Many changes need no guide.
If following a guide exposes a trap, correct the step that led there. A
reusable instruction should work for someone who never saw the discussion.

**Fictional example.** A payment service can lose the response to a successful
charge. Its README says “Retries are safe.” An operator needs to know whether
to submit another payment. Replace that vague promise with a link to the
recovery procedure. The relevant passage could read as follows.

> A timeout leaves the payment pending. Look up the original attempt in
> `PaymentStatus` before intervening. A new attempt can charge the customer
> again. If the provider can no longer identify the original request, hand
> the unresolved payment to reconciliation.

The gateway comment explains why a retry reuses the saved key. The procedure
explains why the operator must wait and what to do next. Verify both claims
before writing either.

## Put each answer where it changes a decision

| Reader's question | Owner |
|---|---|
| How can I try this and check it works? | `README.md` gives people a short path to a working example and a test. |
| What must an agent do differently in this repository? | `AGENTS.md` gives local actions, constraints and verification routes. |
| What can a consumer rely on? | The spec or authoritative contract holds lasting behavior, quality limits and acceptance examples. |
| How can I exercise a rule or reproduce the failure? | Tests provide executable examples, including relevant exceptions. |
| Why does this guard or boundary exist? | Explain the decision beside the mechanism in source. |
| What does this setting control? | Its declaration or schema owns meaning, units, defaults, limits and special values. |
| How do these parts fit together, and why? | An existing chapter, runbook or integration guide can explain relationships and trade-offs beyond one location. |

Preserve authoritative schemas, API references, decision records and stable
links. Return unsettled behavior to its decision owner. A test may reproduce a
defect. Keep work status, release evidence and temporary blockers in the issue
or plan.

## Help a person get started

Write the README for someone with a clean checkout and no agent session.
Show purpose, prerequisites, working directory, minimum safe configuration,
install and run commands, a demo with recognizable output and the relevant
test. Include only applicable steps. For an SDK, a runnable call and its
expected return value can be the demo. Link deeper setup and operations.

Keep agent instructions short and actionable. For example, “After changing a
payment adapter, run the offline provider suite. The default suite skips it.”
Link the command where it is maintained. Omit repeated setup, project tours
and generic advice. Verify discovery, scope and precedence on the actual host
before claiming an agent loads the instructions.

## Add a guide only when it earns its place

Use a longer explanation for a recurring question across components, a
consequential architecture or operating choice, or an audience that needs
guidance without reading the code. Expand a related section before adding a
file. Keep larger books navigable with ordered chapters, stable anchors and
topic folders for independently useful material.

- **Architecture.** Trace one real input through participants, ownership
  changes, persistence, failure and recovery. Explain why the arrangement
  matters to the system and what would justify a different one. Link the
  contract and relevant symbols for details.
- **Operations.** Explain how interacting settings affect outcomes, how to
  check effective values and when reload, recovery or rollback is necessary.
  Link the declarations for individual values. Keep secrets out.
- **External integrations.** Show an end-to-end use, a likely error and
  recovery. Link versioned types, compatibility rules and relevant limits.

### Example · How a fictional catalog client isolates provider changes

| Pattern and primary reference | Implementation | Relationship and reason |
|---|---|---|
| [Gateway](https://martinfowler.com/eaaCatalog/gateway.html) | `providers/catalog.py:CatalogGateway` | Converts provider responses into catalog records. A provider field rename stays here. |
| [Composition Root](https://blog.ploeh.dk/2011/07/28/CompositionRoot/) | `app.py:create_app` | Supplies that gateway to the importer so the importer can stay independent of provider setup. |

Check named patterns against actual participants and inspected primary sources.
Explain departures. Label uncertain analogies. A reference can establish the
definition without establishing the author's original motive. Link the local
rationale for detailed construction choices.

### Example · One lifecycle with a review loop

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/turn-lifecycle.dark.svg">
  <img src="assets/turn-lifecycle.svg" alt="Turn lifecycle with a review loop and a blocked-state detour. The transitions and owners are described immediately below.">
</picture>

In this fictional model dispatch moves Queued → Running. The worker submits
a result for Review. The reviewer accepts it or sends it back to Running.
A missing prerequisite moves Running → Blocked until that prerequisite is
met. Review alone can accept a result. The transition owners are
`runtime/turns/state.py` and `runtime/review/handler.py`.

Use Diagram Design when available for visual explanations that replace a
difficult walkthrough. Keep the editable source, accessible text equivalent
and necessary exports together. Verify transitions against code and inspect
the rendered result in the target viewer at narrow widths and in supported
themes. Verify an in-scope replacement before retiring its predecessor.

Where notation is clearer, give units, domain, a worked example and a link
to the enforcing code or check. For instance, for `r ≥ 0` integer retries
after one initial attempt, `max_attempts = 1 + r`. Two retries allow three
attempts. Check rendering and distinguish a configured bound from measured
behavior. Keep the derivation with its implementation.

## Verify the reader's path

1. Follow the affected instructions in a safe environment. Check scripts,
   examples, expected results and relevant CI configuration. Documentation
   alone grants no authority to deploy or run destructive commands.
2. Trace the decision to its implementation and a distinguishing test. Verify
   links, symbols, figures and numeric examples. Resolve contradictions with
   their owners before removing superseded copies.
3. Check that the intended reader can act without the original chat. Report
   what ran, what remains unverified and what would establish success. For a
   review-only request, return findings and proposed edits.

See [NOTICE.md](NOTICE.md) for sources, local choices and limits.
