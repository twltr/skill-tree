# Pattern families and evidence

**Start with a pressure you can show.** Compare a direct implementation with
one plausible mechanism. Use the relevant row for ideas. Skip the catalog
when the current design already handles the case. A pattern name helps the
next reader only when its participants and trade-offs are real.

The fields below are starting points. Follow the problem into another
discipline or define a project-specific category when that helps. For a
new pattern, show the recurring problem, a concrete arrangement and a case
where it would be the wrong choice. Distinguish your proposal from a
published pattern and from a benefit you have actually measured.

## Where to look

| What is hard today? | Examples worth comparing | What could make the simple version win? |
|---|---|---|
| A business rule leaks into several workflows | Transaction Script, Domain Model, Service Layer | One operation already owns the invariant. An extra layer would only forward arguments. |
| Storage details escape into business decisions | Data Mapper, Active Record, Repository, Unit of Work, Identity Map | An existing transaction and a single query already give the required consistency. |
| Processing steps need different combinations | Pipes and Filters, Message Router, Message Translator, Aggregator | One function keeps ordering, error propagation and resource lifetime clearer. |
| A request crosses independent systems | Request–Reply, Correlation Identifier, Idempotent Receiver, Transactional Outbox, Saga | One authoritative transaction still covers the work. Test duplicate and delayed effects before splitting it. |
| One slow resource hurts another workload | Bulkhead, Circuit Breaker, Queue-Based Load Leveling | A bounded operation or a concurrency limit may suffice. Test saturation and recovery. |
| Reads dominate, work repeats or demand is bursty | Cache-Aside, Materialized View, CQRS, Competing Consumers | Fix the query or batch the work first. Price freshness, invalidation, ordering and queue delay. |
| Clients disagree about state | Local state, derived selectors, reducer, presentation model | A single view can derive the answer directly. Avoid writing a second copy of the same fact. |
| A legacy boundary constrains a migration | Anti-Corruption Layer, Strangler Fig | One compatible switch may be safer than operating two implementations. Name the retirement condition. |

**Catalogs by domain** · [Fowler on enterprise applications](https://martinfowler.com/eaaCatalog/),
[Hohpe and Woolf on integration](https://www.enterpriseintegrationpatterns.com/patterns/messaging/toc.html),
[Microsoft on distributed systems](https://learn.microsoft.com/en-us/azure/architecture/patterns/),
[Richardson on service boundaries](https://microservices.io/patterns/index.html),
[React on component and state ownership](https://react.dev/learn/thinking-in-react)
and [Redux on state and effects](https://redux.js.org/style-guide/).
These sources describe choices. They do not measure market share or benefit.

## The 23 classic object-oriented patterns

This is the bounded set in [Gamma, Helm, Johnson and Vlissides](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610).
Other paradigms may express the same idea through a function, type, iterator
or standard library. Read across one row for the relevant distinction.

| What varies? | Candidate and specific job | Countercheck |
|---|---|---|
| Construction | **Factory Method** varies a creation step through subclasses. **Abstract Factory** supplies compatible families. | Would a constructor or injected function be sufficient? |
| Assembly and copying | **Builder** assembles a complex value progressively. **Prototype** creates from an existing instance. | Who prevents incomplete results or shared mutable copies? |
| Instance count | **Singleton** restricts instances and provides access. | Is one instance per application, tenant or request actually needed? Prefer explicit lifetime ownership where possible. |
| Foreign interface, subsystem or two dimensions | **Adapter** translates an interface. **Facade** offers a simpler entry. **Bridge** lets two dimensions evolve separately. | Does a local translation function already contain the difference? |
| Recursive structure or shared data | **Composite** treats leaves and groups uniformly. **Flyweight** shares common intrinsic data. | Can a leaf honor the group contract? Does sharing save enough memory to justify external context? |
| Wrapping a collaborator | **Decorator** composes extra behavior. **Proxy** controls access to the underlying object. | Is order visible? What happens on a partial failure or double wrapping? |
| Selection and coordination | **Strategy** replaces an algorithm. **Template Method** fixes a skeleton with overridable steps. **State** varies behavior as state changes. | Is a function, branch or transition table easier to verify? A state machine need not use the State pattern. |
| Routing and updates | **Chain of Responsibility** passes a request along candidates. **Mediator** coordinates peers. **Observer** informs dependents. | Is handling exclusive, coordinated or one-to-many? Trace who owns failure and removal. |
| Actions and recovery | **Command** represents an operation. **Memento** captures state for restoration. | Can an operation be repeated safely? Restoring local state may leave external effects intact. |
| Traversal, operations or grammar | **Iterator** traverses a collection. **Visitor** adds operations over a stable set of element types. **Interpreter** evaluates a grammar. | Would iteration, exhaustive matching or an existing parser cover the case? What changes more often, operations or types? |

## What has actually been measured?

- **Use in practice.** A [survey of 58 practitioners in Belo Horizonte](https://www.llp.dcc.ufmg.br/Publications/Journal2020/abakos19_journal.pdf#page=18)
  allowed multiple answers. Singleton led with 39 mentions. An [analysis of 108 open-source projects](https://sites.uom.gr/a.ampatzoglou/public_html/papers/ampatzoglou2010enase.pdf)
  considered eleven patterns and found Adapter, State and Singleton prominent.
  Self-reported use and detected instances measure different things.
- **Cost by task.** The [channel experiment](https://page.mi.fu-berlin.de/prechelt/Biblio/patmain_tse2001.pdf#page=9)
  illustrates why extension and assembly deserve separate checks. Test
  whichever tasks dominate the product, including ordinary use by callers.
- **Transfer.** A [multi-site replication](https://page.mi.fu-berlin.de/prechelt/Biblio/KrePreJur16-jointrep.pdf)
  found prior knowledge mattered for Decorator and little overall difference
  for Abstract Factory. A [review of 50 studies](https://doi.org/10.1049/iet-sen.2018.5446)
  reports conflicting effects across settings. Neither frequency nor those
  task times predict this project's defect rate, latency or agent performance.

[Trace the actual implementation](pattern-evidence.md) when a pattern earns
its place. [Check delivery and failure behavior](change-locality.md) when
the mechanism crosses owners. Keep the reason, cost and reopening condition.
