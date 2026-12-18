# Where the next change lands

Four production examples inspected at the linked revisions. The trees are
selected paths. Follow the links to see the actual code. The proposed changes
are navigation exercises, not claims about the upstream projects' roadmaps.

## Two ways to grow

These examples adapt two design exercises. They show how the next change
selects a boundary. The production paths below illustrate related choices.

### Add a format with its own failure behavior

CSV output is one function. A signed PDF has templates, rendering and a
signing failure that must never produce an apparently valid unsigned result.

```text
exports/
  __init__.py          export(request) selects the format
  contract.py          accepted input, result and errors
  csv/
    export.py
  pdf/
    export.py          coordinates rendering and signing
    signing.py
    templates/
      report.html
```

Keeping `csv_export.py` beside `pdf/` would make size decide which format
gets a module. Give both the same address pattern. The CSV implementation
can stay one function. A common abstract class adds nothing here.

**Try the next change.** A new archive format bundles signed documents.
Add `archive/` when that work starts. Reuse the PDF operation through its
supported interface. Fail the archive if a required signature fails. The
archive owns the bundle, the PDF module owns signing, and CSV stays untouched.
Check that a failed signature cannot publish a partial bundle as complete.

### Add an operation to a scheduling screen

The list and detail views share one schedule. The server may reject a
cancellation if an assignment started after the page loaded.

```text
scheduling/
  schedule-page.ts
  assignment.ts
  routes/
    schedule.routes.ts
  list/
    assignment-list.ts
  details/
    assignment-details.ts
  api/
    list-assignments.ts
    get-assignment.ts
    cancel-assignment.ts
  rules/
    can-cancel.ts
  store/
    schedule.actions.ts
    schedule.effects.ts
    schedule.feature.ts
    schedule.selectors.ts
```

Follow the identity through the call. The page requests cancellation for one
assignment. The effect sends that ID to the cancellation endpoint. The local
rule controls the offered action. The server still owns the transition. On a
conflict, refresh that assignment and explain the rejection. A late reply must
not update whichever item happens to be selected now.

**Try the next change.** A reschedule operation belongs beside cancellation
in `api/`. Give it its own eligibility rule where the conditions differ.
Reuse the schedule state. If rescheduling later acquires a multi-step
availability search, reservation expiry and confirmation, keep that
lifecycle in a `rescheduling/` module with its own relevant roles. Neither
a giant API client nor an empty directory for a speculative workflow helps
the first change.

## Playwright · One launch path, different browser protocols

**Question.** A Firefox connection needs different handling. Where can you
change it without changing Chromium?

```text
packages/playwright-core/src/server/
  playwright.ts
  browserType.ts
  firefox/
    firefox.ts
    ffBrowser.ts
    ffConnection.ts
  chromium/
    chromium.ts
    crBrowser.ts
    crConnection.ts
```

