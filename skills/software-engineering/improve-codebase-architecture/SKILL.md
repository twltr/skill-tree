---
name: improve-codebase-architecture
description: Assess whether boundaries, names, interfaces and dependencies make a change understandable and safe to extend. Follow the affected path in review. For a requested architecture assessment, compare alternatives and prioritize evidence-backed improvements.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Improve Codebase Architecture

**Leaf skill** in Software Engineering; reached through its domain or by name.

**Who owns the decision, and can the next change stay there?** Follow one
affected entry through the real calls, state and failure behavior. Check
whether a maintainer can find the rule and safely add the next operation.

| Follow | Ask |
|---|---|
| Entry to owner | Can a second caller bypass the invariant? Do names, files and dependencies point to the same owner? |
| State to failure | Who commits, retries or rolls back? Can an unrelated consumer keep working when this one fails? |
| The example a developer would copy | Can a variant reuse the contract without editing its peers? A one-file module can make the responsibility easier to find. |

## Assess where the design is heading

> **Example · Shift booking** · An import copies the UI's overlap check.
> The next partner would copy it again. Enforce overlap at booking, let each
> channel translate its own errors and keep a read-only simulation separate.
> Check an overlap and an allowed adjacent booking through both callers.

In a bounded review, return the affected path, consequence and smallest
sound alternative, or no finding. Stop there. For a **requested architectural
assessment or planning handoff**, read the [full method](references/assessment.md).
An assessment alone grants no authority to rewrite or migrate the system.
