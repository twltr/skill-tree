# Evolutionary design

**Which arrangement of the same responsibilities best serves the product
now, and what evidence would make another arrangement better?** A good
design leaves an affordable next move. Its parts can be understood and
checked in isolation. Their connections preserve the product's promises.

## Compare arrangements

| Move | Question to settle | Evidence worth collecting |
|---|---|---|
| Keep | What already works? What is the actual constraint? | A real caller, failing example, profile or recurring maintenance task |
| Regroup | Which rule, state and operations must be understood together? What changes independently? | Trace the next change, the second writer and the hidden assumption a caller must know |
| Reorder | Can work happen earlier, later, once, in batches or in parallel without changing meaning? | Compare output, ordering, resource use, cancellation and tail latency under the same load |
| Compose | Which assumptions does each part make? Who guarantees them? What still belongs to the whole? | A local example per uncertain contract and one assembled case that could break despite local success |
| Replace | Which requirement defeats the best smaller adjustment? | A bounded alternative, migration and reversal cost, and evidence on the intended platform |

Use only the moves relevant to the decision. A function, data representation
or changed order of operations may be enough. An internal module needs no
new public API, process, framework or separate test suite by default.

### Compare without a made-up score

1. **Protect hard constraints.** Reject a candidate that loses an invariant,
   accuracy, safety, compatibility or a required budget. Mark an unmeasured
   claim open. Distinguish a preference from a guarantee.
2. **Compare viable choices on the same scenarios.** Pick the dimensions
   that could change the decision. Examples include user-visible delay,
   throughput, memory, cost, operability, the next edit, ease of diagnosis
   and consequences of failure. Include transition and maintenance costs.
3. **Discard a dominated choice** when another is at least as good on every
   relevant dimension and better on one, within the accuracy of the evidence.
   If a real trade-off remains, use the product's priorities. Ask the owner
   when a consequential trade-off changes a promise or exceeds the mandate.
4. **Try to disprove the preference.** Use a different workload, boundary
   or next change from the one that suggested the design. Keep the current
   arrangement when the gain is too small to justify moving. Stop once more
   exploration is unlikely to change the decision. Verify the outcome.

## Guide growth over time

A bonsai grower guides a living branch, prunes competing growth and removes
the wire once it has served its purpose. In software, the direction comes
from a product promise and the way the system actually changes. A pattern
is useful while it makes that direction easier to follow.

### Example · One undo per edit in a timeline

> A drag previews dozens of positions. A keyboard nudge goes straight to
> its destination. Both commit one move. Undo must restore the exact
> previous position. Cancelling a drag must leave history untouched.

| Moment | What guides the next contributor | What would expose drift |
|---|---|---|
| Add keyboard movement | Keep the gesture in `timeline/input/`. Put the final position change and its history entry together in `timeline/edits/move`. Show that call in the simplest working example. | Would copying the example bypass undo or require a second history writer? |
| Add snapping | Calculate the destination in the snapping code. Pass the result through the same move operation. Let its existing contract do the work. | Snap, then undo once. Is the clip back at the position before the snap? |
| Retire the old drag writer | Check shortcuts, plug-ins and persisted macros. When authorized, remove the redundant write and its registration once the last consumer moves. Keep a required public adapter. | Replay an old macro. Check one committed move, one undo and no history entry on cancel. |
| Remove temporary support | During the migration a temporary check compared the two writers. Once the old writer is retired, remove the comparison and its flag. | Keep an independent check of the undo guarantee. Would a new writer that skips history still fail it? |
| Introduce collaborative editing | Reopen the assumption that one local history owns every change. | Can undoing my move erase another person's edit? Settle ownership before extending the old mechanism. |

If a bypass keeps coming back, find out why. A caller may lack an operation
it needs, the best example may still show the old path, or the boundary may
be wrong. Fix the cause within scope. When an important dependency keeps
creeping back, an existing boundary check can reject new violations while
the agreed migration retires old ones. Reassess the check when the contract
changes. A new directory, rule or recurring cleanup job needs its own reason.

## Example 1 · A waveform that lies at a cut

> A multitrack editor draws a waveform for a visible time range. It must
> show even a single short peak. Scrolling should stay smooth on long
> recordings. The old renderer scans every visible sample on every redraw.

**Separate the parts.** The timeline maps pixels to half-open sample ranges.
The audio reader retrieves samples for a recording revision. A summary
returns the minimum and maximum of a nonempty range. Rendering places those
extrema in the correct column. Keep rounding and revision identity explicit.

| Arrangement | Benefit to check | Cost or failure to look for |
|---|---|---|
| Scan samples directly | Simple reference result, no index build | Repeated work during a wide scroll |
| Precompute fixed blocks | Reuse completed blocks between views | A partial block can leak a peak from outside the selection |
| Combine summaries at several scales | Fewer blocks to visit for a wide view | Extra storage, rebuild work, invalidation after edits |

**The composition rule.** Adjacent ranges of the same revision can combine
their minima and maxima. Use cached blocks only when wholly inside the
requested range. Scan partial edges or use finer exact summaries. Define the
empty-range behavior separately. Combining two averages would also require
their counts. Different summaries have different contracts.

**Local check.** For samples `[9, 1, 2, 7]` the two block summaries are
`(1, 9)` and `(2, 7)`. Both are correct. A request for `[1, 3)` must return
`(1, 2)`. Blindly combining both valid blocks returns `(1, 9)`.

**Whole-system check.** Place one spike just outside the viewport. Scroll
one sample, zoom and edit that spike while an old result is in flight.
Compare rendered columns with the direct scan for the current revision.
Measure cold open, frame time under repeated scrolling, peak memory and edit
cost on the target device. A faster wrong column is a failed candidate.

**When the choice changes.** Short clips may need only the scan. Repeated
navigation through long recordings may justify an index. A live capture
with frequent corrections changes the cost of rebuilding it. Keep the
reference calculation available as a test oracle where it earns its cost.
These are hypotheses until measured.

## Which question remains?

- **Finding a rule or containing a failure** · [Change locality and fault containment](change-locality.md)
- **Finding an established solution for a particular pressure** · [Pattern families and evidence](pattern-families.md)
- **Choosing a module, process or service** · [Architecture and scale](architecture.md)
- **Deciding whether a performance gain is real** · [Workload and measurement](runtime-and-performance.md#which-limit-binds)

[Fowler](https://martinfowler.com/articles/designDead.html) discusses evolution through feedback.
[Parnas](https://doi.org/10.1145/361598.361623) explains decomposition by hidden decisions.
[SEI on composition](https://www.sei.cmu.edu/library/classifying-architectural-elements-as-a-foundation-for-mechanism-matching/)
distinguishes connecting parts from aligning their semantics.
[ATAM](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/)
informs scenario selection. [PerOpteryx](https://publikationen.bibliothek.kit.edu/1000031151/153422698)
illustrates multi-objective architecture search. This practical comparison
requires neither a formal proof nor an optimization tool.
