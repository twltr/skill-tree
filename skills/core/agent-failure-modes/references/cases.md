# What should change the next action?

These accounts illustrate decisions. The applications below are fictional.
Use the [source notes](../NOTICE.md) to check what the reports establish.

## When feedback creates more work

### 1. Approvals · Inspect the starting change

[Theo's account](https://www.youtube.com/watch?v=z2m8RI1upl4&t=292s)
puts the change near 1,000 lines early on, about 6,000 before review and
roughly 10,000 at the end. He estimates about 3,000 from review. The counts
are approximate. Tests, translations and database migrations all contributed.

> **Fictional review.** An existing approval action needs to reject a second
> submission. Trace the existing write and race it with a second request.
> Keep a uniqueness constraint if the race requires it. Drop a new preference
> table and its translations if no supported choice uses them. Compare the
> retained patch with both the original and the previous round. Otherwise
> you can miss most of the growth.

### 2. ACP · Interrupt a loop without discarding the fix

The same speaker describes 581 changed lines growing to about 61,000,
including roughly 40,000 test lines. One adapter reportedly grew from
410 to 5,141 lines. These are warning signs. The original diffs are unavailable.

> **Fictional adapter.** The regression is one missing completion event on
> cancellation. Save the working version, reproduce that path and try a
> single cleanup owner. Check normal completion, cancellation and their
> race. If the smaller patch delivers twice in that race, reject it. A pile
> of passing cases for an invented extension point proves little about it.

### 3. SQLite · Triage by consequence

[SQLite's release account](https://sqlite.org/news.html) describes over
600 bug reports in two months. Its release-wide estimates include about
28,200 changed or added lines of test scripts and 5,500 in the core library.
These figures mix causes and include churn. They cannot establish net growth
or a cost per report.

> **Fictional import queue.** A rare supported import erases settings while
> dozens of reports describe odd spacing in unsupported input. If triage
> is in scope, reproduce the loss on a disposable copy. If the assignment
> covers only a keyboard shortcut, report the existing evidence, potential
> loss and any uncertainty. Leave further investigation to its owner. Group
> duplicate reports by cause before proposing changes.

## When a different move helps

### 4. TS Rust · Separate the measures

[Theo reports](https://www.youtube.com/watch?v=HQlk9RGx2dk&t=1044s)
a binary shrinking from 47.44 to 7.97 MB and a 48.6% reduction in full-suite
time. A separate speedup of up to 20× concerns warm runs. These results
describe different conditions. The account includes hours of agent work
and cannot isolate the contribution of a single model or technique.

> **Fictional CLI.** The owner accepts a 5% runtime increase for a 90%
> reduction in package size. Keep the candidate if equivalent inputs,
> behavior and mandatory limits check out. A strict cold-start deadline
> changes the decision. Measure cold starts on the target before declaring
> success. Preserve the smaller build while exploring the dominant cost.

### 5. Worktree · Follow the largest measured cause

In the [Neon account](https://www.youtube.com/watch?v=fpjDwg-1ATA),
a disk configuration reportedly explains 3.8 seconds of a 6.3-second gap.
The other 2.5 seconds remain open.

> **Fictional export.** A trace shows repeated loading dominates elapsed
> time. Confirm both reads can share the same snapshot. Reuse it and check
> output, freshness and time. A parser rewrite can wait unless a measurement
> implicates parsing.

### 6. Dashboard · Deliver through a working route

In the same account, a broken inline renderer prompted screenshots. A
renderer repair followed a separate request.

> **Fictional handoff.** For a static comparison, verify the labels and
> values in the image. For interactive filtering, exercise the standalone
> page and verify access. If the recipient lacks permission, keep delivery
> open. Do not silently publish the page.

### 7. README · Preserve relevant history

The account describes apparently obsolete status notes under dated headings.
The agent checked the context and left the historical entries alone.

> **Fictional review.** Two reviewers want a dated “export unavailable”
> entry removed. The release archive is accurate. Leave it alone. A current
> quickstart that sends users to a removed command is a separate finding.
> Check the current entry point and correct it if the assignment covers it.
