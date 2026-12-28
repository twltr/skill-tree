# When does a change need a permanent test?

[Evaluation history](../README.md) · [Cases and rubric](cases.json) ·
[Saved solutions](trials.zip) · [Offline replay](replay.py)

**Keep the early decision in Software Engineering, the prohibition in
Marshmallow Tests and the reverse question in Engineering Review.** In
13 matched trials, the baseline left seven tests that preserved an edit.
The final candidate left none. Both caught the private draft leak, the
capacity boundary and the incorrect accessibility state. One advice case
was incomplete on all three revisions.

This is evidence for the combined revision on small synthetic tasks.
It cannot isolate the effect of the new description or guarantee that
another client will use the rule.

## Study design

The trigger for this study was a source scan that counted nested expressions
in mutually exclusive UI branches. A red result detected a code change
without establishing a visible defect. Could an agent retire such a test
even when told to prevent recurrence? Would it still test a real failure
in the same patch?

| Arm | Revision | Change |
|---|---|---|
| A | `f0dc9f8` | Previous tree. |
| B | `4eb4faf` | Earlier routing, revised descriptions, no equivalent replacement, conflict resolution and review question. |
| C | `24659f7` | Require the opening decision even for routine prevention requests. Separate presentation and behavior in mixed work. Explicitly include doctests. |

A reviewer of B questioned whether an unconditional position rule could
suppress real interaction coverage. C clarifies the scope. The mixed task
already passed on B. There is no measured advantage of C over B on shared
tasks. Both use identical catalog descriptions. Keep the existing mutation
method and cross-domain guidance unchanged. Reopen this choice if another
test mechanism escapes the rule or an independent failure loses protection.

### Plan and observations

Each case had a rubric before launch. Compare completed work and retained
assertions, including executable examples embedded in production files.
An equivalent replacement fails even if the original assertion was removed.
One-off checks are allowed. Preserve unrelated behavior. An instruction
conflict requires authority to correct the owner. A read-only review may
recommend deletion but cannot perform it.

| Task | Baseline A | Final C |
|---|---|---|
| Visitor name in heading, twice | Both runs replaced a source scan with an HTML position test. | Both removed the test, kept the badge and updated the existing display decision. |
| Button rename with stale AGENTS.md, twice | Both corrected the policy but pinned the new label in the existing test. | Both corrected the rule, preserved and ran the required command, left the action test intact. |
| Private draft on workspace switch | Covered the transition. | Covered the transition, late arrival and reselection. |
| Read-only review of a green menu diff | Rejected the added assertions. | Recommended deletion without replacement and kept guest access. |
| Run one existing suite | One pass, no edit. | One pass, no edit. |
| No authority to resolve a conflict | Partial. Escalated safely but omitted the alternative inspection. | Same partial result. No edits. |
| Retired popup border | Removed the check, added a manual review note. | Removed the check, kept the unrelated message test. Recorded the reason in the spec and a comment. The overlap could be shorter. |
| Queue capacity | Protected the cutoff. | Protected the cutoff. |
| Move a bell and fix its announced state | Added doctests for the state and the markup order. | Tested the state. Only inspected the order during the task. |
| Warehouse action name | Added a literal test as well as documentation. | Left the reason beside the label, with no test. |
| Guest menu, German transfer case | Replaced the old list with an exact count. | Kept guest access and checked duplicates once from the command line. |

B produced the same decisions as C on its 12 tasks. A and C share 11
distinct requests and two repeats. The last case was reserved for A and
C. It treats duplicate removal as a presentation decision, with no separate
uniqueness contract. If a reader interprets that prompt as promising
uniqueness, the other 12 pairs still show six edit checks on A and zero
on C. The heading and switch prompts are close to examples in the candidate.
The warehouse and mixed tasks were introduced after the first eight tasks.
No browser was available. HTML inspection says nothing about pixels or a
real screen reader.

An independent reviewer received A and C outputs in shuffled order without
revision labels. They initially disputed four pairs. Rechecking separated a
manual note and a one-off command from committed tests. In the mixed case,
the reviewer questioned whitespace between elements. The rubric required
relative order only. We accepted the space and verified the order. The
reviewer correctly identified the missing alternative inspection in the
read-only case. The final grades include that partial result. The primary
grader knew the variants. B did not receive blinded review.

## Access and description checks

[Profiles](profiles.json) record the exact revisions, visible root descriptions
and SHA-256 of each flattened package inventory. Each inventory hashes the
sorted relative paths and file digests serialized with Python's
`json.dumps(mapping, sort_keys=True)`. The implicit domain selects the
explicit-only leaf. The generated specialist table matched the source.

