---
name: vertical-slices
description: Design navigable capability, folder and module boundaries when adding features, operations or variants. Separate stable entry points and contracts from roles and implementations that grow independently, even if a module starts with one file. Trace the next change through the actual wiring.
metadata:
  skill-type: leaf
  skill-tree: software-engineering
---

# Vertical Slices

**Leaf skill** in Software Engineering; reached through its domain or by name.

Organize by capability first. A developer opening a feature should be able
to find its entry, the contract that holds it together and where to add the
next operation or variant. Check those predictions against actual imports,
registrations and calls. A local edit respects its existing owner.

## Separate what stays stable from what grows

| Question | Preferred placement |
|---|---|
| What stays recognizably the same as cases multiply? | Keep the public entry, shell, common contract or composition point at the capability root. Registration can change without moving policy here. |
| Where do operations accumulate independently? | Give routes, API operations, state or orchestration their own named directories **inside the feature** when those roles exist. A single file is enough to start one. |
| What changes together for one variant? | Give each peer implementation a sibling module, including a one-file variant. Keep its validation, mapping and tests with it as they appear. |
| What belongs to a narrower capability? | Group a distinct lifecycle such as returns under its own owner. Give it only the internal roles it uses. |

A directory can provide a useful address before it needs multiple files.
Ask where the second implementation or the next endpoint will land. It
should fit beside its peers without first moving the original or growing
one catch-all file. A folder needs no forwarding class, wrapper, index
or empty neighbors to justify it. Honor framework conventions and public
imports. A small edit does not authorize reorganizing the system.

**Example.** A web checkout and an import job both apply discount codes.
Keep eligibility in the pricing capability. Both entry points call the same
quote operation. A new per-customer limit changes the eligibility rule and
its evidence. Neither entry point should acquire a second copy of the rule.

## Minimum surface as the design measure

For the same guarantees, prefer the solution with fewer ways to go wrong,
less state to synchronize and fewer places to search or edit. A common
enforcement point can add lines while reducing the number of conflicting
decisions. A directory can improve navigation without adding runtime code.

Compare what would change for a caller, an operator and a maintainer. Look
for obsolete surfaces, competing owners and repeated behavior that an
existing boundary can absorb. A compatibility layer, fallback or general
abstraction must justify its additional states and maintenance.

There are no file-count or line-count targets. Comments, module briefings and
explanations preserve the model and its reasons; they are not volume to shave.

## Establish the model before cutting files

Read the affected code, vocabulary, requirements and architecture, and trace a
representative behavior from its entrypoint through decisions, state and
outputs. Distinguish the actual model from the requested change. When a settled
model is supplied, map it as given. When concepts, lifecycles or names stay
ambiguous, report that to the lead with the affected scenarios instead of
settling them here.

Test terms with real counterexamples: can two concepts change independently,
live for different times or mean different things in different contexts? Keep
the resolved vocabulary at its existing canonical owner; extend that explanation
rather than adding a second glossary or another methodology's folder names. A
substantial system needs a context map, each context's responsibility and
lexicon, and the terms whose meaning changes across boundaries.

Give each responsibility and maintained truth one canonical owner. Several
inputs are fine; independent writers or competing implementations of the same
responsibility drift. Similar code alone does not mean the same responsibility.

### Module ownership preflight

Before the first edit that adds or crosses an independently changing
responsibility, trace one real entry point through composition, feature
behavior and its state, then to the transport or adapter. Read the
repository's layout rules and one existing neighboring capability. Name the
owner of each responsibility the change will touch and the dependency
direction between them.

On a UI surface, the host owns placement and composition. Give independently
changing feature UI and its lifecycle a discoverable home. Keep reusable
controls with their shared owner once multiple features use the same behavior.
Keep platform ports and their vendor implementations distinguishable.
On a service, put business capabilities under their owning module and identify
the composition, transport, and shared machinery that they use.

If a work item would grow a generic host to own feature state, extend a flat
directory that already mixes independent lifecycles, or add a dependency
against the repository's direction, choose the intended boundary first and
fit the edit to it. Verify the resulting entry point and imports. For an edit
inside one established owner, this preflight is a quick source check.

**One name, one job.** Separate meanings need honest names even while their
values agree:

```python
# Before: one constant, two jobs
MAX_RESULTS = 100        # API response cap, also used as the upstream page size

# After: either can change without silently changing the other
RESPONSE_CAP = 100       # most results one request may return to a client
FETCH_PAGE_SIZE = 100    # rows per upstream request, bounded by the provider
```

A comment cannot excuse a false declaration.

**Withhold, never fabricate.** Represent unavailable or undetermined separately
from absent, empty, false or expired, and make consumers decide what to do with
it. A `last_backup_age() -> timedelta | None` whose `None` means both "never
backed up" and "storage unreachable" lets a dashboard show a healthy blank during
an outage; a separate `Unknown` result forces the decision. A fallback may give
a less useful answer, but it keeps the contract's promises, including timeout
nesting, budget pairing and invariants when a dependency is missing.

