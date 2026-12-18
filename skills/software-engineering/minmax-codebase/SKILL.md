---
name: minmax-codebase
description: "Check whether the same guarantees need fewer states, dependencies, duplicate rules or failure paths. Use during a scoped review or for deliberate simplification. Only an authorized refactor changes the code."
disable-model-invocation: true
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# MinMax Codebase

**Leaf skill** in Software Engineering; reached through its domain or by name.

**Which part can disappear while every required behavior stays intact?**
Compare the proposed construction with reusing the present owner. Count
states, fallbacks, operational steps, dependencies and failure paths.
For equally clear solutions with the same guarantees, prefer less code.

| Trace the change | Check before recommending a cut |
|---|---|
| A new service wraps one call | Does it own a real boundary, failure policy or lifecycle? What would calling the existing operation lose? |
| Two paths decide the same rule | Compare accepted and rejected inputs. Keep distinct transport errors and retries local. |
| A registration looks unused | Check persisted names, external consumers and the actual loader. Replay an untouched original input. |

In a bounded review, give the specific cost, smaller alternative and proof
needed to keep the guarantee, or return no finding. Stop there. A request
to assess a change grants no authority to refactor it.

## Prune what the next change would copy

> **Example · Saved filters** · Both names resolve to identical behavior.
> Keep the old name pointing to the one implementation. Update the example
> new callers copy. If the names promise different behavior, preserve the
> translation. Renaming the stored example would hide a broken loader.

For **deliberate simplification, deletion or migration**, read the
[full method](references/simplification.md) before proposing a plan or
changing code. Only an explicit human request for the improvement authorizes
structural changes. Analysis ends with a proposal. Check that authority covers
each migration, deletion and workboard update. Preserve unrelated work and
carry the agreed change through its consumers.
