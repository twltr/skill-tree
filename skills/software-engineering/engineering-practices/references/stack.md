# Language, runtime and framework decisions

## Language and runtime

Start with the workload and the supported target. Identify any hard exclusion
before ranking preferences. Compare the current implementation, a change within
its ecosystem and the strongest credible alternative on the same slice.

| Question | Evidence that would change the choice |
|---|---|
| Can it run where the product must run? | Required platform, runtime availability, binary size, startup budget, deployment policy, offline use and target SDK |
| What must be easy to express correctly? | Invalid states, numeric precision, concurrency, ownership, cancellation, error handling and resource lifetimes in real code |
| What binds under load? | A profile of the target workload, including memory, tail latency, I/O waits, contention and energy where relevant |
| Which integration dominates? | Native API, maintained bindings, serialization costs, interoperability and the actual support horizon |
| Can the team own it? | Build time, debugging tools, onboarding, staffing, reproducibility, incident response and dependency upkeep |
| What would a switch cost? | Data conversion, dual builds, compatibility, retraining, monitoring, rollout, rollback and eventual retirement |

For substantial non-browser software, justify a JavaScript, TypeScript or
MJS stack from fit, ecosystem or existing operational expertise. Generation
convenience alone is weak evidence. Count the burden of each additional
language and module format.

### Example 1 · A field recorder must work offline

> **New constraint** · The supported handheld has a vendor SDK with native
> bindings. The current web client must capture readings without a connection.

| Option | Test before committing |
|---|---|
| Keep the web client | Can its supported runtime access the device and persist data through restart? |
| Isolate capture in a native component | Can a narrow bridge preserve order, identity and recovery during disconnect? |
| Replace the client | Which hard constraint defeats both smaller options? Can operators update devices and recover old recordings? |

Report an unverified SDK limitation as an open question. If a replacement
would exceed the assignment, present the decisive evidence, trial and cost
before any migration. A prototype on a laptop cannot prove device support.

## Framework and ecosystem

- **Fit** · Which lifecycle does the framework own? Trace routing, async work,
  state, errors and shutdown through one real feature. Which guarantees require
  workarounds, plugins or private APIs?
- **Compatibility** · Check the pinned version, supported runtime pairs, SDK,
  release policy, deprecations, maintenance and update path. Check advisories
  for the actual dependency graph and exposure. Distinguish vendor support
  from upstream releases.
- **Cost and exit** · Include transitive dependencies, licensing, toolchain,
  bundle or image weight, operational ownership and the price of leaving.
  Try the next plausible change before adopting a framework-wide convention.

## Find the authoritative answer

| Decision | Starting points |
|---|---|
| Runtime behavior | [Go GC guide](https://go.dev/doc/gc-guide), [Rust ownership](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html). Check the deployed toolchain and actual profile. |
| Supported language versions | [Python release status](https://devguide.python.org/versions/), [Node.js releases](https://nodejs.org/en/about/previous-releases), [Oracle Java SE roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html). Match the distribution and support agreement. |
| Framework compatibility | [Angular releases](https://angular.dev/reference/releases), [Spring Boot requirements](https://docs.spring.io/spring-boot/system-requirements.html). Select documentation for the installed and proposed versions. |
| Organizational cost | [Dan McKinley's experience report](https://mcfunley.com/choose-boring-technology). Compare it with the people who will operate this system. |

For another stack, follow its official lifecycle table, migration guide,
runtime specification and release notes. Confirm the combination with the
smallest representative build or run. A link to the latest docs cannot
establish support for a pinned older version.
