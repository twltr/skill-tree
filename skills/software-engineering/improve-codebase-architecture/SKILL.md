---
name: improve-codebase-architecture
description: Assess whether boundaries, names, interfaces and dependencies make a change understandable and safe to extend. Follow the affected path in review. For a requested architecture assessment, compare alternatives and prioritize evidence-backed improvements.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Improve Codebase Architecture

**Leaf skill** in Software Engineering; reached through its domain or by name.

Reassess an existing system deliberately, from broad choices to local structure.
Produce a grounded recommendation and executable planning handoff. An assessment
does not by itself authorize a rewrite, language migration or product implementation.

**Bounded review.** When assigned a change for independent assessment,
trace one affected entry through its ownership, dependencies and failure
behavior. Can the next variant use the same contract without modifying its
peers? Can the next operation be found without searching a catch-all file?
Check actual dependencies. A single file in a meaningful module is fine.
Look at the example a developer would copy. Would repeating this change
spread a rule or bypass its owner? Compare the smallest sound alternative.
Return only evidence, consequences and any concrete correction, then stop.
The broader investigation, delegation and planning below require a separate request.

## Assess where the design is heading

Compare the intended direction with what recent changes actually made easy.
Look at a second caller, a repeated workaround or a completed migration.
Use the spec, decision history and real dependencies to distinguish drift
from a legitimate exception. If history is missing, label the trend a hypothesis.

> **Example · A growing scheduling backend**
>
> Both the dispatch UI and a nightly import now check shift overlaps.
> The integration guide tells new partners to copy the import script.
> A third caller would copy the overlap check again.

| Question | Assessment |
|---|---|
| What should get easier? | Add an input channel without reimplementing overlap rules. Keep parsing and error reporting local to each channel. |
| Which change would steer growth? | Let the booking operation enforce overlap and show it in the guide. Another script or a new runtime would leave the repeated decision in place. |
| What would prove progress? | Trace a proposed partner request to `schedule/booking`. A change to the overlap rule should have one owner. Verify that every channel rejects a conflicting booking and accepts adjacent shifts where the spec permits them. |
| What would change the advice? | A simulation may intentionally show conflicts without booking anything. If it needs a read-only query, forcing it through the write path would be a defect. |

Recommend the first useful correction, its owner and the evidence to revisit
when the next caller arrives. Broader changes need evidence of their own.

## 1. Establish the assessment boundary

Read the user's concerns, intended capabilities, relevant history, existing decisions
and actual operating constraints. Inspect the dirty working tree and preserve
unrelated work. Identify whether the scope is a whole system, one repository or
a bounded capability. Include maintenance by people and agents, not just runtime
performance. Start with observed friction and the parts that are changing.

## 2. Investigate from broad to fine

Three lenses recur: current research with language, framework, dependency,
architecture and protocol comparisons; names, relationships and lifecycle
distinctions; and ownership, boundaries, interfaces, file/module placement and
shared machinery: capability-neutral mechanics, such as a persistence skeleton or
handler factory, that carry no capability-specific logic. Apply only the lens
needed at each level; the three are not
three competing owners of the same decision.

Examine in this order, adjusting to the task:

1. Purpose, constraints, language/runtime and long-term human maintenance.
2. System shape, deployment, data ownership, consistency and communication.
3. Domain meanings, identities, lifecycles and names.
4. Capability/public-interface boundaries, error contracts and dependencies.
5. Shared mechanisms, module construction, files and local explanation.

If **Puppeteer** is available, delegate independent investigations before loading
all source into the main context. Give each scout an evidence question and return
shape, not a license to refactor. Settle shared assumptions before detailed designs.
When competing consequential options need challenge, ask the lead for a
council: a challenge between agents. Its questions stay between agents; return decisions,
reasons and unresolved prerequisites without asking the user or relaying council
questions. A human interview is a separate step the user chooses, not a mode of
this council. Preserve unresolved prerequisites instead of guessing or
letting discussion loop indefinitely.

When a consequential interface admits genuinely different designs, compare a few
under the same requirements: caller knowledge, ownership, failure behavior, change
locality and testability. Scale the agents and variants to the available runtime.
Do not force a fixed number of providers or rename the project to an imported vocabulary.

Without a supporting skill, perform the necessary bounded analysis directly and
identify material limitations. Do not claim absent tools or independent agents.

## 3. Turn evidence into prioritized recommendations

For each material candidate, show:

- Observed behavior or friction, with exact source/operating evidence.
- The proposed change and the improvement it would make possible.
- A credible alternative, including keeping the current construction.
- Costs: migration, compatibility, dependencies, operations and learning.
- Behavior and evidence that must survive; remaining uncertainty.
- Priority and dependency on other decisions or work.

Use diagrams when they clarify ownership or behavior; a report does not require
HTML, a CDN or opening a foreground browser. Use the repository's ignored scratch directory for disposable research.
Compare the whole system's complexity: the state, error surface, duplication,
search and operational machinery its capability needs. Preserve the behavioral
oracle; this does not start a refactoring. Evaluate whether the important
models, reasons and invariants are understandable beside their mechanisms.

## 4. Hand off accepted work

Recommend a course with reasons. The user's request and existing authority decide
whether it is accepted for implementation; a council score does not. Pass agreed
outcomes, decisions, reasons, rejected alternatives, sources, dependencies and
verification to the planning owner. If a plan is already active, update it
instead of restarting the workflow. Keep later work coarse until its
prerequisites settle. Local work uses roadmap and plans; remote work adds
meaningful issues, PRs and traceable review. Do not create one ticket per
opinion or file.

If implementation was authorized, continue in the active plan. Carry an agreed
replacement through all its affected consumers. Preserve needed tests and
temporary migration evidence until the replacement proves the same intended
capability; retire old owners in the authorized lifecycle. Do not introduce permanent coexistence merely to avoid
finishing the migration.

Return the assessment, recommendation, actual planning artifacts and open gates.
This skill does not apply itself during ordinary development; its native metadata
keeps direct selection explicit. A targeted request for architecture reassessment
opens the full method. A bounded review uses only the scope described above.

Source influences are recorded in [NOTICE.md](NOTICE.md).
