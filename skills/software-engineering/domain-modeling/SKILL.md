---
name: domain-modeling
description: Clarify concepts, relationships and lifecycles when introducing or untangling domain terms or technical roles. Choose names from folders to variables that match actual behavior and wiring. Reuse settled vocabulary for routine edits.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Domain Modeling

**Leaf skill** in Software Engineering; reached through its domain or by name.

Choose names that let a reader predict what a component does, which value
a rule uses and where to make a change. Check those predictions in the code.

## A worked distinction

Fictional request: "An account can invite another account."

```text
Counterexample: Can one customer organization have several people who sign in?
Answer from the brief: yes. One person can also belong to two organizations.

Resolved concepts:
Organization — the customer entity that owns the subscription.
User — a person who can authenticate.
Membership — a user's association with an organization and its role.

Consequence: inviting someone creates or updates a Membership; it does not
create another Organization. Avoid "account" where it hides this distinction.
```

Check the actual identity and billing behavior before adopting these definitions.
A precise name follows the distinction; renaming a folder cannot repair a model
that still merges the concepts.

## Establish the current language

Read the affected requirements, existing glossary/context explanation, important
decisions and representative behavior. Identify who uses each term and where its
meaning changes. A public product name, a repository name and an internal domain
concept need not be the same name.

If a term has different meanings in different contexts, name those contexts and
the mapping between them. Do not force a single global meaning where the system
contains different concepts. Distinguish established facts, intended changes and
assumptions; an existing implementation can itself contradict the requirement.

## Resolve terms through scenarios

For an overloaded or vague term, ask what it is, what identity it keeps, when it
begins and ends, what can change independently and which rules it owns. Test the
candidate definition with a normal case and a counterexample. For example:

- A reservation can expire without a physical checkout ever occurring.
- Cancelling an order is distinct from a refund being confirmed.
- A customer organization can survive a particular user's departure.

Use the brief and accessible evidence to settle clear choices. Do not ask the
user for facts available in code, records or documentation. Escalate only a real
business-policy or preference ambiguity; do not silently turn a recommendation
into a fact the user supplied.

## Name the role, then check the wiring

Follow a real call to identify the participants in a pattern. Use their
roles to name them in the project's idiom. Then work backwards. Starting
from the names alone, predict where a new variant belongs and check the
registration, caller and result. If the prediction fails, find out whether
the name misleads or the implementation has strayed from the design.
When the distinction is settled, let a caller and a counterexample demonstrate
it. A later developer should be able to tell which rule they are changing.

### Example · What would you open to add a vehicle?

A configurator resolves a vehicle type to a `CarFactory`. Construction
differs by variant. A sports car has a powertrain constraint. The standard
variant currently needs one implementation file.

```text
vehicles/
  configurator.ts             configureCar selects a registered factory
  car-factory.ts              CarFactory.create(spec) contract
  standard/
    standard-car-factory.ts   StandardCarFactory
  sports/
    sports-car-factory.ts     SportsCarFactory
    powertrain-policy.ts      allowed combinations for sports cars
```

Trace `sports` from the registration to `SportsCarFactory.create` and the
powertrain check. Verify that an invalid combination fails there. A future
commercial variant belongs in `commercial/` beside the others. Register it
once. Neither the common contract nor the standard implementation needs
a branch for commercial vehicles.

If selection and lookup already constitute a separate responsibility,
`CarFactoryRegistry` describes that owner. A small registration table in
the configurator can suffice. A base class earns its name by enforcing a
shared construction sequence. A common interface alone needs no base class.

| Where | What the name should tell a reader |
|---|---|
| Folder, module and file | `invitations/expiry.ts` locates the expiry rule. Use the surrounding context to keep local names short. |
| Method and event | `acceptInvitation` can fail if the invitation has expired. Emit `InvitationAccepted` only after successful acceptance. |
| Parameter, variable and field | `inviterId` and `inviteeId` keep the two people distinct at the call site. |
| Configuration and defaults | `INVITATION_TTL_HOURS` sets a duration. Check that omission uses `DEFAULT_INVITATION_TTL_HOURS`, that zero follows its own validation rule and that the consumer converts hours correctly. |

Replace vague names like `Manager` or `Helper` when they hide distinct jobs.
Check consumers, stored forms and migration cost before proposing a public
rename. Preserve established contracts when the benefit is only cosmetic.

## Record the resolved model at its owner

Update the existing glossary or capability explanation as meanings settle. Keep
one owner for each definition; link from consumers. A compact glossary is useful
when the project lacks a suitable owner and the terms merit it, but GLOSSARY.md,
CONTEXT.md and a new documentation tree are not mandatory conventions.

Keep settled domain terms and lifecycle rules with the owning feature spec
when applicable. Fill gaps from accepted decisions and existing evidence.
Distinguish observations and open questions. Link authoritative contracts
and flag conflicts before treating observed behavior as a domain rule.

A useful definition states the concept and its distinctions in a few sentences.
Record misleading synonyms where they prevent a recurring mistake. Keep ordinary
language/runtime vocabulary out of a domain glossary. Implementation plans, research
notes and session history belong elsewhere.

Record a lasting design decision when a real trade-off would otherwise be lost,
especially if reversing it is costly or the reason is surprising. Reuse the
repository's decision owner; an ADR can be short and is not required for every name.
Decisions do not disappear when their temporary plan is deleted.

## Hand off the model without duplicating architecture rules

When the clarified model changes ownership or module structure, report the
concepts, relationships, lifecycle rules and invariants to the lead instead of
restructuring here. Structure follows from them; do not impose a folder per
noun. Return the resolved model to whoever loaded this method.

When a technology or protocol decision is genuinely unresolved, report its
constraints to the lead. Naming alone does not require a fresh stack comparison.
When an agent discussion is already under way, report domain questions to its
lead rather than starting a human interview.

If **Puppeteer** is available for a large existing system, use bounded scouts to
compare meanings and behavior across contexts. Return exact evidence and conflicts;
the lead owns the reconciled model. When a model correction is authorized, name
the affected declarations and consumers it must reach and report them to the
lead. A model review alone does not authorize migration.

Use delegation only for a distinct needed contribution. Without it, continue the
bounded domain analysis and state any resulting limit. Avoid recursive skill
calls. Deliver settled vocabulary, relations, naming choices, unresolved
business questions and affected owners. Check the normal case and counterexample
again against the resulting model.

Source attribution is recorded in [NOTICE.md](NOTICE.md).