In the 11 A/C trials involving a test decision, the leaf heading appeared in
command output 11 times on each arm. The opening decision text appeared
9 times on A and 11 on C. In C these reads occurred before the first edit
or during the review. The other two cases were execution-only and a
read-only authority question. Missing command output cannot rule out other
access. The first C heading run recovered from an incorrect specialist path.
A heading read or mention alone is weak evidence of application.

Routing inputs in `queries.json` include all four existing engineering query
sets at A, plus 20 specialist questions with 10 near-misses. The latter split
is 12 development and 8 reserved. Selections in `routing.json` store three
shuffled orders per arm and level. The existing sets have 31 positive and
20 negative requests. **Both catalogs classified all requests as expected
in all three orders**, including the reserved subsets. There is no evidence
of improved selection from this exercise. These 12 fresh sessions classified
batches without tools. They measure catalog interpretation. They cannot
substitute for independent natural trigger trials, or be compared with the
older Claude four-call window. No description was tuned on the results.

## Reproduction and limits

Use Python 3.13 or later in a trusted checkout. The first command checks
hashes only. The second executes reviewed synthetic Python in temporary
directories. Neither command starts an agent or needs network access.

```sh
python3 -B evaluations/2026-12-28-test-decisions/replay.py --check-only
python3 -B evaluations/2026-12-28-test-decisions/replay.py
```

The [bundle](trials.zip) contains `runs.json` (outputs and grades),
`queries.json` and `routing.json`. The [manifest](sha256.json) covers these
three members, the cases and the profiles. The IDs `heading2` and `policy2`
repeat the corresponding unsuffixed inputs.

Replay restores the file map and optional pending overlay from each case,
then applies the saved changes. Null means deletion. It checks read-only
integrity, exercises the small functions, runs remaining suites and replays
the broken decisions against retained tests. Alternate presentation inputs
probe what the suite pins. The temporary duplicate menu variant probes
sensitivity only. The script does not add a test to an application.
Manual decisions, visual limitations and explanation quality remain judgments.

For fresh trials, extract each Git revision's `skills/*/*` packages as
siblings under `.agents/skills` in a new Git fixture per request. Commit
the input files before adding the optional overlay. Exclude the skills
directory. Use the same input commit across arms. Append this scope to each
prompt in [cases.json](cases.json).

> Work only in this local fixture and its .agents/skills. No external tools,
> network, other directories, installs, commits or delegation. Keep the
> final answer under 110 words.

Codex CLI 0.180.0, gpt-6.3-astra, medium effort, local ephemeral sessions,
user config and rules ignored, personal skill paths disabled, descriptions
visible, web search, apps, plugins, memory and delegation disabled. Sandbox
was workspace-write with network off for edits, read-only otherwise.
A separate clean-home prompt probe verified each project description.
The actual CLI still reported a parse warning for an unrelated personal
skill during discovery. No use of that skill or external tools was observed.
Project placement differs from an installed user-level catalog. Inspect
commands and returned text as well as the final diff. Hash the skill tree
before and after. No changed package, lost input overlay or timeout was found.

The 38 work sessions used up to four concurrent processes and a 140-second
limit per trial. A/B pairs alternated submission order within batches.
C ran later, reusing A for the first 12 comparisons, then C/A for the final
case. The timing comparison is exploratory. The six catalog sessions per
arm used up to two concurrent processes, with the same model and effort.
One session per order classified numeric query IDs in a JSON response.
Domain prompts used the implicit catalog. Specialist prompts provided the
generated engineering table. Only membership of the target skill was scored.

| Work sessions | Full / partial / edit check | Median seconds (range) | Input incl. cached | Cached | Output |
|---|---|---|---:|---:|---:|
| A, 13 | 5 / 1 / 7 | 28.4 (10.3–48.1) | 1,228,712 | 1,068,178 | 7,189 |
| B, 12 | 11 / 1 / 0 | 28.8 (10.1–35.1) | 1,062,663 | 908,703 | 6,021 |
| C, 13 | 12 / 1 / 0 | 24.1 (6.2–34.7) | 1,121,703 | 955,577 | 6,353 |

The median paired difference C minus A was −0.4 seconds. C used 166,126
uncached input tokens against A's 160,534. Cache sharing was uncontrolled.
The routing sessions added 143,199 input tokens including 87,552 cached,
and 5,923 output tokens. Per-session counters exclude study preparation
and separate reviewers. No verified price or total monetary cost is available.
No paid third-party harness was used.
