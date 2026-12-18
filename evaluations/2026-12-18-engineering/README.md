# Engineering methods and their cost

[Evaluation history](../README.md) · [Study map](#study-map) ·
[Offline replay](#replay-saved-results) · [Results](#engineering-runs-on-18-december-2026) ·
[Pruning experiment](#can-pruning-break-compatibility)

**17–18 December 2026.** Can a small fix stay small while a changed contract
gets enough scrutiny? Can the next contributor make a safe change without
having seen the original conversation?

## What we kept and what we retired

| Keep | Change or retire | Evidence that could reopen the choice |
|---|---|---|
| A single engineering entry with visible selection cues | Retire the assumption that a listed name means the model saw its description. Keep the delivery flow conditional. | Recheck when a client changes what it exposes, or a small change starts a large workflow. |
| Separate methods for specifying behavior, selecting tests and testing the tests | Cut assertions that exercise the same safe values while missing the boundary. Keep an independent check against old inputs. | A surviving meaningful mutation, missed contract or hard-to-diagnose failure. |
| Design direction, clear module ownership and examples worth copying | Retire duplicate decisions after checking every supported path. Preserve old entry points that still carry a promise. | A new variant must duplicate policy, or preserving compatibility requires different behavior. |
| Independent challenge for conflicting commitments | Additional reviewers need a distinct question they can answer. A target measurement can remain the only missing evidence. | Repeated high-cost reviews with no additional finding, or a consequential failure missed by the lighter path. |

## Study map

Each archive includes the cases, evidence and checks for its own round.
The letters A, B and C are local to a comparison. The HTML reports are
historical snapshots in German. Download this folder together and open
[Engineering-Endbewertung.html](Engineering-Endbewertung.html) locally to
browse the final comparison and related reports. The later direction
experiment is recorded separately below.

| Question | Inputs and results | Setup and interpretation |
|---|---|---|
| Does the suite catch an off-by-one error? | [Shipping checks](test-selection.zip) | At the testing split, `b697285`. Compare the original suite with one covering 3,500 cents exactly. The strict comparison survived the original. Both accept the integer-equivalent control. |
| What did the agent actually read? | [Routing audit](routing-audit.zip) | `3180109`, 39 skills. 110 isolated runs across 22 cases, plus a separate five-turn continuation. 71 graded outputs and 21 mutation probes. Read signals do not establish compliance. The public extract excludes personal usage history. |
| How do the old and revised trees compare? | [16 pairs](Skill-Tree-Vergleich.zip) · [Report](Skill-Tree-Vergleich.html) | `297058b` versus `928e048`. Same inputs, local fixtures, result checks and handoff cases. |
| Does the result transfer to nearby cases? | [Field tests](Engineering-Feldtest.zip) · [Report](Engineering-Skills.html) | Same pair. 20 stored solutions include four previously measured imports. Only 16 are additional. |
| Can we improve contract handling and decision quality? | [Six rounds](Engineering-Pruefungen.zip) · [Report](Engineering-Praxis.html#test) | 49 main runs including controls and intermediate designs. Baseline `928e048`. Last candidate `aee4282`. |
| Does the expanded design guidance pay for itself? | [Final comparison](Engineering-Endpruefung.zip) · [Report](Engineering-Endbewertung.html#test) | 16 fresh runs plus 20 reused outputs. Three revisions through `464f546`. The table below counts the 36 comparable outcomes once. |
| Can we simplify without breaking old projects? | [Direction trials](Entwurfsrichtung-Pruefungen.zip) | Seven explicit-method runs, including one intermediate revision. Compare `464f546` with the three entry files at `7dc3945`. |

[Routing](Engineering-Routing.html) and [module boundaries](Modulgrenzen.html)
are explanatory examples. They add no observations to the comparisons.

### Settings and reconstruction

- The shipping bundle also includes an optional Codex loader probe for
  the historical 14-skill engineering tree at `b697285`. It expects a
  disposable checkout at that revision with `.tmp/test-skills-split/`
  present. It is separate from the offline checks and current inventory.
- The initial audit used `gpt-6.3-astra` at xhigh effort, personal skills
  and five conditions. The archive's README describes what each arm saw.
  Single-session turns are correlated and have a separate record.
- Paired tree and field comparisons used Codex CLI 0.178.0-alpha.5,
  `gpt-6.3-astra` at high effort, project-scoped copies, visible descriptions,
  same-named personal skills disabled, user config ignored, memory off and
  delegation available to depth one with up to three threads. The later
  reservation comparisons allowed four. Per-run metadata and preflight
  records take precedence over this summary.
- The direction trials used Codex CLI 0.159.0 with high effort, user config
  ignored, memory and delegation off. Model selection used the client's
  default. The precise model was not pinned. The two decision tasks were
  read-only. Only the cleanup fixture allowed edits.
- The first two candidates in the six rounds were uncommitted trees.
  [Draft 1](variants/01-Entwurf.patch) and [draft 2](variants/02-Gegenprobe.patch)
  are independent patches against `b590cdf`. The remaining rounds correspond
  to `b590cdf`, `853f98f`, `aee4282` and `aee4282` respectively.
  The [intermediate cleanup](variants/cleanup-corrected.patch) is a patch
  against `7dc3945`. Apply each to its own disposable copy of the named
  base. The first two reconstructed Git trees must match the revisions in
  the respective `evidence/profiles.json`. Check the cleanup entry's SHA-256
  against the `corrected` record in `observations.json`.

## Replay saved results

From the repository root, verify the artifacts without running archived code.

```sh
python3 -B evaluations/2026-12-18-engineering/replay.py --check-only
```

For the complete replay, use a trusted checkout. This runs archived Python,
JavaScript and C fixture code in temporary directories. The reference
environment was macOS, Python 3.13, Node.js 25, local timezone data and a
C compiler available as `cc`. The device check builds a macOS dynamic library.
The following commands require no credentials, model requests or network.

```sh
python3 -B evaluations/2026-12-18-engineering/replay.py
python3 -B evaluations/2026-12-18-engineering/replay.py --case routing-audit
```

Success means the checks reproduced the stored observations, including
known failures. Timing, decisions by reviewers and future model behavior
cannot be replayed. Some archives also contain separate launchers for
fresh model trials. Those require a configured client and can consume
quota. Read the corresponding archive README before using them.

## Engineering runs on 18 December 2026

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

## Can pruning break compatibility?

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
