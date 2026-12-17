---
name: minmax-tokens
description: Reduce unnecessary context and tool output during file, search, Git, test, log, and web work while preserving requirements and verification. Use for tool-driven tasks; skip self-contained conversation.
metadata:
  skill-type: core
---

# MinMax Tokens

**Core skill.** Filter large results before they enter the conversation.
Preserve requirements, safety constraints, contrary evidence, unresolved
failures and final checks. Give the user the depth they requested.

**Example.** A checkout test fails midway through a long CI log.
Search the saved output first.

```sh
rg -n -C 4 'test_checkout|FAILED|ERROR|exit code' run.log
```

If pytest exited 1 and cleanup exited 0, report **pytest failed**. Cite the
matching line for each failure and status. Exclude neighboring context from
the citation. A search exit code says nothing about test success. Check the
original run for a missing status or report it as unknown.

## Choose the first read

Estimate how much the next call will return. Use known IDs, paths and
line ranges. Read small files or whole functions directly when they fit.

| Task | First step | What to check next |
|---|---|---|
| Locate a definition | Search likely paths with `rg -n 'def settle' src` | Aliases, callers or configuration could change the answer. |
| Inspect a large response | Select relevant fields as in the example below. | Check for missing fields, pagination and cases the filter excludes. |
| Review a change | Use `git status --short`, then `git diff --stat` and `git diff --cached --stat` | Always read the relevant hunks and untracked files. Separate pre-existing edits. |
| Check a versioned claim | Find the owning source and relevant passage. Retain the version or date and uncertainty. | Reopen the source if versions change or evidence conflicts. |

For a saved response with an `items` array and Boolean `failed` fields,
filter locally before returning any rows.

```sh
jq '.items[] | select(.failed == true) | {id, reason}' jobs.json
```

Limit large outputs at the source. Compare, count or deduplicate there first.
Keep the original accessible for follow-up. A summary after a raw dump cannot
recover the context already spent.

## Protect the evidence

| Situation | Keep | Avoid |
|---|---|---|
| Test suite | Required scope, actual exit code, stderr, failing IDs and a trace for each distinct cause | Running fewer required tests just to shorten the output |
| Large log | Failure blocks with nearby context and a path to the original | Relying on the first or last lines, or masking the process status in a pipeline |
| Truncated result | The known scope, relevant omissions and a way to fetch them | Treating a limited search as proof of absence |
| A write may have succeeded | The original receipt, logs and resulting state | Repeating a side effect to recreate missing output |

If the excerpt cannot support the claim, retrieve the missing evidence.
Disclose unresolved gaps. An empty search covers only the paths
and inputs actually examined.

## Reuse work while it remains valid

- **Changed inputs.** Recheck affected findings after edits, new files,
  dependency or configuration changes. A passing run predating a relevant
  change is stale. Reuse unrelated evidence.
- **Instructions.** Read required methods in full. Reuse an unchanged method
  already available in this context. Open optional references only when their
  conditions apply. After context loss, recover the instructions you need.
- **Handoffs.** When rereading would be costly, record the decision, source
  location, revision and open question. Send a focused brief to each worker.
  A separate agent may need its own copy of the instructions.
- **Delegation.** Use a local operation to count, filter or compare records.
  For independent investigations, use `puppeteer` when available. Otherwise
  define the question, ownership, authority and expected evidence directly.
  Assess total work across agents, including repeated reads and handoffs.
  A cheaper call alone proves no overall saving. Leave model selection to
  the delegation method and client settings.