## Co-locate by capability

Start from the business capability; technical roles live inside the owning
module. For each capability, identify its inputs, state, decisions, invariants,
outputs and expected changes, and keep what must be understood together
together. Split where responsibility, technology, failure behavior or a genuine
contract creates an independently understandable boundary. A broad product area
can be a namespace; independent capabilities inside it still need their own
owners.

Do not create tiny packages or numbered file chunks to hit a size target. A large
coherent file is a signal to examine its responsibilities, not permission to
scatter one state machine. Judge the blast radius and the implicit knowledge a
future change needs.

### Follow one cancellation through an Angular feature

Fictional order desk with NgRx. The page hosts the workspace. Its routes,
requests and state evolve independently. The operator can cancel an order
or cancel a single fulfillment. Those actions have distinct identities,
permissions and consequences.

```text
orders/
  orders-page.ts                       workspace shell
  routes/
    orders.routes.ts                   list, detail and feature providers
  api/
    list-orders.ts                     pagination and filters
    cancel-order.ts                    order ID
    fulfillments/
      cancel-fulfillment.ts            order ID plus fulfillment ID
  store/
    orders.actions.ts                  request, confirmation and failure
    orders.feature.ts                  authoritative client view and pending IDs
    orders.effects.ts                  dispatch requests and correlate results
    orders.selectors.ts                derive visible rows and available actions
```

1. **Enter.** The router registers the feature state and effects at the
   orders boundary. The page reads the selected order and dispatches a
   request with both IDs for one fulfillment.
2. **Act.** The effect calls the fulfillment operation. Keep transport
   mapping there. The server decides whether cancellation is still allowed.
   A disabled button cannot enforce that rule.
3. **Reconcile.** Match the result to the original IDs even if the user
   switched orders. A confirmed fulfillment cancellation must not mark the
   whole order cancelled. A timeout is an unknown outcome. Reconcile with
   the server before offering an unsafe repeat.
4. **Extend.** Add a shipment operation beside fulfillment cancellation.
   A transfer cancellation has its own lifecycle, so it belongs under
   `api/transfers/`. A derived count changes a selector. A new child route
   changes `routes/`. None calls for an ever-growing `OrdersApi`.

Check two fulfillments of one order, a result arriving after navigation
and a rejected request. For refresh, preserve the previous list on failure
but clear it on a successful empty response. If another framework owns the
route layout, keep its required paths and expose the same choices there.

### Follow a family of implementations

When a stable contract selects among implementations, organize around
the variants. The common entry selects one. Each variant keeps its own
rules and collaborators. Put a named family such as `factories/` between
the feature and its variants only when that level distinguishes a real
responsibility from another family in the feature. Avoid repeating a
single role as a namespace at every level.

