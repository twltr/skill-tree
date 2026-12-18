# When does another review earn its cost?

[Evidence from this tree](../evaluations/2026-12-18-review-depth/README.md) ·
[Engineering Review](../skills/software-engineering/engineering-review/SKILL.md) ·
[MinMax Tokens](../skills/core/minmax-tokens/SKILL.md)

**What could the next check still change, and can it obtain the missing
evidence?** A release may require both an independent opinion and a measurement.
A reviewer can spot that the wrong program was timed. Only a representative
run can establish the latency of the right one.

## Why depth and reviewer count differ

| Evidence | Implication for this tree | Limit |
|---|---|---|
| [Google's review guidance](https://google.github.io/eng-practices/review/reviewer/looking-for.html) covers design, behavior, complexity and the continuing cost of tests. | Check both ownership and unnecessary work on the same path. A single reviewer can trace both. | Practitioner guidance supplies no universal reviewer count. |
| [Jin and Chen](https://arxiv.org/abs/2603.00539) found that reviewers sometimes rejected correct code. More elaborate prompts could increase that error. | Include a correct simplification in every comparison alongside a real compatibility failure. A clean verdict can be the right result. | These are requirement-conformance experiments. They do not predict a given agent's production false-positive rate. |
| [Pereira et al.](https://arxiv.org/abs/2611.02566) distinguish known defects found from the usefulness of comments. | Count misses and unwarranted interventions separately. Verify a proposed fix against the real caller. | The known defect set is incomplete, and usefulness involves model judgments. |
| [Yang et al.](https://arxiv.org/abs/2611.22901) replayed intermediate patches. A repeated-pass stopping rule saved work in one replication, but equivalent quality was not established. | Stop optional iterations when no useful distinguishing check remains. Reopen for new evidence or an invalidated guarantee. | A fixed iteration cap cannot stand in for acceptance evidence. |

### How a review can grow the problem

[Theo's account of two oversized changes](https://www.youtube.com/watch?v=z2m8RI1upl4&t=292s)
and its [transcript](https://readthebit.com/v/z2m8RI1upl4/gpt-6-2-is-destroying-your-codebase)
describe a reviewer proposing more work and an implementer repeatedly accepting
it. One change reportedly reached roughly 10,000 changed lines and another
roughly 61,000. The first was already much larger before review. No original
per-round diffs or billing records were available to us. These are reported
incidents, unsuitable for ranking models or estimating a typical loss.

[Theo's Council](https://github.com/t3dotgg/tstack/blob/main/skills/council/SKILL.md)
calls for independent opinions and attention to growth. We retain those
ideas. A score gap alone gives no reason to expand scope or start a new round.

| Decision | Useful evidence |
|---|---|
| Should the change grow? | Compare retained production, test and generated changes with the base and the previous round. Identify the supported behavior that needs each addition. Preserve unrelated edits. |
| Does the code need another owner? | Try the same caller through the existing operation. Identify exactly which behavior, lifecycle or failure policy it cannot express. |
| Would another review help? | Name a failure that could change acceptance. Check whether a new perspective, access to a missing source or a direct probe can resolve it. |

## Reduce context without losing counterexamples

- [OpenAI's harness engineering report](https://openai.com/index/harness-engineering/)
  describes starting with a small map and opening deeper material as needed.
  Keep both structural questions near the decision. Put migration procedures,
  architecture planning and PR mechanics behind explicit conditions.
- [Anthropic's MCP engineering article](https://www.anthropic.com/engineering/code-execution-with-mcp)
  shows how processing data locally reduces what the model needs to read.
  Reconcile IDs across pages. Return exceptions, contrary evidence and totals.
- [Lindenbauer et al.](https://arxiv.org/abs/2508.21433) found that masking old
  observations competed with model-generated summaries in their SWE-agent
  experiments. This motivates retaining recoverable evidence while avoiding
  repeated dumps. A Markdown instruction cannot change the client's memory
  management or guarantee the paper's savings.
- [OpenAI's prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching)
  explains why shared prefixes affect reuse. Total input, cached input and
  output answer different questions. Account for worker usage only once.
  A reduction in shell output alone cannot establish lower billed cost.

Revisit these choices if a narrower entry misses a real failure, triggers
broader work in an ordinary review or merely moves expense into retries.
