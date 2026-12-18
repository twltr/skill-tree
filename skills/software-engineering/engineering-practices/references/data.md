# Data, consistency and lifetime

## Which fact has one authoritative owner?

| Question | Implication |
|---|---|
| What does a record represent? | Define identity, units, precision, time zone, ordering and meaning of missing, empty and invalid values before choosing types. |
| Which facts survive a restart? | Separate authoritative records, reproducible projections, caches and temporary work. Identify the source and cost of rebuilding each. |
| What has to change together? | Name the invariant across concurrent writers. Compare constraints, conditional writes, locks or transactions on the actual store. |
| What can a reader see during a failure? | Specify acceptable staleness, read-after-write behavior, unavailable operations and reconciliation after partition. A CAP label leaves these questions open. |
| Which storage model fits? | Compare lookup and write patterns, volume growth, retention, access controls, index cost, locality, restore time and available operations expertise. |
| What happens during migration? | Trace old and new readers, write ownership, backfill, validation, rollback limits, deletion and recovery. Verify a mixed-version interval. |

### Example 1 · Two buyers, one remaining seat

> **Invariant** · Only one confirmed reservation may own the last seat.
> A stale availability display may be tolerable. Two confirmations are not.

Run two attempts against the actual commit boundary. Check the persisted
reservations and the outcomes seen by both callers. If confirmation travels
asynchronously, test delivery after a timeout as well. A disabled button cannot
protect competing sessions. Inspect the store's isolation and conflict behavior,
for example [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
for the matching server version.

## Who may observe or change it?

- Trace the principal, tenancy, authority and allowed fields from entry to
  storage. Include derived views, search, logs, caches, exports and backups.
- Identify the trusted side of each boundary. Where do validation, permission
  changes, revocation and deletion take effect? Which stale copy could escape?
- Check the applicable policy and supported components. Verify current
  advisories for the affected versions, deployment and configuration.
- Exercise a permitted and a nearby denied case where exposure could change.
  Keep real secrets and customer records outside examples and test fixtures.

For recoverability, check an isolated restore against the business invariant.
[SQLite's crash tests](https://www.sqlite.org/testing.html) illustrate injecting
failure at different points. Match the method to the actual storage guarantees.
