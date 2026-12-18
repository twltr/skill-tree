# Why delegate, and when should the rule change?

These findings inform the decision in [Puppeteer](../SKILL.md). The benchmark
results are specific to their systems. A method that improves quality may
still cost more time or money. Judge the extra work by the decision it changes.

| Guideline | What supports it | What to check in this task |
|---|---|---|
| **Try a rival plan before another implementation.** | [Scaling Inference-Time Compute with Teams of Coding Agents](https://arxiv.org/abs/2610.17471) reports better ProgramBench performance at three to seven times the solo cost. In one homogeneous setup, planning-only delegation matched delegation throughout at half the cost. Cheaper implementers sometimes reduced quality. | Can a different plan prevent a wrong boundary, missing invariant or expensive rollback? No benchmark chooses the model for this work. |
| **Separate the first answers.** | [Talk Isn't Always Cheap](https://arxiv.org/abs/2509.05396) observes models giving up correct answers after peer discussion. | Ask for a counterexample, exchange objections and verify the deciding fact. Preserve a correct minority finding. The study does not establish a universal debate protocol. |
| **Parallelize independent work.** | [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) compares 260 configurations on six benchmarks. Decomposable and sequential tasks respond differently to coordination. [Anthropic's field report](https://www.anthropic.com/research/multi-agent-research-system) describes using separate contexts for broad searches. | Could the workers make progress simultaneously, or would each have to guess the same unresolved decision? Compare with a cheap filter first. |
| **Verify the return and the interaction.** | [MAST](https://arxiv.org/html/2503.13657v3) groups observed failures around system design, alignment between agents and verification. [Intelligent AI Delegation](https://arxiv.org/html/2602.11865v1) develops a conceptual account of authority and verifiable responsibility. | Inspect the cited evidence, the unverified gap and the combined behavior. Neither source measures this skill. |
| **Count all work you can observe.** | [Enterprise workflow comparison](https://arxiv.org/abs/2611.12953) finds coordination costs vary by workflow and benefits depend on the concrete design. | Compare like outcomes. Track lead and child latency, retries and integration. Label missing usage. A shorter wait can coexist with more uncached input. |

## Where the team can make a difference

- **Before commitment.** A model with the same provider but a fresh context
  can expose a hidden assumption. A distinct source or test makes its
  objection stronger. Reconsider the approach if neither can add evidence.
- **During delivery.** [Vertical Slice Architecture](https://www.jimmybogard.com/vertical-slice-architecture/)
  and [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html)
  inform choosing coherent outcomes. Applying them to agent assignments is
  a heuristic. Multiple capabilities can fit one short investigation.
- **At acceptance.** Independent judgment is useful when someone will rely
  on a consequential result. A new review of unchanged evidence cannot
  supply a missing device measurement or authorization.

[Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents),
[Claude Code](https://code.claude.com/docs/en/sub-agents) and
[Kimi Code](https://moonshotai.github.io/kimi-code/en/customization/agents)
expose different controls. Confirm what the host actually enforces for
context, tools, models and depth. Review these recommendations when a
repeated counterexample changes the quality or cost trade-off.
