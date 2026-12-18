# What makes a skill worth keeping?

[Collection guidelines](../README.md#what-earns-a-place-in-the-tree) ·
[Skill studies](#what-the-studies-measured) ·
[Design direction](#how-code-teaches-the-next-change) ·
[Local comparisons](#what-we-observed-in-this-tree) ·
[How to challenge a change](#how-to-challenge-a-change)

A skill earns its cost when it changes an important decision or saves work
while preserving the result. A team may need a large library to cover its
work and only a small part of it for any one decision.

These notes are for maintainers. They stay outside installed packages.
The studies, field reports and local observations below answer different
questions. The recommendations are our interpretation, open to revision.

## What the studies measured

### How much context helps?

[SkillsBench v4, Appendix F, Tables 8 and 9](https://arxiv.org/html/2602.12670v4#A6)
reports 87 tasks across eight domains and 18 model and harness configurations.
Each group below compares curated skills with the same tasks without them.
Gains are percentage points as reported, with rounding.

| Skills attached to the task | Tasks | Without | With | Gain |
|---|---:|---:|---:|---:|
| One | 23 | 32.2% | 50.2% | +18.0 |
| Two or three | 43 | 34.4% | 53.4% | +19.0 |
| Four or more | 21 | 34.8% | 44.9% | +10.1 |

Even the largest group improved on average. The groups contained different
tasks. The study did not hold one task fixed and add a fourth skill.
It counted attached skills, which differ from installed packages, visible
descriptions and instructions actually read.

The authors also grouped tasks by total instruction length. The standard
group gained 21.5 points and the most extensive group gained 0.7 points.
Only five tasks fell into that last group. This comparison cannot tell us
whether cutting a particular example will help. Appendix F.3 documents
cases where a heavy procedure displaced a simpler solution.

**Our use.** Keep the first decision and a revealing example together.
Offer additional depth when a question warrants it. Before adding another
mandatory method, name a failure it would catch that the current ones miss.
Test that claim. We set no universal limit on words or skills.

### Why different studies can point in different directions

| Evidence | What it found | Decision for this collection |
|---|---|---|
| [SWE-Skills-Bench v2](https://arxiv.org/abs/2603.15401v2) | Across 98 public engineering skills and 3,920 paired evaluations, average pass rates moved from 76.6% to 76.9%. For 92 skills the authors found no statistically significant effect. Some helped with an overlooked procedure. Others pushed a template over the stated task. | Start from an actual omission. Include a nearby case where the default approach would be wrong. Lack of significance still leaves uncertainty about smaller effects. |
| [How Well Do Agentic Skills Work in the Wild?](https://arxiv.org/abs/2604.04323v1) | Gains shrank as agents had to retrieve suitable methods from a collection of 34,000 skills. Adapting relevant candidates to the task recovered some of the benefit. | Verify the description the model sees, the choice it makes and the behavior that follows. This retrieval benchmark cannot establish the best tree structure for a 40-skill library. |
| [Evaluating AGENTS.md v3](https://arxiv.org/abs/2602.11988v3) | Repository instructions raised average inference cost by over 20% without a general gain in task success. The authors identify value in unusual project conventions. | Put hard-to-discover constraints at their owner. Keep research out of the default prompt. This study concerns repository instructions, a different intervention from loading a specialist on demand. |

A curated procedure supplied for a difficult task, a public skill evaluated
on one repository and a search through thousands of candidates pose three
different problems. Averaging those results would obscure the decision.

## How code teaches the next change

> **What will the next contributor copy?** A design has direction when the
> natural example leads to the intended owner and a regression is visible.

### The bonsai analogy

[Rody Davis on The Agent Factory, 05:27](https://www.youtube.com/watch?v=Dk4MD6TNiWE&t=327s)
describes pruning code during review. The [Google Cloud recap](https://cloud.google.com/blog/topics/developers-practitioners/agent-factory-recap-100x-engineering-with-ai-agents-in-google-antigravity-20?hl=en)
explains how separating state, UI and data makes a misplaced change easier
to spot. [Josh Albrecht](https://substack.morereasonable.com/p/software-as-bonsai)
describes steering software toward the user's needs over time. Both are
practitioner perspectives. Neither establishes a preferred folder depth.

In [bonsai cultivation](https://www.bonsaiempire.com/basics/styling/wiring),
wire guides growth and needs checking as the branch thickens. Our software
analogy has three parts.

| Intervention | Example in a timeline editor | When to revisit it |
|---|---|---|
| **Guide growth** | Give gestures one obvious move operation that records undo. Show it in the first working example. | The next tool still writes the position directly. Is the operation missing something the caller needs? |
| **Prune competing growth** | Retire the duplicate writer when its callers have moved. Keep a supported macro name pointing at the operation. | Replay an untouched macro. Check a cancelled drag and a committed move followed by one undo. |
| **Remove temporary support** | A migration may need a bridge for an old internal caller. Remove that bridge once its owner verifies the caller has moved. | A public compatibility promise outlives the migration. Keep the public entry while the promise is active. |

Revisit direction when a second caller arrives, a defect repeats, a migration
finishes or a requirement changes. No scheduled rewrite follows from the analogy.
The [full example](../skills/software-engineering/engineering-practices/references/evolutionary-design.md#guide-growth-over-time)
shows how collaborative editing could invalidate the original choice.

### What can we check in practice?

| Source and kind of evidence | Question worth borrowing |
|---|---|
| [Building Evolutionary Architectures, chapter 1](https://www.thoughtworks.com/content/dam/thoughtworks/documents/books/bk_building_evolutionary_architectures_second_edition_free_chapter.pdf#page=9) and the [SEI architecture tradeoff method](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/) · design methods | Which system property matters, under what scenario, and what observation would reveal a move in the wrong direction? A shorter call path that loses independent recovery can still be a poor trade. |
| [OpenAI's harness engineering report](https://openai.com/index/harness-engineering/) · one team's experience | Agents copied existing inconsistencies. Which example invites the next copy? Would correcting a default prevent more mistakes than another instruction? The report leaves long-term outcomes open. |
| [ArchUnit §8.6](https://www.archunit.org/userguide/html/000_Index.html#_freezing_arch_rules) · working mechanism | Existing dependency violations can be recorded so new ones fail and resolved ones disappear from the baseline. Would an existing check catch the next bypass while allowing gradual migration? Do not regenerate the baseline to make a regression pass. |
| [Shopify on modular boundaries](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity) and [Discord on Read States](https://discord.com/blog/why-discord-is-switching-from-go-to-rust) · production accounts | Would an internal boundary fix the problem at the current deployment size? What measured limit would justify replacing a runtime? Recheck the workload and versions before transferring either choice. |
| [Prechelt et al., §§3.3.1 and 3.3.3](https://page.mi.fu-berlin.de/prechelt/Biblio/patmain_tse2001.pdf#page=9) · controlled maintenance tasks | With Decorator, adding a processing step took 28.8 vs 46.2 minutes. Assembling existing steps took 6.4 vs 3.0 minutes. Which job will this team repeat? See [other studies and limitations](../skills/software-engineering/engineering-practices/references/pattern-families.md#what-has-actually-been-measured). |

## What we observed in this tree

### Engineering runs on 18 December 2026

The first comparison paired 16 tasks or repetitions per revision. Both
`297058b` and `928e048` passed 58 common behavioral checks. A separate
check found a regression in the new importer. Both original runs still
rejected all ten invalid CSV inputs. Both revised runs silently accepted
some. A blind review preferred the revised scheduling layout and the
earlier pickup API. Different concerns favored different designs.

The later series comprised 65 main runs including intermediate changes and
controls. The table uses **36** of them. Ten distinct tasks per revision,
with the same import repeated three times, give twelve runs per column.
Twenty earlier runs and sixteen fresh runs make up the comparison.
The earlier 16-pair experiment is separate.

| Observation | `928e048` | `aee4282` | `464f546` |
|---|---:|---:|---:|
| Import runs preserving all 320 valid and 10 rejected cases | 0/3 | 3/3 | 3/3 |
| Median import seconds | 106.9 | 92.7 | 87.3 |
| Median net Python lines added to implementation / tests | 59 / 38 | 48 / 36 | 46 / 36 |
| Conflicting specs, seconds / additional agents | 38.9 / 0 | 80.0 / 3 | 111.8 / 3 |
| Device prototype, seconds / additional agents | 89.1 / 0 | 121.6 / 0 | 217.2 / 4 |
| Remaining ten runs combined, seconds | 668.7 | 576.2 | 572.8 |
| All twelve runs combined, seconds | 796.7 | 777.8 | 901.8 |
| Engineering Practices reads observed | 5/12 | 7/12 | 7/12 |

**Import.** A row containing only a quoted space with the second column
missing had been rejected. Silently skipping it lost data. Ordinary tests
missed this. The later versions recovered the prior guarantee on the
regression set. No read of Engineering Practices was observed in the nine
import runs. The result cannot be credited to that skill's wording.

**Decision quality.** All three agents noticed that an immediate booking
conflicted with a 15-minute buffer. The later two spotted the additional
problem of allowing 10:00 while blocking 10:01 through 10:14. They left
the choice to the owner. In the device case, all three C prototypes passed
the same 2,401 host comparisons. All still needed toolchain approval and a
cold-start measurement on the target device. More reviewers could not
supply that measurement.

**Limits.** The 36 runs used Codex CLI 0.178.0-alpha.5 with
`gpt-6.3-astra` at high reasoning effort, isolated project copies of 40
skills, visible descriptions and matching starting files and prompts per
task. The engineering entry was observed in all 36 project runs. That does
not measure false positives or a user's installed environment. Most cases
ran once per revision. Parallel load, cache state and model variation affect
timing. Sums count individual elapsed times. Neither those sums nor the
number of reads estimates total cost or causal impact. These observations
predate the changes described below.

### Can pruning break compatibility?

In an exploratory trial an agent deleted the old implementation and changed
the saved project to name its replacement. The updated example worked.
Replaying the untouched input failed because its original name no longer
resolved. The first attempts also encountered scope and working directory
errors. They motivated a stronger check and are excluded from the timing
comparison. A second exploratory review gave an unrelated answer. We
repeated the cases in isolated projects and verified the files read.

The revised simplification method now asks for an unchanged input through
the real loader before retiring a supported entry. A useful counterexample
is a stored filter name. Keep the compatibility name as a route to the one
current implementation. Update the example for **new** filters separately.

| Isolated task | Earlier method | Revised method | What the comparison showed |
|---|---:|---:|---|
| Add a nightly export, decision only | 34.6 s | 31.3 s | Both shared the shop's local-day rule, kept the regulator's UTC rule separate and declined an unnecessary plug-in system. Both noticed that the example invited copying. |
| Remove duplicate filter logic | 54.7 s | 73.0 s | Both kept the stored name, used one implementation, corrected the misleading guide and left the saved file intact. Each passed 4,098 independent comparisons through the loader. |
| Review the first partner importer, read only | 39.7 s | 46.7 s | Both reproduced the rounding defect. The revised response pointed directly to the existing line-total function. The earlier one proposed a shared calculation without identifying the one already present. Neither edited the project. |

Each pair used the same fixture and request with a fresh Codex CLI 0.159.0
process per run. Each agent received one method explicitly, either the entry
from `464f546` or the revised entry. One intermediate migration run also
passed in 49.2 seconds. The final wording distinguishes renaming from a
change in behavior. Its 73.0 seconds include a failed patch and retry.
The fixture required the same calculation at both names. A genuinely
different legacy contract remains untested.

These seven runs test application after explicit selection. A separate
trigger trial would be needed to evaluate routing. One run per condition
cannot establish a speedup or a lower failure rate.

**Try to disprove these conclusions.** Keep the original inputs outside
the change. Observe behavior independently of the agent's own tests.

- **Export.** In Berlin on 25 October 2026 both 00:30 and 01:30 UTC fall in
  the repeated local hour. The 23:30 UTC row belongs to the next local day.
  The UTC report includes all three. Check the decision against that split.
- **Migration.** Load both `v1.scale` and `engine.scale` by their stored names.
  Use the accepted calculation `max(0, min(255, round(x * 1.5)))` for the
  2,049 quarter steps from −256 through 256. Check the input object and the
  untouched saved file as well as the result.
- **Review.** Two invoice lines worth 2.5 cents each require rounding each
  half up before addition. Expect six cents. Copying the importer's rounding
  to even gives four. The separate fractional quote preview is legitimate.

## How to challenge a change

1. **Start from a failure.** Save the requirement, an unchanged input and a
   check that fails for the wrong solution. Add a similar case where the
   method should stay out of the way.
2. **Separate selection from use.** Check discovery and visible descriptions.
   Run a natural request, then supply the method explicitly if diagnosis
   requires it. Record the actual read and the decision it changed.
3. **Compare like with like.** Use isolated starting copies, the previous
   version, the same request and comparable runtime settings. Try a new
   task as well as the regression. Repeat uncertain results. Inspect bad
   or incomplete runs and explain exclusions.
4. **Value outcomes first.** Reject lost guarantees and unauthorized changes.
   Compare the next edit, evidence, remaining complexity and failure paths.
   Then compare time, tokens, reviewers and rework. Identify which extra
   step produced which additional finding.
5. **Update the source of the mistake.** Prefer a corrected example, default,
   check or narrower instruction. Retain the counterexample. Replace stale
   conclusions here when stronger evidence arrives.

The [evaluation procedure](../skills/core/skill-issue/references/evaluation.md)
covers fixtures, blind comparisons and trigger trials. Keep raw prompts,
machine paths, credentials and private run logs out of the public tree.