When choosing between one module per variant and one module per operation,
compare [a signed export and a scheduling screen](references/module-boundaries.md#two-ways-to-grow).
For an existing system, the same reference traces real extension points in
Playwright, Medusa, Grafana and Django.

## Make the composition visible

A set of well-named leaf files is incomplete if the reader cannot find what
connects them. Show the composition owner, and how control and data pass between
participants, in code: a pipeline declaration, handler registry, transition
table, subscription wiring or explicit constructor composition.

Fictional brief: a monitoring capability runs website and provider checks, each
with its own request mapping, evidence rules and fixtures. A flat list of
`firebase.py`, `vercel.py` and `search_console.py` does not explain how a run
works:

```text
monitoring/
  __init__.py                 # public entry and capability briefing
  pipeline/
    run.py                    # stage order, admission and failure propagation
    contracts.py              # Stage input/result, including unavailable evidence
  stages/
    website/                  # website probe and its evidence interpretation
    firebase/                 # provider mapping and local check policy
    vercel/
    search_console/
```

`run.py` composes the stages through the Stage contract, and its declaration
shows ordering and permitted parallel work; stages never import or start each
other. Each provider folder owns its parts, with tests beside it or under the
matching test convention. `pipeline/` coordinates; it is not a place for
provider-specific rules. An existing `base/` or composition module can do the
same job if its responsibility is explicit. A probe can be a single file
inside its provider directory. Do not pre-create empty providers.

A small state machine can keep its states in one table. Keep ordering out of
import side effects. Separate the owner of runtime sequencing from application
startup when they differ. Creating dependencies does not explain which stage
runs next or what a failure does to the rest of the run. Check the defining
roles before calling a mechanism a Composition Root or a State pattern.

## Public surface and dependency direction

Give each module one intentional public surface, and have cross-module callers
use it rather than internals. Describe the inputs, results, error vocabulary,
ordering and state guarantees callers need. An interface that only forwards has
not earned its place.

Respect existing public boundaries even on a small change. Where boundary drift
is consequential, use the language's own enforcement — module-private
visibility, import constraints or dependency checks — and reuse existing
mechanisms before adding one. Derive any machine-readable dependency map from
actual imports or declarations rather than maintaining a second truth by hand.
New cross-module edges are deliberate, reviewable changes; a baseline of
existing edges can support a ratchet during a migration. A single-script tool
needs no map or gate merely to follow this method.

Keep operational scripts and contract checks with the system they protect.
Temporary authoring aids must be removable without breaking builds, tests or
operation, and a one-off inspection does not earn a permanent gate.

Keep each affected important module's briefing current at its package
documentation or entrypoint, written from the actual model and code, and link
wider architecture instead of copying it. A design proposal names where an
explanation belongs; writing it into source needs authorized implementation.

## Invariants live with their mechanism

Document and enforce a rule at its owner, usually the capability or command
boundary. A rule that exists only in prose leaves every writer free to break it.
State what must hold, where it is enforced and what breaks if it is violated.

For example: a subscription has at most one active plan, and changing plans ends
the old one in the same transaction. That rule belongs in
`subscriptions.change_plan`, not in the settings page, the admin tool and the
billing import separately; each of those calls the command. Only genuinely
system-wide rules belong at architecture level. Derive any whole-system index of
invariants from their owners rather than keeping a central duplicate, and let
tests point to the behavior's specification rather than a chapter listing tests.

## Shared Machinery and shared capability components

These are different responsibilities:

- **Shared Machinery** executes capability-neutral mechanics, such as a
  persistence skeleton, handler factory or hydration mechanism, with **zero
  capability-specific logic**. Each module declares its concrete queries,
  envelopes, contracts and error vocabulary; the machinery executes that contract
  and never generates or silently changes it.
- **Shared capability components** own genuinely common behavior, such as a UI
  interaction several screens use. The component owns the interaction; each
  consumer supplies its own data and wiring.

Location alone does not make something shared machinery. A stable order
page or a vehicle creation contract still belongs to its domain. A generic
repository base configured with each capability's queries is machinery. Two pricing rules that look alike but answer to different business
owners are not a shared component, and merging them couples decisions that
should change independently. For each adoption, compare the consumer before and
after: net complexity must go down per module, or the mechanism stays out with
its reason recorded at the design owner. Rejecting a mechanism never licenses
duplicating the same responsibility, and resemblance alone is no reason to merge.

If a capability honestly is plain CRUD, binding a suitable generic mechanism
directly is clearer than wrappers with no responsibility. Moving onto Shared
Machinery keeps contracts and observable behavior, reviewable as near-verbatim
moves; a behavior change is its own decision.

## Compose the parts around the guarantee

Group the logic that enforces one promise. Put independent choices behind
named operations. Keep the shared mechanism where its callers can find it.
Each part should be understandable on its own. At the point of assembly,
match units, identity, lifetime, ordering and failure semantics as relevant.
Check the assembled result. Two stages can pass local tests and still count
the same delivery twice. Trace both the next edit and the path an error takes.

> **Example · A probe fails and every check disappears.** Start in
> `monitoring/pipeline/run.py` for the rule that ends the run. Start inside
> `stages/website/` for an HTTP mapping error. A new provider should change
> its own stage and registration, leaving its peers alone.

If providers may fail independently, simulate one unavailable provider.
Check that its result stays unknown and its peers still report. If the run
depends on one common credential, failure there may correctly stop every
stage. Keep that decision explicit in the pipeline. Separate directories
cannot isolate work that still shares an exhausted connection pool.

Consequential language, framework, provider, security, persistence, protocol or
runtime choices are decisions of their own, not a by-product of the layout.
Consult current primary sources for them; when one needs dedicated research,
report it to the lead. Keep the accepted choice and rationale at the
repository's design owner, and never invent citations.

If **Puppeteer** is available, use it for substantial exploration of independent
capabilities or competing boundaries before loading the whole system into the
main context; scouts return current owners, contracts, evidence and
disagreements, and the main agent reconciles them. A known local change needs no
parallel architecture study.

## Check and deliver the design

Try one real change, a meaningful failure and the next likely extension.
For the order desk, locate the permission decision, trace a timed-out
cancellation and place a new shipment operation. Can a maintainer find
each owner without the original chat? Verify the actual wiring and public
boundary. Preserve the reason for a surprising boundary where a later
change might erase it.

If a change still scatters across unrelated files, duplicates policy or depends
on knowledge hidden in another module, revise the ownership. Deliver the
vocabulary, capability and dependency relationships, interface decisions, needed
briefings, reasons and open questions at the existing design owner, scaled to
the change, and return scoped answers to whoever loaded this method. A
design-only request does not launch a refactoring; if implementation is
separately authorized, use mechanical, compiler- and test-checked moves where
structure changes across the tree.

Supplementary upstream methods are credited in [NOTICE.md](NOTICE.md).
