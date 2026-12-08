---
name: good-writing
description: "Use whenever a task creates or substantively revises correspondence, commercial copy, shared notes, articles, reports or technical manuals. Route by reader and purpose. Documentation maintained with code and source comments are software engineering work, not a writing route; ordinary replies and wording-only fixes use Unslop directly."
metadata:
  skill-type: domain
  skill-tree: writing
  skill-requires: writing-fragments
---

# Good Writing

**Domain skill** for Writing. Requires: writing-fragments. If one is missing, stop and say this skill is incomplete without it.

Match preparation to the writing job. An ordinary conversational reply or local
wording fix uses Unslop directly with the brief and supplied text; fact-finding remains with the
actual task. Check the finished wording and preserved meaning without starting
a source-scouting or specialist workflow merely because the result contains prose.
For example, correcting a typo in a supplied sentence needs no fragment handoff.

For a document, correspondence or other writing artifact, infer the reader,
purpose, language, tone, facts and destination. Select useful evidence through
Writing Fragments, then route to the method that
owns the intended result. A rewrite that changes claims or purpose, or combines
sources, needs this preparation even when the final text is short. Preserve the
brief and protected content; pass them and the source handoff to the specialist
once. An explicit specialist choice wins. Ask the user only about a gap that
changes the meaning or permitted action.

Documentation maintained with code — a repository README, agent instructions,
architecture or SDK docs — and source comments are software engineering work, not
a writing route: they are verified against the code they describe. When such a
task arrives here, hand it back to the agent, which takes it into the software
engineering domain; do not load engineering methods from this router.

## Prepare the material first

If `writing-fragments` is available, deliberately load it from the host's
installed-skill lookup and read its complete method; its native policy is
explicit-only. This preparation applies to the routed writing work above,
scaled to the material. A source-heavy report may need bounded scouting and a
fuller handoff. If the brief is the only source, draft from the brief and state
any consequential evidence gap;
do not invent research or citations. The handoff preserves source locators,
qualifiers, uncertainty and any figure suggestion for the selected writer.
Writing Fragments returns to this workflow; it does not select a writer or call
Good Writing again.

If that supporting skill cannot be read, perform the bounded source selection
locally: retain purpose-relevant claims with their locators, context, qualifiers,
counterevidence and material gaps, then choose a useful prose or figure handoff.
State that Writing Fragments itself was unavailable; do not skip preparation or
invent sources. Reuse a current handoff already supplied by the task instead of
scouting the same material again.

**Example:** The user wants a customer told that a migration is ready but asks
for a maintenance window before scheduling. Route the message to Customer Writing;
its draft asks for the window and says the date will be confirmed before scheduling.
Run the finished draft through Unslop. Keep it a draft unless sending was requested.
This illustrates a route and result; use the supplied facts in real messages.

**Apply `unslop` to every writing task**, including explicit specialist choices,
when the skill is available. Load it once through the host's skill catalog and
returned path or read interface. It owns clear language, meaningful formatting
and protection against lost detail. If unavailable, preserve those requirements
in your own final check and report that Unslop was not applied.

| Intended result | Method |
|---|---|
| Customer or business-partner correspondence | `customer-writing` |
| Offer, sales copy, pitch or commercial decision | `commercial-writing` |
| Shared knowledge base or working notes in an Obsidian vault or OpenAI ChatGPT Pages and Spaces | `knowledge-base-writing` |
| Technical manual, product guide or reference maintained from specifications or other non-repository sources | `technical-writing` |
| Ordinary reply, quick wording fix or other prose | `unslop` and the reader's brief; no further route required |

Choose technical writing by the document's owner. Documentation owned by a code
repository, even an SDK's docs for external readers, belongs to the software
engineering domain; a vendor API manual based on published specifications uses
`technical-writing`. Missing code access remains an unresolved verification, not a
reason to write code-owned documentation through this router.

An explicit choice wins. Route by the text's job, not its source: a product pitch
based on code is commercial writing. For mixed tasks, select the needed methods
here and apply each only to its relevant part.

Good Writing is the default automatic router for writing work across the four
specialists. They disable implicit invocation and remain usable by explicit user
choice, this router, or a scoped deliberate call from another authorized workflow.
Technical Writing is directly callable for manuals. Automatic selection and deliberate workflow
composition are different routes. Resolve the selected name through the host's installed-skill
lookup and read its complete `SKILL.md` before applying it. In a filesystem runtime,
use the configured skill roots; in a flat installation the file is the sibling
`../<skill-name>/SKILL.md`. Absence from the automatic catalog alone does not mean
uninstalled. Pass the existing brief, apply the method, then return the finished
text to this task. Specialists never route back here. A directly invoked method
that discovers a scope mismatch may hand off once to the correct sibling; the
receiving method completes the task without routing again. A specialist selected
by this router returns a scope mismatch to the active caller instead of choosing
another writer.

Writing Fragments is a deliberate preparation dependency before the specialist
route, not another automatic router. Its explicit-only policy remains in native
metadata; this workflow deliberately loads it when writing is routed through Good
Writing.

Make the structure easy to see with the destination's supported formatting.
Across all routes, use `diagram-design` when available and a visual
explains relationships or behavior better. Pass the verified model, audience and
output needs; it owns diagram sources, design, export and visual checks. A short
reply needs no diagram. If it is unavailable, use a clear list, table or prose and
report the limit if a diagram was requested.

Check meaning, conditions, uncertainty, links and requested depth against the
source. After specialist work and artifact assembly, apply Unslop's final
wording check to the complete reader-facing result, including titles and headings,
when available. If it cannot be read, run its preservation and clarity checks yourself.
Text added by a renderer or another agent needs the same check. Reading Unslop
at the start does not complete this step. Revise failures before returning the
finished text; keep the language rules with Unslop rather than duplicating them
in each specialist. Artifact skills own native editing and render checks; a
draft does not authorize saving, sending, publishing or reorganization.

If a required skill cannot be read, name it and leave that method's completion
open while continuing independent preparation. Never claim it was applied.
A missing optional diagram may remain a list, table or prose; an explicitly
required diagram or write needs access or an agreed alternative. Do not install
dependencies or invent tool calls.
