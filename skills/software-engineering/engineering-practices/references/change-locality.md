# Change locality and fault containment

Use these two checks when a rule is scattered or a failure propagates. For
a broader trade-off, [compare arrangements](evolutionary-design.md) first.

**Can someone find the rule, change it once and explain what keeps working
when it fails?** Test each claim separately. A neat module can still exhaust
a shared pool. One large transaction can be exactly the right failure boundary.

## Find the responsibility before choosing a pattern

1. **Start with one promise.** Pick the next likely change and a neighboring
   case that must stay different. Follow the real entry, decision, writer,
   side effects and recovery. Predict where the change belongs before searching.
2. **Group by reason to change.** Put a rule and the state needed to enforce
   it together. Hide the choice behind a stable operation. Repeat inside the
   capability only where another decision has an independent reason to vary.
   Keep the shared mechanism small. Give each variant its own policy.
3. **Try the opposite cut.** Which two similar cases could diverge? Which
   seemingly separate steps must succeed together? Check imports, registrations,
   transaction boundaries and representative changes. Ignore bulk formatting
   and generated churn. A frequent joint edit can reveal a leaked rule.
4. **Compare the simplest arrangements.** Start with the existing code,
   a local move or a function. Charge each option for new forwarding,
   synchronization, mutable owners, failure paths and places to search.
   Keep the existing design if a different arrangement buys no real benefit.

[Parnas](https://doi.org/10.1145/361598.361623) motivates hiding a volatile
decision. [Co-change research](https://homepages.dcc.ufmg.br/~mtov/pub/2019-jss.pdf)
can suggest groups. [A study of maintenance tasks](https://doi.org/10.1002/smr.413)
found limited usefulness for many historical clusters. Inspect the reason
before treating a group as a boundary. A dependency graph can cross the folder tree.

## Example 1 · A scoreboard should survive a broken overlay

> **Promise** · Record a result once. A failed decorative animation may be
> reported and skipped. A rejected write must never appear as a win.
>
> **Temptation** · Register storage, animation and the scoreboard as three
> interchangeable observers. An exception in one callback can stop later
> callbacks. Moving each callback to its own file leaves that behavior intact.

| Symptom or change | Where to look first | What would disprove the design? |
|---|---|---|
| A rejected score appears | Match command and authoritative write | Any success notification before commit |
| A reconnect awards points twice | Result identity and commit rule | Replaying one result changes the score again |
| An animation breaks the scoreboard | Optional delivery boundary and error reporting | A throwing effect prevents the committed score from being shown |
| Opening a view twice doubles updates | Registration and disposal in the view lifecycle | A stale listener still reacts after closing the view |
| Add another visual effect | View composition and the new handler | Changing the scoring rule or adding another score writer |

**Smallest working arrangement** · Keep the required write explicit. Read the
committed score for the board. Give optional effects distinct identities and
guard their delivery individually if the contract permits. Report the failed
effect and result ID. Never swallow a required error or retry the write just
because a view failed. If the board must recover after a crash, specify how it
reloads durable state. An in-memory notification can be lost.

**Where this stops working** · A synchronous guard cannot contain a hang,
a process crash or a rejected promise that it never awaits. Bound work,
handle asynchronous failure at its owner and isolate scarce capacity when the
risk warrants it. Test saturation before claiming isolation. Compare a
[bulkhead](https://learn.microsoft.com/azure/architecture/patterns/bulkhead)
with [supervision](https://www.erlang.org/doc/system/sup_princ.html).
A restart policy must account for shared state and repeated effects.

## Which mechanism buys the boundary?

| Pressure | Candidate and job | Counterexample or check |
|---|---|---|
| One known consumer must succeed | Direct call with an explicit result | A bus hides who must answer. Can the caller tell that the operation failed? |
| Several local views follow one source | [Observer](https://www.dre.vanderbilt.edu/~schmidt/PDF/GoF.pdf#page=14) lets dependents vary independently. Locate attachment, delivery and removal. | Check who owns the subscription, ordering, re-entry and teardown. A subscriber need not be a class or globally enumerable. |
| Recipients vary independently of the sender | A [publish–subscribe channel](https://www.enterpriseintegrationpatterns.com/patterns/messaging/PublishSubscribeChannel.html) routes copies to subscriptions. | Inspect actual bindings, filters, replay, duplicates and offline delivery. A topic alone promises no durability. |
| A producer could overwhelm a consumer | A demand-aware [Flow subscription](https://docs.oracle.com/en/java/javase/18/docs/api/java.base/java/util/concurrent/Flow.Subscription.html) controls requests and cancellation. | Exercise a slow subscriber and in-flight work after cancellation. A callback name says nothing about backpressure. |
| Construction and configuration vary | A factory selects or assembles an implementation. [Factory Method](https://refactoring.guru/design-patterns/factory-method) lets subclasses vary creation. | A keyed registry of constructors can suffice. Verify the selected concrete instance and reject an unknown key. A direct constructor needs no hierarchy. |
| Behavior varies after construction | Supply a policy function or strategy to the stable operation. | Change one policy without duplicating orchestration. Keep one short branch when variation is fixed and local. |
| Only some transitions are legal | A state machine owns the current state, event, guards and permitted transition. [Statecharts](https://www.w3.org/TR/scxml/) add nesting or concurrent regions. | Send a late success after cancellation. Use nested states only for shared rules, parallel regions only for independent dimensions. |
| Several views disagree on a fact | Keep one authoritative write path. A [store and selectors](https://redux.js.org/style-guide/) can share projections and derive display state. | Reorder two replies. Check which revision wins. A view-local draft may need no store. A client projection cannot authorize a server write. |

## Example 2 · Choose language support by the next change

> A recorder accepts new vendor drivers, but its capture lifecycle is closed.
> Adding a driver should leave lifecycle rules untouched. Adding a lifecycle
> state should expose every transition that needs a decision.

- **Open family** · An interface, protocol or function can isolate a driver.
  Use an object when it owns a resource lifetime or protects mutable state.
  [Java's design account](https://www.oracle.com/java/technologies/object-oriented.html)
  explains encapsulation and polymorphism and credits earlier languages.
- **Closed family** · Exhaustive matching over a [Rust enum](https://doc.rust-lang.org/book/ch06-02-match.html)
  or a [sealed Java hierarchy](https://docs.oracle.com/en/java/javase/21/language/pattern-matching-switch.html)
  can reveal missing cases. A catch-all may hide the new decision. Test the
  actual transition rules as well.
- **Operational boundary** · Disconnect one driver. Can another still record?
  Check shared executors, locks and storage. Switching languages alone cannot
  give two drivers independent capacity.

## Prove the improvement

For a consequential rearrangement, compare the same change and failure before
and after. Name the rule owners touched, the unrelated edits avoided, the
symptom a maintainer sees and the outcome for an unaffected neighbor. Include
new wiring and recovery costs. Check the real public path and preserve deliberate
rejections. A smaller diff, a pattern name or fewer lines alone proves little.
If only the design was inspected, say which failure remains untested.

Use [pattern evidence](pattern-evidence.md) to record a verified relationship
and [runtime checks](runtime-and-performance.md) for a performance claim.
