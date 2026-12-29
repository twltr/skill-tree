---
name: software-engineering
description: Use for software work in a code repository, including quick UI edits, fixes, debugging, failing tests or builds, features, refactoring, migrations, PR or diff reviews, requirements, specs, code-owned docs and closing issues or updating plans after a merge. Choose methods before acting, including when deciding whether to write a test or how to prevent a regression. Skip general programming explanations without a codebase.
metadata:
  skill-type: domain
  skill-tree: software-engineering
  short-description: "Domain: Assess the change and choose engineering methods"
---

# Software Engineering

**Domain skill** for Software Engineering. Choose methods from the work and
its consequences. Users can describe the outcome in ordinary language.

**Leave the next change easier.** A maintainer or agent starts with the
repository and may never see this conversation. Use the contract to choose
the check. Use a failure to locate a missing rule, misleading name or unsafe
assumption. When a lesson is verified, improve the smallest thing that will
prevent a repeat or make it easier to diagnose. Often an existing test, name
or local explanation is enough. Correct stale guidance instead of accumulating
exceptions. Stay within scope. This adds no separate phase, log, permanent
memory or automatic edits to instructions.

**Write less code, including tests.** For “make sure it never comes back”
or a test-first rule, read the opening decision in `marshmallow-tests`
before choosing evidence, even on Direct work. Do the same before adding
or replacing any test or retaining a questionable one. A heading
or file listing is insufficient. Never turn proof of an edit into a
permanent test. Inspect UI changes on screen. Resolve conflicting
instructions at their source as described below.

