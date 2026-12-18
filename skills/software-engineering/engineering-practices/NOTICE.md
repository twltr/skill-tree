# Source influences

This repository-owned method implements Tobi's requested technical decision
discipline. It is not a renamed copy of Matt Pocock's Codebase Design or a claim
that one language, framework or set of ten rules is universally best.

Reviewed influences on 2026-11-04 include:

- The former global Engineering profile, archived in this repository on 2026-09-10,
  especially its architecture/patterns and current-primary-source requirements.
- SEI's architecture trade-off reasoning:
  https://sei.cmu.edu/library/steps-in-an-architecture-tradeoff-analysis-method-quality-attribute-models-and-analysis/
- John Ousterhout's stated design concerns and book background:
  https://web.stanford.edu/~ouster/cgi-bin/book.php
- Dan McKinley's organizational-cost heuristic, treated as practitioner experience:
  https://mcfunley.com/choose-boring-technology
- Architecture trade-offs rather than universal distributed-system prescriptions:
  https://martinfowler.com/articles/microservice-trade-offs.html
- Contextual pattern selection:
  https://learn.microsoft.com/en-us/azure/architecture/patterns/
- Operational reliability and systematic performance investigation:
  https://sre.google/sre-book/ and https://www.brendangregg.com/usemethod.html

Configuration and operating-lifecycle influences reviewed on 2026-11-05:

