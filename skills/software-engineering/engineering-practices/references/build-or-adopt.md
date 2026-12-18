# Build, adopt, buy or extract a framework?

Separate what differentiates the product from what merely has to work.
Identify who will carry the maintenance, failure and exit costs. Compare
solutions against the same required behavior and expected lifetime.

| Candidate | When it earns a trial | What to challenge |
|---|---|---|
| Standard library or existing module | A small stable operation already fits | Missing edge cases, semantics and supported targets |
| Maintained library | Specialized parsing, localization or another solved mechanism | Version support, licenses, transitive cost, upgrade and replacement |
| Managed product | Operations or compliance work would dominate ownership | Data access, availability, portability, pricing at scale and an exit exercise |
| Thin adapter | Integration varies while the domain contract stays stable | Whether it actually isolates change and preserves errors and limits |
| In-house component | Essential product behavior has no credible supported fit | Named maintainer, adversarial cases, long-term support and replacement |
| Domain framework | Several real consumers share a stable lifecycle and extension points | Does the next consumer fit without switches for each product? Who versions and migrates it? |

Use maintained implementations for specialized security and protocol mechanics.
A smaller dependency count alone cannot justify reimplementing them.
[GOV.UK's technology selection guidance](https://www.gov.uk/service-manual/service-standard/point-11-choose-the-right-tools-and-technology)
and [Fowler's Harvested Platform](https://martinfowler.com/bliki/HarvestedPlatform.html)
give different perspectives on ownership and reuse.

### Example 1 · From import functions to an internal framework

> Two suppliers send different file formats. Both need validation, but one
> import is atomic and the other accepts partial results. A single generic
> commit hook would hide the most consequential difference.

- **Share now** · A stable row representation and proven validation rules.
- **Keep separate** · Commit, retry and compensation under the two contracts.
- **Reopen later** · If real importers converge on the same staged lifecycle,
  trial one extension point. Verify a restrictive consumer and a failed commit.
  Prefer a library if callers can still own the sequence.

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

### Example 2 · Two catalogs with different visibility

A general catalog and a policy editor can share a table lookup.
The editor restricts the allowed tables before counting and pagination, so its
total and cursor describe precisely the visible editor catalog. A workflow
activation and a record update can both consume schema-validation helpers while
retaining different effect and approval contracts.

Verify two actual consumer compositions, including a restrictive scope or
failure. Track extraction and adoption at their owners. Measure the common
path and domain variants separately before claiming an optimization.
