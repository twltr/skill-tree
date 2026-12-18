# Resolve and report findings

## A worked review exchange

Fictional change: a cancellation screen and the refund status behind it.

```text
Finding 1 [P1, confirmed]: refunds/status.py:58 maps a provider timeout to
REFUNDED. The requirement separates pending from confirmed, and nothing confirms
the refund. A customer whose request timed out sees "refunded" and may never be
paid. Reproduced with the timeout fixture. Smallest fix: map the timeout to
PENDING and leave confirmation to reconciliation.

Finding 2 [P3, confirmed]: at 360 px the select's chevron touches its right edge
in the form's open state (screenshot attached). Other controls use the shared inset.

Question 1: refunds/client.py:30 retries on every exception, including 4xx
responses. Is a 409 from the provider ever retryable? Recommended answer: no;
retry only timeouts and 5xx.

Dropped before reporting: refund_status() can return None, but its only caller
treats None as pending (refunds/views.py:41).

Implementer: Timeout now maps to PENDING, with a behavioral test. 409 is not
retryable, so the client retries only timeouts and 5xx. The chevron uses the
shared inset. Revised build at <revision>.

Reviewer: Rechecked on <revision>. The new test fails on the old mapping and
passes on the new one; narrow and wide form states render correctly; the retry
change adds no new path. All three resolved. Not covered: live provider
behavior, which no stated check reaches.
```

The question tests a real uncertainty without declaring an unproven bug; the
dropped candidate did not survive checking, so it cost the implementer nothing.
Severity and confidence are stated separately, and the recheck names what it did
not cover.

## Ask when the reason is materially unclear

For a material question, state the observed choice, the requirement or evidence
in tension with it and what answer would resolve the concern. Ask only questions
whose prerequisites are settled, number them and give your recommended answer to
each, in a short exchange with the implementer; the implementer answers here,
not the human user, so do not start a full interview.

Evaluate the reply against evidence and consequences: accept a supported reason,
request a correction or record an unresolved disagreement. An obvious defect
needs no question round. Do not force unanimity by repeating arguments, or
escalate technical choices the agents can settle themselves.

## Record findings and verify corrections

Order findings by impact with a compact label:

| Label | Meaning |
|---|---|
| P0 | Blocks release: data loss, security exposure, broken build or core path |
| P1 | Urgent defect on a path users or operators will hit |
| P2 | Ordinary defect or unmet agreed requirement |
| P3 | Worthwhile minor correction |

A finding states its location, observed behavior, impact, evidence class and
the smallest useful correction or missing decision. Intentional behavior and
personal preference are not defects; unmet agreed UI or documentation
requirements are. Do not pad a review with speculative defects, rewrites of
taste or inventories of unaffected code. When nothing actionable is established,
say so and report the verification limits.

When remote posting is authorized, post code findings on the relevant PR lines when supported, and
cross-cutting or UI findings in the review body:

- One comment per distinct issue; an issue that recurs names its other locations
  instead of repeating itself.
- Offer a ready-to-apply suggestion only when applying it fully fixes the issue;
  otherwise describe the fix.
- Link code at the reviewed revision's full commit hash, so the link still shows
  the reviewed lines after later pushes.
- After a remote write, confirm the provider's result; a local draft is not a
  posted comment.

Record questions, answers, decisions, corrections and recheck results, linked
to the revision and evidence, even when agents also talk directly. Keep the issue
informed of material blockers or changed scope; the active plan keeps unresolved
conditions without copying the transcript.

Close with a clear outcome tied to the reviewed revision: changes required,
blocked on specified evidence, or reviewed with stated checks and limits. After
corrections, recheck the affected behavior and any newly exposed risk; an earlier
approval does not cover new edits. Resolve a discussion only once its
disposition and evidence are recorded.

For a confirmed defect, check what would let the same mistake slip through
again. A misleading name may need clarification, an ambiguous contract a
decision, or a missed boundary a better example. Recommend the smallest
effective correction. If the fix already closes that path, stop there.
