# Pattern evidence

## Example 1 · A restricted price is showing as free

> **Failure** · A provider withholds a price. The report treats the missing
> field as zero. A genuinely free item and a restricted item now look identical.
>
> **Trace** · Find the translation at the external boundary, then verify
> which implementation the application actually supplies to the report.

| Pattern and source | Implementation owner | Responsibility and relationship |
|---|---|---|
| Gateway — [Martin Fowler](https://martinfowler.com/eaaCatalog/gateway.html) | `reporting/providers/catalog.py:CatalogGateway` | Translate the provider API into a stable catalog contract for `reporting/report.py:build_report`. Keep provider fields and error mapping here. |
| Composition Root — [Mark Seemann](https://blog.ploeh.dk/2011/07/28/CompositionRoot/) | `app.py:create_app` | Assemble dependencies at the application entry point and supply the gateway to the report. The report needs no global container. |

A local comment at the gateway could explain the decision in the vocabulary
of the code.

```python
# The provider omits prices it cannot disclose. Preserve that distinction here
# so the report never treats a restricted price as a free item. Revisit this
# mapping if the provider starts omitting prices for other reasons.
```

Check a restricted item and a genuinely zero price through the assembled
report. If a single integration already isolates translation in one function,
a separate object may add no value. Reconsider the boundary when the contract
or its consumers change.

## Which pattern fits the code?

For a proposed rearrangement, first [test the change and failure boundaries](change-locality.md).
Use the mapping below to check a pattern the system actually implements.

Inspect existing and newly introduced relationships during ordinary work.
Follow the actual dependency, registration or transition path. Compare
translation behind a domain interface with Adapter or Gateway. To distinguish
Observer from Publish–Subscribe, check who knows about subscribers and who
delivers notifications. Show how each participant in the accepted pattern maps
to real files and symbols, including deliberate departures from its definition.

A WebSocket identifies a transport mechanism. To claim Event Sourcing, find the
authoritative event history from which state is reconstructed. To identify a
state machine, locate the transition policy as well as the possible states.

Give a genuinely local construction a descriptive name. Label analogies and
mark unchecked mappings unverified. Project-specific names alone are no reason
to omit a recognizable pattern or its primary reference. A pattern name cannot
justify keeping a mechanism once its original constraints have changed.

## Where should the evidence live?

Maintain a compact map like the example at the existing architecture owner
when several patterns need navigation. Link to the owning source or chapter
for details. For one local decision, a short source explanation and an anchor
in an existing explanation can suffice. Keep the README focused on first use.
Link deeper reasoning only where it helps the reader take the next step.

In maintained Markdown, cite the author or specification beside the accepted
claim, link to the relevant section and explain which assumptions apply.
Distinguish three kinds of evidence.

- A reference establishes the meaning of a pattern. A reference found today
  can explain old code without establishing that its author ever read it.
- Inspected code and relevant checks establish local behavior. A specification
  alone cannot prove conformance.
- A claim of historical influence needs a record of what informed the choice.

For example, a protocol chapter could link the pinned
[MCP architecture specification](https://modelcontextprotocol.io/specification/2025-11-25/architecture)
to explain host, client and server responsibilities, then identify the actual
client and session owner. This teaching example makes no version recommendation.
Check the version implemented, distinguish local timeout policy from protocol
requirements and identify any inaccessible or unverified section.
