---
name: engineering-practices
description: Choose between technical options when architecture, implementation, debugging, refactoring or review exposes a real trade-off. Compare the consequences for a concrete scenario, test the decisive assumption and preserve the reasons and verified pattern relationships. Reuse an established solution directly when it still meets the requirement.
metadata:
  short-description: "Leaf: Resolve technical trade-offs and trace the reasons"
  skill-type: leaf
  skill-tree: software-engineering
---

# Engineering Practices

**Leaf skill** in the engineering domain. Loads no other skills.

Use this when the way a system meets a requirement is open to a consequential
choice. Start with the accepted behavior, existing design and evidence. If a
routine change follows a sound precedent, keep it and check the affected result.

**Fictional example.** Should a worker restart after a crash? A temporary report
can be regenerated from retained inputs. Restart it and compare the output.
A payment request may have succeeded before contact was lost. Inspect the
provider's actual completion and deduplication guarantees. Simulate a lost
acknowledgment in isolation and check the resulting charge count. Keep the
outcome unknown until reconciled if a repeat could cause another charge.
One blanket retry policy would miss this difference.

## Principles for the decision

| Principle | Apply it to the scenario |
|---|---|
| Understand what matters | Name who depends on which outcome under what load or failure. How important is it to success? Separately, how risky is it to deliver? High, medium or low can help compare scenarios. No score is required. |
| Establish what must remain true | State the contract, the guarantee it gives callers and the invariant that enforces it. Resolve material ambiguity before committing to a dependent choice. |
| Choose the simplest sufficient mechanism | Compare existing and proposed solutions over their expected lifetime. Count distinct rules, states, dependencies, failure paths and places a maintainer must change. Include operating cost, migration and reversibility. |
| Invest where uncertainty matters | Which result could change either the choice or the proof? Inspect a contract, try a bounded experiment or measure a representative workload. Stop optional investigation when the next answer could no longer justify its cost. |
| Verify the consequential failure | Exercise the case that could defeat the purpose of the feature. A successful response proves little about a lost acknowledgment. Required checks survive the end of research. |
| Preserve consequential reasoning | Keep the local trap at the mechanism. Explain a wider relationship and its consequences at its architectural owner. Record what would reopen the decision. |

**Example.** A cache may save 20 ms while adding a second answer to “who
can still see this document?” Compare a measured query improvement with
cache invalidation and revocation tests. Keep the query if it meets the budget.
If the cache is necessary, prove revocation still works. A shorter function
can leave a larger system to operate.

Challenge the preferred approach against its strongest alternative under the
same constraints. A one-line migration can outlive a rollback. When a current
fact matters, identify the exact claim, version, context and evidence needed.
Changes to protected data, exposure or security controls require current
advisory and support evidence for the affected components. Hold dependent
conclusions open until verified.

Give the decisive reason, accepted cost, strongest rejected alternative and
remaining gaps. Analysis grants no authority to implement or release a choice.

## Tracing a decision into code

During authorized implementation, preserve consequential decisions as you go,
including those made in an ordinary fix. Keep local assumptions and reasons
beside their code. Update the existing architecture or operations explanation
when relationships or guarantees change. Link accepted sources at the claim.

Name established patterns when their defining relationships fit and cite
the primary reference for each. Map participants to files and symbols,
explain how they cooperate and show where a future change belongs. Keep
uncertainty explicit. An enum alone tells you nothing about who enforces
transitions. Never reshape code just to fit a label.

Follow the reason through the implementation to a check that could disprove
it. If later measurements overturn the assumption, revise the affected
decision and its explanation. For example, a cache justified by a slow query
may become needless after an index change. Measure the same workload before
removing it. Carry forward the latency guarantee either way.

## Go deeper only where the choice turns

| Practical question | Read when relevant |
|---|---|
| What must a new system guarantee? Which language, dependency, communication model or shared boundary fits? | [Design choices](references/design-choices.md) |
| Who controls this value or secret? What survives deployment, failure or recovery? | [Configuration, delivery and recovery](references/operating-changes.md) |
| Which patterns actually interact here? What establishes that mapping? | [Pattern evidence and worked examples](references/pattern-evidence.md) |
| Which checks can share a build or reuse earlier results? | [Regression evidence](references/regression-test-bundling.md) |

See [source influences](NOTICE.md) for the origins and limits of these practices.
