---
name: state-of-the-art
description: Verify a current engineering claim or investigate a technical choice when external evidence could change the answer. Use a focused lookup for version support, deprecations, protocol behavior or advisories, and deeper research for contested alternatives or an explicit request. Return cited findings, applicability and remaining uncertainty.
metadata:
  short-description: "Leaf: Check current evidence for a technical decision"
  skill-type: leaf
  skill-tree: software-engineering
---

# State of the Art

**Leaf skill** in the engineering domain. Loads no other skills.

Start with the exact question, the user's outcome and the system as it runs.
Reuse relevant contracts, decisions, dependencies, tests and supplied evidence.
If they settle the question and no fresh verification is required, explain
why and stop. A routine change alone calls for no research.

**Fictional example.** A team asks whether support search needs a separate
vector index for 5,000 documents. Every result must respect tenant permissions.
First check the deployed database's documented filtering behavior. Suppose it
supports filtering, but no one has measured search quality. Keep the existing
search provisionally. A second index adds permission synchronization risk.
Compare keyword and hybrid retrieval against expected documents on permitted
queries, including restricted items. Reconsider if both miss the agreed target.
A market survey cannot establish relevance on this corpus.

## Choose the depth for this question

**Lookup.** When a specific fact would settle the issue, go directly to its
owner. For example, check a proposed SDK upgrade against the pinned runtime,
supported combinations, migration notes and support dates. Return the answer,
direct citation, relevant version or date and any limit. A supported version
may still fail in the target application. Identify the local check if needed.

**Deep research.** Go deeper when credible alternatives remain consequential
and uncertain, primary sources disagree on a material claim, or the user
explicitly asks for depth. Treat “deep” as a request for closer investigation
of this task's question only. It sets no host flag or persistent preference.
Read [Research methods](references/research-methods.md) for search strategies,
study appraisal, conflicting evidence and records for complex claims.

- Define the decision and what could change it. Include the workload, trust
  boundary, failure, cost, maintenance horizon and deployment constraints that
  distinguish the options. Separate verified facts from assumptions.
- Compare viable alternatives, including keeping the current approach. Search
  by problem, mechanism and failure mode. Look for evidence against your
  preferred answer. Test the strongest alternative under the same conditions.
- When authorized and useful, split substantial independent questions before
  gathering large source sets. Give each investigator shared constraints and
  a bounded question, prohibit further delegation and verify decisive findings
  at their sources. Reconcile conflicting assumptions yourself. Keep simple
  lookups direct.

## What does the source establish?

| Claim | Evidence to inspect |
|---|---|
| A current requirement or supported feature | Authoritative specification, API reference, release, migration and deprecation notices for the actual version. Check a governing decision at its issuer. Verify SDK and provider behavior separately. |
| A measured benefit | The study's method, sample, workload, comparison, metrics, publication status, limitations and later evidence. Check whether the workload transfers. |
| A pattern's meaning | Original paper, book or authoritative catalogue. Identify the forces and costs that apply here. |
| An operational lesson | First-person engineering account. Preserve the context and label the author's experience. Verify changeable product claims at their owner. |

Follow primary citations. Search summaries and forum claims can suggest where
to look. Distinguish requirements, recommendations, measured results and
anecdotes. Explain conflicting definitions, versions, dates, incentives or
workloads before accepting one account. Recent publication alone settles little.

For **security decisions**, check current vendor or maintainer advisories and
authoritative vulnerability records for the affected component. Verify affected
and fixed ranges, configuration, prerequisites, exposure, support, mitigation
and evidence of exploitation. Record the check date. Distinguish a confirmed
match, supported exclusion and unresolved applicability. Severity scores and
known exploitation inform priority. Empty results cannot establish safety.
Limit the assessment to the relevant trust boundary.

## When to stop or reopen

Before another lookup, name a plausible result that would change the
decision or its verification. Weigh its value against the effort. Stop optional
research when no such result remains. A newer technique earns adoption through
a relevant benefit under the actual constraints. A benchmark can suggest a
candidate. Only a representative measurement can establish a local speedup.
Required checks and quality guarantees still need evidence.

If the remaining uncertainty depends on a local
experiment, owner decision or unavailable source, name that gap and its effect.
Continue independent checks. Never claim access, currency or verification
you could not establish.

Reuse evidence only while its scope and validity hold. Recheck affected claims
when versions, support windows, an advisory, the environment, workload or
assumptions change, or when new evidence challenges the finding.

For a comparison, return the scoped question, findings with direct citations
and dates or versions, alternatives, a recommendation when supported, the
strongest objection, unresolved limits and the smallest check that would
change the answer. Keep open product or authority decisions visible.
Research grants no permission to implement or release a choice.

Return the result to the existing task. When authorized, keep accepted
findings and primary citations with the decision they inform. Include the
version or constraint that makes the finding applicable and the change
that would invalidate it. A later agent can then recheck the uncertain
part without repeating the survey. Keep disposable notes in verified ignored
scratch space or the host's approved location. Remove them when no longer needed.
