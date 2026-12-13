---
name: engineering-documentation
description: "Use for spec-driven development, missing or outdated requirements, numbered Markdown specs, and repository README, architecture, SDK, operations or agent documentation. Trace accepted decisions to behavior and checks. Standalone manuals belong to writing."
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Engineering Documentation

**Leaf skill** in Software Engineering. Use directly or through its domain.

**What will the next reader need to do or decide?** Start there. Inspect the
repository instructions, working commands, relevant code, tests, contracts and
decisions. Update each fact once, where the next change will find it.

| Reader's question | Where to answer it |
|---|---|
| How do I configure, run, test, operate and deploy this? | `README.md` gives the shortest verified path and links to detailed procedures. |
| How does this feature work, why this design and what depends on it? | `docs/` explains architecture, technical features, patterns and interactions. |
| What must happen, under what conditions, and who settled it? | `specs/` holds lasting decisions, functional requirements, quality constraints and acceptance examples. |
| How should an agent work here? | `AGENTS.md` or the host's supported equivalent gives repository-specific constraints and check routes. |
| Why does this implementation need that safeguard? | Source commentary beside the decision. |
| What remains to do? | Issues and plans track work, release evidence and temporary blockers. |

Existing contracts, executable schemas, API references, decision records and
runbooks keep their authority. Link to them. Respect established paths and
identifiers. Preserve consumers when moving material in an authorized migration.

## 1. Keep a living spec per feature

Use **one numbered Markdown file per independently changeable feature or
important topic**. Start at `specs/001-<topic>.md` in a new project. Continue
the highest issued number. Keep the ID through renames and retirements. Reuse
the current file for later decisions, including decisions made in conversation.

1. **Find the owner.** Search by feature, old names, IDs and behavior before
   adding a file. A copy edit, refactor or command change with unchanged
   product behavior usually needs no spec.
2. **Backfill gaps.** For the affected scope, derive missing or incomplete
   specs from accepted decisions, existing contracts, real behavior, tests
   and examples. Trace the decisive evidence. Mark inferred behavior as
   **Observed** until confirmed. A passing test can encode an old bug.
3. **Settle the change before implementing it.** Write the user's latest
   authorized decision into the affected rule and acceptance example. Preserve
   scope, reason if known and a durable source or concise decision note.
   Distinguish current behavior from the target while they differ. Surface
   conflicts with binding constraints. Ask only about unresolved choices
   that would change the outcome.
4. **Prove the rule.** Trace the acceptance example to the cheapest reliable
   check, including the boundary or failure that could distinguish a wrong
   implementation. Name the evidence needed for external guarantees.
5. **Reconcile on completion.** Update code, tests and affected links within
   scope. Remove resolved questions and stale wording. Preserve the reason for
   consequential changes through a decision reference or history. Keep pending
   delivery in its issue. In a review-only task, report the gap and proposed edit.

When asked to draft or backfill a spec, supply the path and the actual
Markdown. In a repository with `specs/011-login.md` as the highest number,
the next recovery decision would use the path shown below.

### Copy only the lines that carry information

```md
# SPEC-012 · <feature or decision>

**Decision** — <who needs what, why, source>
**Rule** — <condition → observable result, including a meaningful exception>
**Quality** — <operating conditions, measurable limit or invariant, how checked>
**Acceptance** — <starting state → action → observable outcome> · <check>
**Observed** — <current evidence if it differs or is unconfirmed>
**Open** — <unresolved choice and consequence>
```

Keep local nonfunctional requirements with the feature. Put a shared guarantee
in one numbered topic spec and link its affected features. Split only when
decisions change independently. Give individual rules stable IDs when another
artifact actually refers to them. Keep machine-readable contracts authoritative
for their fields. Do not copy their inventories into Markdown.

### Worked example · `specs/012-recovery.md`

> # SPEC-012 · Recover an interrupted import
>
> **Decision** — Operators can resume an import after a crash. Repeating an
> accepted row would charge the customer twice (product decision D-7).
>
> **Rule** — On reopening, continue from the last committed row. Retrying
> the same import must preserve every previously committed charge exactly once.
>
> **Quality** — Across a process restart, zero duplicate or lost charges per
> import. Compare the persisted ledger with the input after recovery.
>
> **Acceptance** — Stop after committing row 2 of 3, before acknowledging
> it. Reopen and retry. The ledger contains one charge for each of the three
> row IDs. See `tests/import_recovery.py`.

This example is fictional. If the owner later requires explicit confirmation,
edit SPEC-012 in place. Require confirmation before continuing and add the
decline outcome to acceptance. Preserve the ledger invariant. Until verified,
record any automatic continuation as observed behavior. Skip the separate
proposal, design, tasks and history files unless the project needs them.

## 2. Make the README executable

Put the first successful result near the top. Follow the reader through a
clean checkout or a first integration. Check actual scripts and CI settings.

