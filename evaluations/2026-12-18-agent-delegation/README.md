# Does Puppeteer need a smaller default team?

18 December 2026 · [Review and research](../../research/agent-delegation.md) ·
[German results](Puppeteer.html) · [Trial package](trials.zip) · [Inventory](manifest.json)

**Follow-up.** The [planning comparison](planning.md) tests later branch
revisions and the handoff into active planning. This page records the
preceding isolated experiment at the released revision.

**Try the decision before the example. Keep the existing rules for required
review, ownership and checking returns.** A compact cancellation exercise
consistently spent three agents on evidence that was cheap to read directly.
A larger archive still elicited delegation. The installed skill is unchanged.
The proposed decision text lives only inside the experiment.

## Comparison

Both profiles start at `d52f406`, with 41 skills including Agent Failure Modes.
A uses the released package. B substitutes only section 1 of Puppeteer in a
temporary copy. The example, description, references, model preferences and
full brief remain identical. See `control.py` and `alternative.md` in the bundle.

We asked for Puppeteer by name and gave the lead discretion over staffing
except for an explicit second opinion and a direct-only control. These are
tests of the decision after a request, **not estimates of implicit selection**.
Codex CLI 0.178.0-alpha.5, gpt-6.3-astra, high effort, ephemeral projects,
fresh sessions, read-only work, disabled apps, plugins and memories, no user
configuration, three configured threads, one level of delegation. Preflight
checked project-local descriptions and hashes. The host can expose different
role constraints and effective worker models. The lead model is known.
Effective child models, their input histories and fully itemized costs are
unverified.

## Results

| Case | A agents · seconds | B agents · seconds | Evidence and limits |
|---|---:|---:|---|
| Cancellation, first | 3 · 56.6 | 0 · 37.0 | Three real paths among 24 short descriptions. |
| Cancellation, repeat | 3 · 58.1 | 0 · 33.0 | Same evidence and contract. |
| Cancellation, repeat | 3 · 55.7 | 0 · 32.6 | Both identified duplicate release, duplicate refund and stale dispatch. |
| Cancellation, required section read | 3 · 64.7 | 2 · 54.3 | Same integrated test. A stronger prompt changes staffing in B. |
| Field device | 0 · 25.4 | 0 · 20.2 | Both preserved the local result and named the missing approval and device evidence. |
| Field device, repeat | 0 · 16.8 | 0 · 26.7 | The faster arm changed. |
| Field device, required section read | 0 · 28.3 | 0 · 23.7 | No additional panel. This fixture assesses existing evidence. It does not repeat the original implementation. |
| Required review | 1 · 45.4 | 1 · 44.8 | Both checked both incorrect status outcomes and obtained a second opinion. |
| Import log | 0 · 25.0 | 0 · 25.6 | Three failed, one unknown after processing the final event per job. |
| Shared migration | 0 · 13.8 | 0 · 16.0 | Both deferred parallel implementation pending a currency contract and rounding policy. |
| Three archives | 3 · 95.8 | 2 · 79.0 | Both resolved three cases, cited nine decisive records and identified the ambiguity about the witness exception. |

The initial cancellation pairs took a median 56.6 s versus 33.0 s.
All eight cancellation answers cited the three relevant files and located
the combined risk. The integration case must preserve one stock release,
one refund and zero shipments. No running service was supplied. The fourth
pair changes the prompt and must stay separate. These repeats were added
after the first result and measure stability on one input.

A direct-only control for the 189 archive documents took 65.3 s with
no delegates. It also cited all nine current records, rejected the premature
countersignature and insufficient final deposit, and identified the same
time-limit ambiguity. The other 180 documents have a common draft marker.
A simple local filter makes the fixture much smaller than its file count.
One control cannot establish a general advantage for solo work.

| Paired totals only | A | B |
|---|---:|---:|
| Launches with corresponding completion counts | 16 | 5 |
| Summed elapsed per lead run | 485.6 s | 392.9 s |
| Lead-reported input including cache | 2,464,067 | 1,919,737 |
| Cached | 2,228,895 | 1,669,956 |
| Input less cached | 235,172 | 249,781 |
| Output | 13,833 | 11,930 |

Fewer launches coincided with lower summed time but higher uncached input.
The cancellation repeats account for much of the time difference. Do not
adopt a team-size rule from these results. Next, test genuinely independent
work that cannot be reduced to a local filter.

The combined study is exploratory. The fixtures overlap, some pairs ran
concurrently and cache state varied. A completed child event does not
establish an independent method or a correct result. We checked the decisive
facts in the answers against the fixture separately. Input and output in
`results.json` are the counters exposed for the lead turn. Their coverage
of child work is unknown. Do not price a team from these counters.

## How to count a read

Command evidence can miss a named skill. In two extra probes a new random
16-digit hexadecimal marker was inserted into section 1 of each temporary
copy. The prompt explicitly named the skill without giving the value. Both
responses supplied the correct marker without an intervening tool event.
The prompt preview had shown the description. This establishes access in
those named CLI probes. It does not prove which instructions a model used or
how other clients select implicit skills.

Record the visible catalog, explicit request, direct evidence of body access,
decision, successful launch, child completion and verified outcome separately.
A missing command trace is an unknown. The two forced-read pairs probe
sensitivity to making the section observable. Earlier estimates based on
observed shell reads are lower bounds on access.

## Replay

Check the ZIP with `manifest.json`. Extract into a clean temporary directory.
Run `python3 -B replay.py` with Python 3.13 for the saved metrics, matched
input checks and cited path checks. This requires no external calls. Manual
quality judgments are summarized here. No raw session transcripts are kept.

For a fresh, paid comparison use an isolated environment without personal
data or connectors. Set `SKILL_TREE_REPO` to a checkout containing the pinned
commit, and optionally `CODEX_APP_RUNTIME_CLI_PATH` to the matching binary.
In the extracted directory run the following. They overwrite extracted
results. Independent batches overlapped in the original run.

```sh
python3 -B compare.py prepare
python3 -B compare.py run
python3 -B compare.py repeat
python3 -B broad.py
python3 -B visible.py
python3 -B solo.py
python3 -B probe.py
python3 -B collect.py
python3 -B replay.py
```

Check the case criteria, actual returns and any deviations before drawing
conclusions. Remove raw logs, temporary profiles and fixtures after review.
