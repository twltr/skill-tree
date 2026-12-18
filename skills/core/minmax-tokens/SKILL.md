---
name: minmax-tokens
description: Reduce unnecessary context and tool output during file, search, Git, test, log, and web work while preserving requirements and verification. Use for tool-driven tasks; skip self-contained conversation.
metadata:
  skill-type: core
---

# MinMax Tokens

**Core skill.** Spend context on the decision and the evidence it needs.
Filter before returning large tool output. Preserve instructions, safety,
contrary evidence, failures, verification and the user's requested detail.

> **Example 1 · A green last line**
>
> A 40,000-line log ends with “cleanup succeeded”. Checkout failed halfway
> through. Return the failing job, its own exit code and its first relevant
> trace. Cite exact lines. Report any job whose status is still unknown.

```sh
rg -n -C 3 'FAILED|ERROR|exit code|test_checkout' run.log
```

The search status describes the search. Check the original process result
and stderr. A pipeline or successful cleanup can hide a failure.

## Choose the smallest reliable read

| Work | Start here | Widen when |
|---|---|---|
| Code | Find the definition in likely paths. Read a small file or whole function directly. | A caller, alias, configuration or failure path can change the answer. |
| Git | Inspect status, staged and unstaged stats. Read the relevant hunks and new files. | Renames, generated churn or earlier edits obscure ownership. |
| Tests and logs | Run the required scope. Keep original output accessible. Group repeated failures by cause. | Status is missing, a trace is cut off or different failures share a label. |
| API or table | Count and validate fields locally. Return exceptions, totals and stable IDs. | A cursor remains, a value is missing or filtering could hide a counterexample. |
| Web | Find the owner, relevant passage, version and date. | Sources disagree or a more recent change would matter. |

An empty or truncated search establishes only what the inspected inputs
show. Recover missing evidence before claiming absence. Disclose any gaps
that remain.

## Reduce data before it enters the conversation

> **Example 2 · Missing is different from passing**
>
> A response contains 999 successful jobs and one job without a status.
> Filtering only for explicit failures would return nothing. Keep the
> unknown record and check whether another page exists.

For a saved page with an `items` array, Boolean `failed` fields and a
`next` cursor, inspect the shape first. This example keeps missing, null
and unexpected values alongside failures.

```sh
jq '{count: (.items | length), next,
     exceptions: [.items[] | select(.failed != false) | {id, failed, reason}]}' jobs.json
```

For many exceptions, group and count locally, then inspect one trace per
cause and any severe outlier. Check totals against the full scope. Keep a
way to recover the originals. Never replay a write to recover missing output.
Check its receipt and the resulting state.

## Reuse evidence while it holds

| Situation | Keep | Retrieve again |
|---|---|---|
| Repeated investigation | A short working set of the decision, revision, source locations, known failures and open questions | Changed inputs, disputed facts and omitted evidence that could reverse the conclusion |
| After edits | Checks unaffected by the change | Invalidated paths, tests and dependencies, including new files and configuration |
| After context loss | Current goal, authority, constraints and next decisive check | Governing instructions and required methods in full when unavailable. Open optional references only when needed. |
| Delegation | One question, scope, revision, evidence locations and requested result per worker | Independent judgments where needed. Each worker needs its own applicable instructions. |

Use local code for counting, comparison and deduplication. Use Puppeteer
for useful independent investigation when available. Otherwise define
ownership and authority directly. Leave model choice to the host and the
delegation method.

**Measure the whole job when evaluating savings.** Separate elapsed time,
input, cached input and output. Check whether worker usage is already included
before adding it. A cache hit still occupies context. Mark unavailable costs
unknown. Compare correctness, missed exceptions and rework on the same inputs.
Shorter output alone cannot establish equal quality or lower total cost.