| Job | Minimum useful answer |
|---|---|
| Start | Purpose, supported prerequisites, working directory, install, build, run and recognizable success. |
| Configure | Required variables, safe examples, defaults, precedence, restart and how to verify the effective setting. Keep secrets out. |
| Test | Fast relevant test, full check, dependencies, expected result and limits of substitutes. |
| Operate | How to check health, locate logs and recover from a likely fault. Link the runbook for longer procedures. |
| Deploy | Target, prerequisites, build artifact, migration order, authorized release path, smoke check and rollback conditions. |
| Integrate an SDK | Show one runnable call, return value and actionable error. Link exact versioned types and compatibility rules. |

Include applicable jobs only. For example, a fictional service's quick start
ends with `curl -fsS http://localhost:3000/health` and the expected `ok`.
If a command changes, update its owner and exercise the documented route.
Documenting a deploy grants no authority to perform it.

Keep agent instructions short. Include local hazards and checks an agent
could otherwise miss. Point to relevant chapters by task. Verify discovery,
scope and precedence on the actual host before claiming instructions load.

## 3. Explain how the system fits together

Start `docs/` with the system boundary, principal journeys, external
participants and consequential quality constraints. For a larger system,
preserve an ordered book with a clear entry, stable anchors and a reading
path from overview to feature. Group small parts under headings.

For each major feature, follow one real input through its participants,
ownership changes, persistence, failure and recovery. Explain **why** an
important trade-off applies here, what it enables and what would break if
it changed. Link the related spec and exact implementation entrypoints.
Avoid a catalog of source files or a second set of acceptance rules.

### Example · How a fictional catalog client isolates provider changes

| Pattern and primary reference | Implementation | Relationship and reason |
|---|---|---|
| [Gateway](https://martinfowler.com/eaaCatalog/gateway.html) | `providers/catalog.py:CatalogGateway` | Converts provider responses into catalog records. A provider field rename stays here. |
| [Composition Root](https://blog.ploeh.dk/2011/07/28/CompositionRoot/) | `app.py:create_app` | Supplies that gateway to the importer so the importer can stay independent of provider setup. |

Check named patterns against actual participants and inspected primary sources.
Explain departures. Label uncertain analogies. A reference can establish the
definition without establishing the author's original motive. Link the local
rationale for detailed construction choices.

### Example · One lifecycle with a review loop

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/turn-lifecycle.dark.svg">
  <img src="assets/turn-lifecycle.svg" alt="Turn lifecycle with a review loop and a blocked-state detour. The transitions and owners are described immediately below.">
</picture>

In this fictional model dispatch moves Queued → Running. The worker submits
a result for Review. The reviewer accepts it or sends it back to Running.
A missing prerequisite moves Running → Blocked until that prerequisite is
met. Review alone can accept a result. The transition owners are
`runtime/turns/state.py` and `runtime/review/handler.py`.

Use Diagram Design when available for visual explanations that replace a
difficult walkthrough. Keep the editable source, accessible text equivalent
and necessary exports together. Verify transitions against code and inspect
the rendered result in the target viewer at narrow widths and in supported
themes. Verify an in-scope replacement before retiring its predecessor.

Where notation is clearer, give units, domain, a worked example and a link
to the enforcing code or check. For instance, for `r ≥ 0` integer retries
after one initial attempt, `max_attempts = 1 + r`. Two retries allow three
attempts. Check rendering and distinguish a configured bound from measured
behavior. Keep the derivation with its implementation.

## 4. Budget by usefulness and verify

| Review signal | Action |
|---|---|
| Overview is becoming a catalog | Start with 3–5 main journeys and 3–5 quality concerns when useful. Link the rest. |
| Routine feature spec | Aim for one screen, usually **at most 300 words**. No minimum. Remove repetition, empty headings and unrelated history first. |
| More than 500 words | Check for independent decisions, copied contracts or a misplaced operating procedure. Keep necessary exceptions, safety limits and reasoning. |
| Documentation grows faster than the product | Compare maintained words per 1,000 maintained production lines at like scope over time. Count README, explanations and specs separately. Exclude generated reference, dependencies and work logs. Investigate the cause before cutting. |

These are local review prompts. There is no universal documentation percentage
here. A reader's ability to complete a task and resolve a decision is the test.

1. Follow the README in a safe environment. Record what actually ran, which
   external steps remain unverified and what would demonstrate success.
2. Pick a change. Can another maintainer find the decision, its reason,
   implementation and a discriminating check without the original chat?
3. Check commands, links, IDs, numeric examples, figures and affected entry
   points. Resolve contradictions with their owners. Use Puppeteer if
   available for independent, bounded investigation on broad changes.
4. Apply Unslop when available to the assembled text, labels and alternatives.
   Remove obsolete copies after verifying their replacements. Report residual
   limits honestly. Keep dated verification results with the work.

See [NOTICE.md](NOTICE.md) for sources, local choices and limits.