- [Twelve-Factor Config](https://www.12factor.net/config) distinguishes deployment
  settings from internal program wiring. Its environment-variable prescription is
  context-specific, not this skill's universal storage rule.
- [Spring Boot externalized configuration](https://docs.spring.io/spring-boot/reference/features/external-config.html)
  illustrates supported sources, precedence and validation. These are questions
  to resolve in the actual ecosystem, not a required framework or config stack.
- [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
  informs access and credential lifecycle; [Google's ADC documentation](https://docs.cloud.google.com/docs/authentication/application-default-credentials)
  illustrates identity binding versus key material. Platform-specific mechanisms
  and warnings require checking against the actual deployment.
- Docker's [build-secret guidance](https://docs.docker.com/build/building/secrets/)
  and [volume lifecycle](https://docs.docker.com/engine/storage/volumes/) illustrate
  build/runtime access and persistence boundaries; they do not mandate containers.
- PostgreSQL's [export scope](https://www.postgresql.org/docs/current/app-pgdump.html)
  and AWS's [recovery testing guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/security-best-practices/test.html)
  inform the distinction between backup output and demonstrated recovery. A dump
  command or provider-specific procedure is not a universal recovery plan.
- GitHub's [deployment boundaries](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
  and [artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations)
  illustrate scoped release access and origin evidence. Provenance does not prove
  artifact safety or the live outcome; no CI vendor or attestation system is required.

The 2026-11-08 revision adds explicit persistence of accepted design reasons and
named pattern mappings. Fowler's Gateway and Seemann's Composition Root pages,
and the pinned MCP 2025-11-25 architecture section linked in [Pattern evidence](references/pattern-evidence.md), were read
for those examples. The examples are fictional applications, not verified product
implementations or a recommendation of that MCP version. The user's reference
`twltr/agent-orchestration-backend` at `0215f3cee4bc29dc611729b79044b05422454bd9`
informed the separation of architecture/source navigation from local code reasons.
Source inspection does not establish that a skill caused that repository's quality.

The shared capability practice synthesizes boundary separation from
[Ports and Adapters](https://alistair.cockburn.us/hexagonal-architecture/) and
read/write distinctions from [CQRS](https://martinfowler.com/bliki/CQRS.html).
The catalog example is local guidance.

The 2026-12-18 revision groups detailed practices by the question at hand.
[Design choices](references/design-choices.md) covers mechanisms and trade-offs.
[Operating changes](references/operating-changes.md) covers lifecycle decisions.
[Pattern evidence](references/pattern-evidence.md) shows how to follow a decision
through code and checks. The ten initial practices remain the basis of this
original synthesis. The links document influences and examples. Verify any
current product claim in its actual context.

The two prioritization questions draw on the [SEI ATAM utility tree](https://www.sei.cmu.edu/library/file_redirect/2000_005_001_13706.pdf#page=30).
The stopping question adapts [value of information for research decisions](https://www.valueinhealthjournal.com/article/S1098-3015%2820%2930027-9/fulltext)
qualitatively from decision analysis. This is a local engineering heuristic.
It requires neither a formal ATAM workshop nor a numerical value estimate.

## Reassessing decisions, 2026-12-18

The current question index separates product goals, operating conditions,
architecture, stack, reuse, data and communication. The game and field recorder
are authored scenarios. The language example draws on
[Discord's account of Read States](https://discord.com/blog/why-discord-is-switching-from-go-to-rust).
The module example draws on [Shopify's account of its monolith](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity).
Both describe historical workloads. The proposed owner message is illustrative.

[Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)
informs supersession of existing decision records. [Fowler](https://martinfowler.com/bliki/MonolithFirst.html)
and [Tilkov](https://martinfowler.com/articles/dont-start-monolith.html)
disagree on starting architecture. [Harvested Platform](https://martinfowler.com/bliki/HarvestedPlatform.html)
informs the question of when to generalize an internal framework. These are
practitioner perspectives. Standards, product documentation and measurement
guides linked in the individual references support narrower questions.

The selective entry draws on [SkillsBench v4](https://arxiv.org/abs/2602.12670v4)
and [OpenAI's skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra).
The benchmark studies curated skills across other tasks. It establishes no
optimal count of references or effectiveness for this collection.

## Change locality and fault containment, 2026-12-18

The [decision guide](references/change-locality.md) combines the owner's
request to group logic with Parnas's information hiding and evidence on
co-change. The scoreboard and recorder are original examples. The linked
pattern definitions and runtime contracts inform the alternatives. No
pattern or directory structure by itself establishes failure isolation.
The two checks are a local design method, not a validated defect metric.

The [Node.js event contract](https://nodejs.org/api/events.html#asynchronous-vs-synchronous)
illustrates synchronous dispatch. The older [Java Observable contract](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Observable.html)
leaves ordering unspecified. These differences are reasons to inspect the
actual delivery mechanism before drawing conclusions from a pattern name.

## Evolutionary design and pattern selection, 2026-12-18

The [design comparison](references/evolutionary-design.md) translates the
owner's idea of rearranging responsibilities under changing constraints
into a bounded comparison. The waveform is an original, illustrative
counterexample. The linked work on decomposition, composition, quality
scenarios and architecture search informs distinct parts of this method.

[Pattern families](references/pattern-families.md) separately credits
the source catalogs, practitioner survey, source analysis, maintenance
experiment, replication and systematic review. Its selection questions
are original. The examples describe trade-offs, not universal rankings.

The [decision council](references/decision-council.md) adapts the existing
agent questioning method to one unresolved engineering decision. Three
independent challenges are the owner's preferred working method. No claim
is made that three reviewers are empirically optimal. The ticket scenario
is an original example with explicitly limited information at the gates.

## Design hierarchy and pattern search, 2026-12-18

The eight guiding questions are an original way of relating the owner's
design priorities. They do not claim a standard taxonomy. The channel
figures in the entry come from the cited maintenance experiment. The
suggested default assembly is a design hypothesis. No study result is
claimed for it.

## Guiding the next change, 2026-12-18

The timeline and editing scenarios are original. The owner's bonsai analogy
and [Rody Davis's account of reviewing agent changes](https://cloud.google.com/blog/topics/developers-practitioners/agent-factory-recap-100x-engineering-with-ai-agents-in-google-antigravity-20?hl=en)
inform the emphasis on a visible path for future work. The idea of checking
new boundary violations during a migration is illustrated by
[ArchUnit's freezing mechanism](https://www.archunit.org/userguide/html/000_Index.html#_freezing_arch_rules).
These are options to evaluate in the project.
