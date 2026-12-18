# Runtime, performance and reliability

## What runs where?

| Constraint | What to establish before picking a mechanism |
|---|---|
| Device or host | Actual OS, architecture, memory, CPU, accelerators, battery, filesystem and supported installation path |
| Execution model | Process lifetime, startup, cold starts, deadlines, cancellation, parallelism and background restrictions |
| Network and geography | Offline periods, latency, throughput, metered traffic, data locality and dependencies that can become unreachable |
| Shared infrastructure | Quotas, burst limits, connection pools, noisy neighbours and the failure domain of a host or region |
| Support and cost | Who upgrades, debugs and pays for it? Compare idle capacity and peak cost at the expected workload. |

A small background task on a persistent host may outlive a request. Before
moving it to a short-lived invocation, establish who durably owns unfinished
work. Check the actual host's documented limits and observe a forced restart.

## Which limit binds?

1. **Define success in product terms.** A frame delivered on time, a search
   result usable by the visitor or a job completed before opening time. Identify
   the workload, relevant percentile or deadline, error tolerance and cost.
   Use [SLO guidance](https://sre.google/workbook/implementing-slos/) to
   distinguish a service indicator from its objective.
2. **Locate the constraint.** Observe traffic, latency, errors and saturation
   along the request. Compare CPU, storage, network, queue delay, lock waits,
   allocations and external calls where applicable. Start with the
   [USE method](https://www.brendangregg.com/usemethod.html) or the
   [SRE monitoring chapter](https://sre.google/sre-book/monitoring-distributed-systems/).
3. **Run a fair comparison.** Use the same input distribution, device,
   concurrency, warm-up, cache state and success criteria. Include peak bursts
   and recovery if they matter. Report variability. Confirm the user-visible
   result separately from a microbenchmark.
4. **Reconsider.** Which target is still missed? Which alternative moves that
   limit without transferring the cost to another team or failure path?
   Remove disposable experiments when their evidence is captured.

### Example 1 · A queue hides a slow renderer

> **Illustrative target** · Deliver a preview within two seconds of upload.
> The HTTP response now takes 80 ms. The queue still takes four seconds.

| Candidate | What would justify it? |
|---|---|
| More workers | Queue wait dominates and spare downstream capacity exists. |
| Change the renderer | Time inside the renderer alone exceeds the budget. |
| Different runtime | A representative profile isolates a runtime limit and a comparable trial retains output quality at lower total cost. |

Keep a trace from upload through delivery. A fast acceptance response cannot
establish that a preview arrived on time.
