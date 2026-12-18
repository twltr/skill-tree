---
name: engineering-practices
description: Choose or revisit a language, framework, pattern or boundary when a spec, workload or failure challenges a design. Use when one rule is scattered or one fault breaks unrelated work. Compare keeping, adapting and replacing the mechanism against the same guarantee. Test the deciding assumption and preserve the reasons.
metadata:
  short-description: "Leaf: Choose and revisit technical decisions as requirements change"
  skill-type: leaf
  skill-tree: software-engineering
---

# Engineering Practices

**Leaf skill** in the engineering domain. Loads no other skills.

**A decision holds while its assumptions hold.** Recover the reason behind
the affected choice. What changed since then? If the precedent still fits,
use it and verify the outcome. Reopen only the part the new evidence calls
into question.

**Before opening a reference**, identify the decision and the observation
that would change it. Use the [question index](#which-question-is-still-open)
only for an unresolved part. Skip the rest.

### Example 1 · The game keeps running while the menu is open

> **Old assumption** · One player owns the match clock. Opening Settings
> pauses the simulation.
>
> **New spec** · A second player can join. Opening Settings must leave
> everyone else's match running. Solo play still pauses.

| Tempting change | What it breaks | Smaller decision |
|---|---|---|
| Delete the pause call | Solo players lose their pause | The session applies the pause policy. It stops its local clock in solo mode only. |
| Add a second clock to the menu | Reconnecting players can disagree on expiry | In shared play the server owns match time and expiry. The menu displays the server's state. |

**Decisive check** · Open Settings just before expiry. The solo clock waits.
In a shared match the server ends play on time. Both players see the same
result after one reconnects. If the project has no shared time authority yet,
settle that choice before assuming a server exists.

## Principles for the decision

| Principle | Question that changes the answer |
|---|---|
| **Understand what matters** | Who relies on this outcome, under what load or failure? Weigh importance to success separately from difficulty or risk. High, medium and low can help. |
| **Establish what must remain true** | What does the contract promise, which invariant enforces it, and which nearby case must keep its old meaning? |
| **Choose the simplest sufficient mechanism** | Over its expected lifetime, which option needs fewer rules, states, dependencies, failure paths and places to edit? Include operation, migration and reversal. |
| **Invest where uncertainty matters** | Which measurement, contract or bounded experiment could change the choice or the proof? End optional research when another answer would no longer justify its cost. |
| **Verify the consequential failure** | What would defeat the purpose even when the ordinary case passes? Exercise it. Required checks survive the end of research. |
| **Preserve consequential reasoning** | Where would a future maintainer accidentally undo this? Leave the reason there and identify what would reopen the choice. |

### Change locality and fault containment

**Where would you change the rule, and what else would fail if it broke?**
When one decision is scattered or one failure spreads, compare rearranging
the existing logic with introducing a pattern. Check the next change and
a failing neighbor separately. [Choose a mechanism](references/change-locality.md)
when the boundary is unclear.

## When an existing choice stops fitting

1. **Find the changed premise.** Connect the new spec, incident, limit or
   measurement to the original decision. Separate a confirmed conflict from
   a suspicion. A newer tool alone supplies no reason to switch.
2. **Compare on equal terms.** Give the current approach its strongest local
   improvement. Compare that with a bounded replacement on the same inputs,
   failure case and quality target. Include ownership, delivery risk and exit cost.
3. **Choose the next action.** Keep or adapt within scope when the evidence
   supports it. If the requirement itself conflicts with another promise,
   surface the trade-off. Never silently weaken the promise to fit the stack.

| Consequence | Response |
|---|---|
| Local, reversible fix within the assignment | Correct it, verify the affected path and report what changed. |
| Plausible mismatch with missing evidence | Run the smallest permitted check that separates the explanations. State what remains unknown. |
| Major replacement, irreversible data change or new commitment outside the agreed scope | Pause the dependent step. Show the evidence, best alternative, migration cost and reversible trial. Ask for the specific decision needed. Continue independent work. |

For a consequential contested proposal, seek an independent challenge when
available and permitted. Ask what could make the present solution win. Report
actual findings and disagreement. A review supplies evidence, never authority
to expand the assignment.

### Example 2 · Is a different language worth the migration?

> **Field evidence** · [Discord's Read States team](https://discord.com/blog/why-discord-is-switching-from-go-to-rust)
> measured periodic latency spikes. Shrinking the cache reduced spikes but
> increased misses and hurt tail latency. They tried a Rust port of one
> small service in an environment already gaining Rust experience.
>
> **Limit** · This was one workload and runtime generation. Profile the
> deployed versions before drawing a conclusion about another service.

**Illustrative message to the owner**

> “The new latency target changes our earlier decision. Cache tuning still
> misses the target under peak load. I recommend a replay against a prototype
> of the read path. It would add a second toolchain. May I build that isolated
> prototype? The live service and stored data would stay untouched.”

## Trace the decision into code

- **At the mechanism** · Keep the reason, the misleading alternative and the
  condition that would make it safe. Preserve these during ordinary fixes.
- **At the architecture owner** · Name verified patterns, map participants to
  files and symbols, show how they interact and where the next change belongs.
  Cite the primary source for each accepted pattern. Reuse an accurate existing
  citation. Never reshape code to earn a label.
- **At the check** · Connect the guarantee to a case that could disprove it.
  When the evidence changes, update the local explanation and the affected
  architecture or operations guide. If decision records exist, link the
  [superseding decision](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions).
  Keep historical rationale distinguishable from current instructions.

## Which question is still open?

Each row is an independent starting point. A routine edit needs no survey or scoring form.

| Practical question | Start here |
|---|---|
| Who uses, pays for, operates or can veto the change? Which spec matters most? | [Stakeholders and scenarios](references/design-choices.md#whose-outcome-matters) |
| What must the design system, offline experience or accessible interaction preserve? | [Product and interaction](references/design-choices.md#which-experience-must-survive) |
| Where does this run? What limits hardware, runtime and deployment? | [Execution environment](references/runtime-and-performance.md#what-runs-where) |
| Which latency, throughput, reliability or cost limit binds? | [Workload and measurement](references/runtime-and-performance.md#which-limit-binds) |
| Can replicas meet the load? Would separate services buy isolation or independence? | [Architecture and scale](references/architecture.md#which-unit-must-scale-or-deploy) |
| Which responsibility, public interface or module should own the next change? | [Boundaries and ownership](references/architecture.md#where-should-the-boundary-go) |
| Would an Observer, factory, state machine or store make one change local? What would still fail together? | [Change locality and fault containment](references/change-locality.md#which-mechanism-buys-the-boundary) |
| Can the current language express the guarantees and run on the target? | [Language and runtime](references/stack.md#language-and-runtime) |
| Which framework, dependency or supported release fits the lifecycle? | [Framework and ecosystem](references/stack.md#framework-and-ecosystem) |
| Should we buy, adopt, extend, build or extract a domain framework? | [Capability and reuse](references/build-or-adopt.md) |
| Which values are authoritative? What needs storage, consistency or migration? | [Data and persistence](references/data.md) |
| What belongs in a call, durable job, stream or event? Which protocol fits? | [Communication](references/communication.md) |
| What happens after a timeout, retry, cancellation or partial failure? | [Delivery and recovery](references/communication.md#what-can-a-retry-repeat) |
| Who may see or change data? What crosses a trust boundary? | [Access and lifecycle](references/data.md#who-may-observe-or-change-it) |
| Which settings, secrets, builds and deployment inputs take effect? | [Configuration and delivery](references/operating-changes.md) |
| Can we diagnose a failure, restore service or reverse a migration? | [Recovery](references/operating-changes.md#what-proves-recovery) |
| How do we prove a pattern's role, dependencies and limits? | [Pattern evidence](references/pattern-evidence.md) |
| Which checks can share a build or reuse an earlier result? | [Regression evidence](references/regression-test-bundling.md) |

Verify current claims against the actual version, context and authoritative
source. Changes to protected data, exposure or security controls require
current support and advisory evidence for affected components. Hold dependent
conclusions open until verified. Analysis alone authorizes no implementation
or release. [Sources and limits](NOTICE.md)