[Playwright assembles the engines](https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/packages/playwright-core/src/server/playwright.ts#L60-L63).
The [common launch path](https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/packages/playwright-core/src/server/browserType.ts#L133-L142)
hands the transport to the selected engine. [Firefox](https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/packages/playwright-core/src/server/firefox/firefox.ts#L36-L58)
delegates connection setup to [FFBrowser](https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/packages/playwright-core/src/server/firefox/ffBrowser.ts#L44-L60),
which constructs its protocol connection. [Chromium](https://github.com/microsoft/playwright/blob/41a99d723a042d28b14f413bf5c13fea2d487f71/packages/playwright-core/src/server/chromium/chromium.ts#L183-L186)
connects through its own browser implementation.

Follow the symptom to its boundary. A Firefox protocol change belongs in the
Firefox module. A default affecting every launch needs the common path and
checks across engines. A new engine needs composition and a real integration,
not another protocol branch in every shared step. The root can contain
substantial code when that code owns a shared process.

## Medusa · Three operations called “cancel”

**Question.** When someone says “cancel”, which object changes state?

```text
packages/medusa/src/api/admin/orders/[id]/
  cancel/route.ts
  fulfillments/[fulfillment_id]/cancel/route.ts
  transfer/cancel/route.ts
```

| Target | Entry and decision |
|---|---|
| Entire order | [Order handler](https://github.com/medusajs/medusa/blob/ab7408ee5e785d0d77b32408bdd2cb30edb6cdf8/packages/medusa/src/api/admin/orders/%5Bid%5D/cancel/route.ts#L12-L38) supplies the order and actor to `cancelOrderWorkflow`. |
| One fulfillment | [Fulfillment handler](https://github.com/medusajs/medusa/blob/ab7408ee5e785d0d77b32408bdd2cb30edb6cdf8/packages/medusa/src/api/admin/orders/%5Bid%5D/fulfillments/%5Bfulfillment_id%5D/cancel/route.ts#L13-L31) supplies the order and fulfillment IDs to `cancelOrderFulfillmentWorkflow`. |
| Ownership transfer | [Transfer handler](https://github.com/medusajs/medusa/blob/ab7408ee5e785d0d77b32408bdd2cb30edb6cdf8/packages/medusa/src/api/admin/orders/%5Bid%5D/transfer/cancel/route.ts#L9-L20) invokes `cancelOrderTransferRequestWorkflow`. |

The order's [eligibility check](https://github.com/medusajs/medusa/blob/ab7408ee5e785d0d77b32408bdd2cb30edb6cdf8/packages/core/core-flows/src/order/workflows/cancel-order.ts#L77-L104)
rejects a completed order and requires existing fulfillments to be cancelled.
The workflow also coordinates [reservation and payment actions](https://github.com/medusajs/medusa/blob/ab7408ee5e785d0d77b32408bdd2cb30edb6cdf8/packages/core/core-flows/src/order/workflows/cancel-order.ts#L178-L195).
Changing an HTTP response and changing the cancellation policy therefore lead
to different files. The order's `cancel/` directory contains just `route.ts`.
The path identifies a real operation. The directory also participates in the
framework's routing convention.

For a new cancellation case, identify the affected entity, allowed transition,
failure and authoritative decision before deciding where to add a handler.
An unqualified `cancel(id)` would hide the distinction.

## Grafana · One API service, many independent endpoint groups

**Question.** Expiring a silence changes which alerts are actionable. Which
request and which cached views are affected?

```text
public/app/features/alerting/unified/api/
  alertingApi.ts
  alertSilencesApi.ts
  alertRuleApi.ts
  stateHistoryApi.ts
```

[The shared service](https://github.com/grafana/grafana/blob/3886757d6e73b72207b3417529538a5333368b37/public/app/features/alerting/unified/api/alertingApi.ts#L102-L110)
sets up request infrastructure. [Silence queries](https://github.com/grafana/grafana/blob/3886757d6e73b72207b3417529538a5333368b37/public/app/features/alerting/unified/api/alertSilencesApi.ts#L11-L38),
[rule operations](https://github.com/grafana/grafana/blob/3886757d6e73b72207b3417529538a5333368b37/public/app/features/alerting/unified/api/alertRuleApi.ts#L62-L85) and
[history](https://github.com/grafana/grafana/blob/3886757d6e73b72207b3417529538a5333368b37/public/app/features/alerting/unified/api/stateHistoryApi.ts#L1-L18)
register their endpoints on that service. The [expire operation](https://github.com/grafana/grafana/blob/3886757d6e73b72207b3417529538a5333368b37/public/app/features/alerting/unified/api/alertSilencesApi.ts#L84-L98)
issues the deletion and invalidates tags for silences and alerts. A new
silence operation has a natural neighbor and an observable consequence to test.
A change to common request behavior belongs at the service.

The mechanism is [RTK Query endpoint injection](https://redux-toolkit.js.org/rtk-query/usage/code-splitting).
Keep one cache owner where the rules are shared. Do not copy the React
mechanism into an Angular project. The transferable choice is how to group
operations and keep their effects visible.

## Django · When a shared base really earns its place

**Question.** How does an application pick a backend without teaching every
caller how PostgreSQL works?

The [connection handler](https://github.com/django/django/blob/75c356457b9c742933124e6dc2eb7422135c5c30/django/db/utils.py#L191-L197)
loads the configured engine and instantiates its `DatabaseWrapper`. Backends
share a [base wrapper](https://github.com/django/django/blob/75c356457b9c742933124e6dc2eb7422135c5c30/django/db/backends/base/base.py#L30-L40).
The [PostgreSQL wrapper](https://github.com/django/django/blob/75c356457b9c742933124e6dc2eb7422135c5c30/django/db/backends/postgresql/base.py#L180-L187)
binds backend-specific features, introspection and operations. The extension
point is the backend package, with a consistent name in each implementation.
Compare this with Playwright's explicit engine construction. A stable contract
can support either registration strategy. Follow the project's real lookup
mechanism before proposing a registry or another base class.
