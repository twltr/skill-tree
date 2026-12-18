# Design choices

## Which guarantees constrain the design?

For a new system, scan these questions for decisions that interact. Within an
existing system, follow just the affected guarantees and their dependencies.
For example, a shorter recovery target might require more retained copies,
each with its own access controls and storage cost. Keep sound choices elsewhere.
[SEI's trade-off analysis](https://sei.cmu.edu/library/steps-in-an-architecture-tradeoff-analysis-method-quality-attribute-models-and-analysis/)
informs the use of concrete scenarios here.

| Dimension | Questions that can change the design |
|---|---|
| State and data lifecycle | What concepts and objects exist? What does each consequential field mean, why is it needed, and which invariants govern identity, validity, ownership and change? Which information is authoritative, derived or disposable? |
| Persistence and consistency | What must be retained, for how long, and with what acceptable loss or staleness? What do concurrent changes require? Which atomicity, durability, access and evolution guarantees follow from the workload? |
| Failure modes and recovery | Which failures can occur, where can outcomes become partial or unknown, and what must remain true? What must be recovered, reconstructed or reconciled, within which tolerances, and how will that be demonstrated? |
| Communication and contracts | What must participants agree on before acting? What does acceptance or completion mean, who owns the result, and what happens with delay, cancellation, repetition, ordering or lost contact? |
| Security and trust | Which data and actions need protection, from whom, and across which trust boundaries? What confidentiality, integrity, authorization and lifecycle requirements follow? Which exposure or current security finding could change the choice? |
| Configuration and value ownership | Which values define the program, vary with its operating context, or belong to a business operation? Who may change each value, when should changes take effect, and which validation, precedence and protection rules apply? |
| Repository and toolchain | What owns source, configuration contracts, templates, schemas, migrations and generated artifacts? Which inputs and conventions make work reproducible and discoverable for this language, project size and deployment model? |
| Delivery and operation | What is built, verified, promoted and actually running? Which configuration, state, credentials and compatibility conditions must accompany a release or recovery, and what evidence establishes the intended result? |
| Mechanisms and language fit | Which concrete responsibility or invariant needs a mechanism? Can the existing design or language-native facility express it clearly? What would an additional pattern improve, and what cost or failure behavior would it introduce? |

Choose storage and types from settled meanings and lifecycle rules. A
partition scenario needs a precise consistency model and an account of which
operations must remain available. A CAP label alone cannot settle that design.

## Which stack fits the workload?

Compare languages, runtimes and architecture across the expected lifetime of
the system. For a substantial non-browser application, JavaScript, TypeScript
or a collection of MJS scripts needs a positive case beyond ease of generation.
Existing expertise and a supported runtime may provide one. Charge each
additional language and module format for its build and maintenance burden.

**Fictional example.** A team already operates transactional services on a
supported JVM stack. Its new backend has one release schedule and no independent
scaling needs. Choose the supported Java stack, a modular monolith and a public
HTTP contract. The team can reuse its deployment and debugging tools. Separate
services add operational overhead without addressing a current constraint.
Reconsider if components must deploy or scale independently. A future browser
UI leaves the backend choice open.

Before pinning versions, check current standards, official release and support
policies, runtime compatibility and the required SDKs. A stable release may
already be outside the support window for this deployment. Use a comparison
like this if it helps make the decision legible.

| Criterion | Current/simple option | Credible alternative | Decision evidence |
|---|---|---|---|
| Workload and failure behavior | What it actually supports | What improves or worsens | Requirement, experiment or verified contract |
| Human maintenance | Familiarity, readability, debugging | Training and handover costs | Actual team/owner context |
| Operations and ecosystem | Deployment, compatibility, support | New moving parts | Current provider documentation |
| Total cost | Dependencies and runtime/build burden | Migration and future change | Measured or clearly qualified estimate |

[Dan McKinley](https://mcfunley.com/choose-boring-technology) describes the
organizational cost of adopting unfamiliar tools from practitioner experience.
[Martin Fowler](https://martinfowler.com/articles/microservice-trade-offs.html)
discusses costs and benefits of service boundaries. Check the actual team's
constraints before applying either argument.

## Which mechanism earns its cost?

- **Dependencies.** Compare capability with transitive dependencies, runtime
  and build weight, maintenance, licensing, security exposure and replacement
  cost. A one-use formatter may fit a standard library. Complex document
  parsing, localization or cryptography can warrant a maintained library.
  Avoid implementing security or protocol logic solely to reduce package count.
- **Communication.** Determine whether consumers need a synchronous answer,
  durable asynchronous work, ordering, delivery guarantees or streaming.
  Compare an in-process call with HTTP, RPC or events. Account for the new
  failure modes of a network boundary or broker.
- **Enforcement.** Use native types and idioms to expose invalid inputs and
  states. Define errors, cancellation, time, ownership and resource lifetimes
  at the boundary that can enforce each rule. For security decisions, require
  current support and advisory evidence for the actual versions, configuration
  and exposure.
- **Failure.** Account for partial effects, contention, timeouts, safe retries,
  idempotency and recovery. Choose the logs, metrics or runtime traces needed
  to diagnose a specific failure without exposing private data. See the
  [SRE book](https://sre.google/sre-book/) for operational context.
- **Performance.** Locate the bottleneck, for example by inspecting resource
  utilization, saturation and errors with the [USE method](https://www.brendangregg.com/usemethod.html).
  Measure the same representative workload before and after the change,
  including resource costs. Validate user-visible gains separately from a
  microbenchmark. Discard experimental scaffolding once its purpose ends.

At a relevant refactor, revisit the original constraints. Factor migration
and operating costs into any proposal to replace the current mechanism.

## Structure for change and handover

Start from what the next maintainer has to understand, run and change. Give
related responsibilities a clear home. Keep stable behavior and guarantees at
the public interface or in the feature specification. Put deployment values,
instance identifiers and implementation decisions with the configuration or
component that owns them. Link to that source when detail is needed. A catalog
specification can explain who approves a request and what approval provisions
while the target catalog owns its products and domain names. [Information hiding](https://doi.org/10.1145/361598.361623)

Make the main path easy to find. Start with purpose, entry points, decisive
steps and expected outcomes. Keep detailed mappings, exceptions and diagnostics
where they answer a specific question. In source, use domain names, explicit
imports and idiomatic functions, classes or modules with a definite responsibility.
Use comments for assumptions, invariants and reasons. Keep minified bundles
reproducible from maintained source. [Progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/)

Design enough structure to satisfy the current requirement and operate it
reliably. Add a boundary when it contains a change, clarifies a contract or lets
someone verify a step. Revisit the design when real usage exposes friction.
For a data job, document inputs, outputs, side effects and safe retries. If
outputs share identifiers, make the handoff explicit and reproducible.
[Evolutionary design](https://martinfowler.com/articles/designDead.html)

Review the result by tracing one ordinary case and one relevant failure from
the entry point. Check where each input comes from, what crosses a boundary,
what can safely be repeated and where a maintainer would change one rule.

## Share a capability at the boundary its consumers have in common

When multiple products deliberately expose the same capability, compare the
actual contracts before extracting. Include outputs, errors, defaults,
authority, side effects and work limits. Compare the boundary roles in
[Ports and Adapters](https://alistair.cockburn.us/hexagonal-architecture/) and
the distinction between reads and writes in [CQRS](https://martinfowler.com/bliki/CQRS.html)
when they help explain a difference.

- Share the complete capability and its optional registration when the
  contracts match. A template should compose it from a maintained dependency.
- When the mechanics match but business scope differs, share the core and give
  each consumer a small typed adapter, with an explicit name for a public
  variant. Keep behavior, schemas and documentation together at their owner.
- When authority, effects or lifecycle differ, keep the operations distinct
  and share proven primitives. An extension that forces unrelated consumers
  through another product's lifecycle has crossed the boundary.

For example, a general catalog and a policy editor can share a table lookup.
The editor restricts the allowed tables before counting and pagination, so its
total and cursor describe precisely the visible editor catalog. A workflow
activation and a record update can both consume schema-validation helpers while
retaining different effect and approval contracts.

Verify two actual consumer compositions, including a restrictive scope or
failure. Track extraction and adoption at their owners. Measure the common
path and domain variants separately before claiming an optimization.
