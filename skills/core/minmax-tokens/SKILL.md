---
name: minmax-tokens
description: Reduce unnecessary context and tool output during file, search, Git, test, log, and web work while preserving requirements and verification. Use for tool-driven tasks; skip self-contained conversation.
metadata:
  skill-type: core
---

# MinMax Tokens

**Core skill.** Filter before large results enter context. Keep the goal,
instructions, safety constraints, contrary evidence, failures, required
verification and the detail the user requested.

> **Example 1 · A green last line**
>
> Checkout failed halfway through a long log. Cleanup succeeded. Report
> checkout's own exit code and trace with exact line numbers. Check stderr
> and missing statuses. A successful search or pipeline can hide failure.

```sh
rg -n -C 3 'FAILED|ERROR|exit code|test_checkout' run.log
```

## Choose the first read

| Work | Start here | Widen for |
|---|---|---|
| Code | Find the definition. Read a whole function or small file. | Callers, aliases, configuration and failure paths |
| Git | Check status and both diff stats. Read relevant hunks and new files. | Renames, generated changes and earlier edits |
| Tests | Run the required scope. Keep original results. Group failures by cause. | One trace per cause, severe outliers and incomplete output |
| Data | Count, compare and deduplicate locally. Return totals, exceptions and IDs. | Missing fields, duplicates, gaps and remaining pages |
| Web | Find the owner, passage, date and version. | Conflicting evidence or changes that affect the answer |

A filtered or truncated search cannot prove general absence. Recover missing
evidence or disclose the gap. If a write may have succeeded, check its receipt
and resulting state. Never repeat it to get shorter output.

## Check what filtering would hide

> **Example 2 · Missing is different from passing**
>
> Of 1,000 jobs, 999 succeeded and one lacks a status. Selecting only
> explicit failures returns nothing. This query keeps missing, null and
> unexpected values on a page with Boolean `failed` fields.

```sh
jq '{count: (.items | length), next,
     exceptions: [.items[] | select(.failed != false) | {id, failed, reason}]}' jobs.json
```

Check the schema, follow the cursor and reconcile unique IDs with the
expected set. For many exceptions, group and count before returning examples.

## Reuse evidence while it holds

| Situation | Keep in context | Recover or recheck |
|---|---|---|
| After edits | Unaffected evidence and its revision | Changed inputs, dependencies, configuration and new files |
| After context loss | Goal, authority, decisions, failures, open questions and source locations | Missing instructions and selected methods in full. Open references on demand. |
| Delegation | One question, scope, revision, sources and expected result per worker | Independent judgments and each worker's applicable instructions |

Use Puppeteer for useful independent work when available. Otherwise specify
ownership and authority directly. Leave model choice to the host and delegation
method.

**Measuring savings?** Compare correctness, omissions and rework on identical
inputs. Separate elapsed time, input, cached input and output. Cached tokens
still occupy context. Count worker usage once when known. Leave missing costs
unknown.