**Close each tracked outcome** even on Direct work. Identify the issue and
its acceptance criteria up front. “Stop after this package” includes its
records. After integration, read the issue again before acting. The lead
[finishes tracked work](#finish-tracked-work) within authority. Review alone
stays read-only.

**Example.** “Make this button blue.” Inspect the control and the project's
design rules. Use the existing token, render the affected states and finish.
If the token also changes every destructive action, check the consumers
before editing. A local variant may solve the request without changing the
shared contract. A new system-wide rule needs a decision and broader proof.

## Understand and assess

First establish the requested outcome, authority and stopping point. Read
local instructions, the narrowest relevant code, one caller and the applicable
contract or example where available. Respect established design systems,
naming and module boundaries. Reuse current evidence.

On every change, consider the promise, who enforces it, how the next developer
will find it and what would prove it wrong. Scale the design to the change.
For UI, check the actual component, tokens, interaction states and accessibility
rules before inventing a variant. For an API, check callers and failure behavior.
Apply these questions even when a short edit needs no additional skill.

- What could fail for whom? Check reach, severity and whether actual effects
  can be reversed. Pay particular attention to the project's defining
  scenarios, including quality under load or failure. A small edit can change one.
- Which behavior changes and which nearby case must stay different?
  When adding a variant, scope new rules to it unless the old contract also
  changes. If an existing path could be affected, compare a nearby accepted
  input and a rejected one against the original. Check the boundary the new
  rule could accidentally move. Flag any ambiguity before claiming compatibility.
- Does the reason for the current design still hold for this spec, workload
  and environment? Reopen a choice when a changed assumption could defeat
  the outcome, even if the request sounds like routine implementation.
- Which owners must act in sequence? Reassess when a fact changes the answer.
  A resumed task first needs a state check.
- Which new fact could change the decision or the check? When none is
  plausible, end optional exploration. Still verify the promised outcome.

Decide silently for routine work. Explain consequential trade-offs. No score,
questionnaire, mode command or separate classification document is needed.

| Work | Choose automatically | Action |
|---|---|---|
| **Direct** | Clear, local, low impact, easily checked | Follow the established solution. Implement and verify the actual outcome. Skip new plans and independent review unless required. Reconcile existing records. |
| **Standard** | A bounded change needs a decision, a new rule or stronger evidence | Select the relevant specialists. Use independent review for substantial features, consequential risks or requested review. |
| **Coordinated** | Dependent deliveries, shared decisions across owners, staged migration or a consequential cutover with a recovery sequence | The lead uses `road-to-glory`. Carry forward findings. A spec, large diff or interrupted session alone does not require this flow. |

### What needs planning now?

**Plan what someone will rely on next.** Scout a later idea only far enough
to identify the outcome, likely owner and blocker. Leave speculative fields,
interfaces and tasks open. Check a future constraint today if the current
choice could rule it out. A requested executable plan is
active work even when implementation is deferred. Reuse an existing plan after
checking its assumptions. Let the flow coordinate dependent handoffs.

For a consequential fork with viable alternatives or a persistent impasse
where a different design could help, use **Puppeteer** for independent plans.
If the evidence already settles the approach, challenge its failure case in
the required review instead of commissioning a second design.
This can help even on Standard work. Compare the strongest alternatives on a
shared failure case. Keep technical questions within the team. Respect the
decision council below and reuse its work. A direct probe suffices for a
settled local fact.

**Before relying on a consequential plan**, complete its required independent
review, including on Standard work. A co-author of the chosen design cannot
supply that review. Reuse an independent check that covers the decision and
revision. Keep an unmet gate visible and continue unaffected work.

## Choose the next method

These are available options. Read a selected specialist before the work it
guides. Use explicit lookup or open its sibling `<name>/SKILL.md` relative
to the installed skill root. Reuse a method already read in this context.
If unavailable, name the gap and do the checks still possible. Never claim
a missing method or skip a required gate.

<!-- catalog:start -->
| Method | When it helps |
|---|---|
| `all-or-nothing` | Carry an agreed replacement or model correction through its affected declarations, consumers, data and documentation, retiring the old implementation. Use when an authorized change supersedes an existing model, responsibility, contract or code path. |
| `domain-modeling` | Clarify concepts, relationships and lifecycles when introducing or untangling domain terms or technical roles. Choose names from folders to variables that match actual behavior and wiring. Reuse settled vocabulary for routine edits. |
| `engineering-documentation` | Maintain a repository's human quick start, agent instructions and technical guides. Verify commands and explain design or operational choices that span components or serve external users. |
| `engineering-practices` | Choose how to arrange logic, state and work to meet product guarantees. Revisit architecture, languages, frameworks or patterns when requirements, load, scattered rules or cascading failures challenge the design. Test competing options on the same scenarios. Challenge conflicting specs and major replacements before committing. |
| `engineering-review` | Independently assess a change against requirements, affected consumers, test evidence, architecture, complexity and rendered UI. Use for code and PR reviews, substantial features or consequential risk. Choose a reviewer or a council based on the distinct checks needed. |
| ↳ `improve-codebase-architecture` (via `engineering-review`) | Assess whether boundaries, names, interfaces and dependencies make a change understandable and safe to extend. Follow the affected path in review. For a requested architecture assessment, compare alternatives and prioritize evidence-backed improvements. |
| ↳ `minmax-codebase` (via `engineering-review`) | Check whether the same guarantees need fewer states, dependencies, duplicate rules or failure paths. Use during a scoped review or for deliberate simplification. Only an authorized refactor changes the code. |
| `golden-comments` | Keep the reasons for business rules, defaults, pattern relationships, configuration limits and verified failure guards beside their implementation. Use when adding or reviewing these decisions. An obvious edit needs no new comment. |
| `marshmallow-tests` | Decide whether a test should exist before writing, replacing or keeping it. Use for regression requests like “make sure this never comes back”, UI copy or layout changes that raise a test question, test-first rules, failing snapshots, suite design and pruning. Reject tests that only record an edit, protect distinct current failures and skip this method when just running existing checks. |
| `mutation-testing` | Determine whether tests catch deliberate faults in code. Use for mutation runs, configuring a mutation tool, investigating surviving mutants or comparing fault detection across suites. Ordinary test design, pruning and regression runs need no mutation experiment. |
| `road-to-glory` | Coordinate substantial engineering work when several owners, dependent changes or a staged rollout need a shared plan and verified handoffs. Use for a roadmap, an active plan or resuming delivery. Scout later items lightly and plan the work being decided now. A simple edit or an existing spec alone needs no flow. |
| `spec-driven-development` | Define, update or reconcile a lasting behavior or quality requirement and its acceptance examples before implementation. Use for new rules, missing or conflicting specs and consequential ambiguity. A fix restoring an agreed rule can use its existing contract. |
| `state-of-the-art` | Verify a current engineering claim or investigate a technical choice when external evidence could change the answer. Use a focused lookup for version support, deprecations, protocol behavior or advisories, and deeper research for contested alternatives or an explicit request. Return cited findings, applicability and remaining uncertainty. |
| `vertical-slices` | Design navigable capability, folder and module boundaries when adding features, operations or variants. Separate stable entry points and contracts from roles and implementations that grow independently, even if a module starts with one file. Trace the next change through the actual wiring. |
<!-- catalog:end -->

## Resolve overlaps

- **Behavior vs coordination.** Use `spec-driven-development` before design
  for a changed lasting promise, even a small one. A migration with unchanged
  behavior can need a plan and no new spec. Use `engineering-documentation`
  for explanations of the verified system.
- **Decision vs research.** Use `engineering-practices` for competing
  ways to arrange logic, state or work, a challenged assumption, a
  scattered rule or failures across responsibilities. Ask which guarantee
  the arrangement improves and what must stay true when parts interact.
  A new latency target may reopen a runtime choice. A renamed setting
  rarely does. Use
  `state-of-the-art` when fresh evidence could change the answer. Either
  can apply alone.
  For changes to protected data exposure, trust boundaries or security controls,
  use `state-of-the-art` for the affected security check even when the solution is prescribed.
  Reuse verified evidence still applicable to the affected version and deployment.
- **Names and structure.** Load `domain-modeling` when introducing concepts,
  roles or externally visible names. Pair it with `vertical-slices` when
  creating or moving responsibilities. Keep stable entry points and contracts
  visible. Give growing roles and variants their own directories inside the
  capability, even at one file. Trace an actual call through state and policy.
- **Reasons.** Use `golden-comments` when implementing a new business rule,
  changing a public default or preserving an invariant across a failure.
  Explain why a tempting alternative would be wrong at the point where it
  could be introduced. In particular, keep the reason for distinguishing an
  omitted option from an explicit choice. Preserve existing reasons on
  routine edits. An obvious expression needs no narration.
- **Test methods.** Use the same selection rule for suite design and pruning.
  Select `mutation-testing` for deliberate fault injection. Combine both
  methods only for a combined experiment. Running existing tests needs neither.
- **Review.** What will someone rely on now? Verify each change. For an
  isolated, reversible experiment with no adoption decision, prove the local
  claim and name the missing external evidence. Stop there unless a review
  is requested or required, the deliverable is substantial or there is a
  consequential risk in the change itself. In those cases use
  `engineering-review` to choose depth and apply both structural checks.
  A reviewer of someone else's diff may already be independent.
  Open a structural method on its own for a separate assessment or cleanup.
  A review does not authorize edits.

## When the work reveals a problem

- **Conflicting instructions** · Check the governing source and its scope.
  If a stale AGENTS.md, checklist or example demands a test for every edit,
  correct the rule in place when authorized. Preserve required checks.
  If a binding conflict remains, identify it and seek resolution before
  the disputed step. Continue independent work. Never silently override
  instructions or satisfy them with a meaningless test.
- **Confirmed local defect** · During authorized implementation, fix a clear,
  directly related defect within scope. Reproduce it, verify the correction
  and say what changed. A review or investigation stays read-only.
- **Unrelated or uncertain finding** · Report the affected path, consequence,
  evidence and uncertainty. Severity determines urgency. It grants no extra
  authority to edit, publish or file an external issue.
- **Competing specs or a major replacement** · Check the active owner,
  scope and any explicit successor first. For incompatible live promises
  or a live decision to recommend replacing a major accepted mechanism,
  the lead uses `engineering-practices` and its three-agent decision council before
  choosing. A compatible trial that preserves existing commitments needs
  no decision council. Use **Puppeteer** for permitted delegation.
  Verify the objections. Implement within existing authority. Ask before
  displacing a commitment the user has not authorized changing. Continue
  independent work. Review the resulting implementation separately as needed.

## What survives a handoff?

**Example.** A calendar showed stale appointments because it treated an empty
result as a failed request. The first change distinguishes them at the guard
and tests each outcome. The next request asks for duplicate removal.

| Input | Guarantee the next edit must preserve |
|---|---|
| `None` | The request failed. Keep the previous list exactly as it was, even if it contains duplicates. |
| `[]` | The request succeeded. Clear the old list. |
| `["b", "a", "b"]` | A successful refresh now keeps the first occurrence of each ID in order. |

Apply the new rule only to successful results. Strengthen the existing failure
example with a duplicate in the previous list. A future reader can now see why
deduplicating every return value would be a regression. The contract, local
reason and executable examples travel with the project. No handoff log is needed.

## Hand off and finish

Treat explicit cues such as `direct`, `council 9` or `deep` as preferences
for this task only. Preserve scope, project rules and required evidence. Say
why a shortcut would miss an important risk. Never require a cue to act.

Use **Puppeteer** for useful, permitted delegation. Pass each implementer,
reviewer or documenter the relevant methods, scope, contract, revision and
required evidence. A delegate returns results to the lead without restarting
coordination. For a broader design interview you may suggest `grilling` or
`grilling-with-agents`. Only a person starts either full method. Reuse an
existing decision round when it already covers the same question.

Check the affected behavior and meaningful failure, including rendered UI
when relevant. If evidence overturns an assumption, correct the affected
rule, name, implementation, test or explanation at its owner within scope.
Reuse valid checks. Report what changed, what was verified and any gap.
Remote writes and releases require their own authority.

## Finish tracked work

1. **Decide per issue.** Agent review suffices by default. Require human
   review only on explicit request. Preserve the issue's own checks and
   delivery promises. An earlier agent's note cannot turn an optional
   device test or a separate rollout into an acceptance condition.
2. **Act immediately.** Once verified work lands on `main` or `master`,
   read the provider's current state and reason. A pre-merge read is stale.
   If open, close as `completed` and read back both fields. If already
   completed, skip the write. Explicit owner approval can accept locally
   verified work before integration. Label it local and state what remains
   unpublished. A working tree on main alone proves no integration.
3. **Reconcile in the same pass.** Check off or retire matching checklist,
   plan and roadmap entries and verify them, even after automatic closure.
   Keep outstanding delivery or separate review once at its own follow-up.
   Retire the parent when its own scope is done. If a write fails, report
   the actual state and finish independent updates.
4. **Distinguish new defects.** Track a confirmed follow-on bug in a linked
   issue within authority. Reopen only for unfinished original scope. Never
   keep a ticket open for a hypothetical bug.
