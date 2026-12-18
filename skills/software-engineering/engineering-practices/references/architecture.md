# Architecture, boundaries and ownership

## Which unit must scale or deploy?

Decide code ownership, process placement, data ownership and release cadence
separately. Horizontal scaling can mean more instances of the same application.
A new service also adds a network contract, an operating owner and failure modes.

| Observed constraint | Smallest credible option | Evidence that could justify more |
|---|---|---|
| Hard to find or change one rule | A named module with an explicit interface in the same deployment | Repeated changes still require unrelated owners or violate isolation. |
| More concurrent requests | Replicate the application if its state and shared resources permit it | Replicas contend for the same lock, quota or connection pool. Locate that bottleneck first. |
| Background work competes with interactive requests | Run workers separately from the same package and limit concurrency | Distinct resource, failure or release requirements persist. |
| Independent releases or containment | Isolate one stable capability behind a versioned contract | Prove mixed-version behavior, partial failure, observability and rollback. |
| One invariant spans writes | Keep one authoritative transaction where possible | Distribution is required and there is a tested way to detect and reconcile partial effects. |

### Example 1 · A boundary without another deployment

> [Shopify's engineering team](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity)
> wanted clearer responsibility inside its Rails application while retaining
> a common deployment. It defined domain interfaces and ownership of data.
> That choice addressed coupling. It did not promise independent releases.

**Reopen when** · A consumer now needs a separate availability target or
release window. Compare an isolated worker with an independent service.
Exercise a delayed response while old and new consumers coexist.

Read [Fowler's rationale for starting together](https://martinfowler.com/bliki/MonolithFirst.html)
and [Tilkov's case for starting separately](https://martinfowler.com/articles/dont-start-monolith.html)
as competing experience reports. Check confidence in the boundary, the cost
of later extraction and the team's ability to operate independent units.
[Process scaling](https://12factor.net/concurrency) illustrates another axis.

## Where should the boundary go?

- Follow a feature from entry point to state, policy, side effect and result.
  Which changes belong together? What detail should a caller never have to know?
- Keep stable entry points discoverable. Put growing operations or variants
  inside their owning capability. Check real imports and runtime registration.
- Trace a normal case and a failure. Who can retry, reject or recover?
  Try locating the next operation without a repository-wide search.
- During extraction, identify the write owner at each step. Plan compatible
  readers, migration order, a fallback and retirement of the previous path.
  Preserve the contract until affected consumers have moved.

[Parnas on information hiding](https://doi.org/10.1145/361598.361623)
informs this test. [Progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/)
and [evolutionary design](https://martinfowler.com/articles/designDead.html)
offer ways to keep the entry legible as the feature grows.

## What must a maintainer be able to reproduce?

Keep source, configuration contracts, generated artifacts and templates
distinguishable. Identify the build input and generator before editing the
output. A data job should expose its inputs, outputs, side effects, shared
identifiers and safe restart point. Keep the operating details with their
owner and link to it from the entry point.
