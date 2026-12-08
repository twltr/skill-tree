---
name: knowledge-base-writing
description: "Write, structure and maintain a team's shared knowledge base, such as an Obsidian vault or ChatGPT Pages and Spaces: entry and overview pages, subject pages with spec-like tables and diagrams, generated blocks beside hand-written text, and links to the owning sources. Follows the surface's rendering conventions. Native Page operations belong to the host's Pages skills."
metadata:
  skill-type: leaf
  skill-tree: writing
---

# Knowledge Base Writing

**Leaf skill** in Writing; reached through its domain or by name.

Use this method only when the user asks for it or a routing skill selects it.

A shared knowledge base is where a team looks things up: what exists, what it
does, where it stands and where the details live. Readers range from sales and
management to engineers and agents, and they skim. This method writes for that:
pages that answer one question each, tables that compare like with like, a
figure where structure matters, and a link to the owner when someone wants the
full detail. It covers **Obsidian vaults** and **OpenAI ChatGPT Pages and
Spaces**; below, "knowledge base" means either. It owns content, structure and
form, not host-local workspace maps or repository bindings.

**Example:** A team documents a product with six services. The entry page says
in one sentence what the product is and has a table "where to find what". An
overview page has one row per service with the same columns: purpose, latest
release, supported platform lines, datasheet, repository. Each service has its
own page: a lead sentence, a figure of its surface, a table of capabilities with
what the user gets from each, a table of its views, its limits, and a table of
every version with a link to where versions are maintained. The overview shows
only the latest version; the history lives on the service page.

## Read the base's own rules first

Before writing, read the knowledge base's entry page, its maintenance rules and
any agent instructions, such as `AGENTS.md` at an Obsidian vault's root, then the
target page. Local rules decide structure, terms and required fields; they win
over this method's defaults. Keep them where they are: do not copy a base's
rules, templates or locations into this reusable skill. If guidance is
inaccessible, say so rather than treating it as absent, and leave dependent
choices open.

Reuse the source-selection handoff you were given. Without one, select the
relevant material, qualifiers and gaps yourself, scaled to the task.

**Apply `unslop` when available**, including during direct use. Load it once
through the host's skill catalog unless already loaded. If unavailable, apply
this method's clarity and preservation checks and report that Unslop was not
applied.

## Cluster by meaning

Group the closest subjects, then name their common parent, like hierarchical
clustering. Group by the reader's question, not by matching words, date or
file format.

1. Identify the distinct subjects and which information belongs together.
2. Give each coherent subject a section or its own page. Split when it has its
   own reading path or needs its own link target; keep small related notes
   together.
3. Put orientation, shared facts and links at the parent; put subject-specific
   decisions, context and actions with the subject.
4. Link across clusters. Keep each fact at one owner instead of copying it into
   every branch.

## Shape the pages

| Page | Form |
|---|---|
| Entry page | One sentence on what the base is for. A table "area or page – what it holds". Short lists of the main items, such as customers or products. Rules for maintaining the base as a table "topic – how we do it". |
| Overview | One row per item with the same columns, showing only the current state, such as the latest release or status. A short table explaining the terms the columns use. Links to the detail pages. |
| Subject page | A lead sentence on what the subject is and who it serves. A figure when the subject has structure. Tables for what it can do and how it is presented. Limits and status. Full history and details below or linked. |
| Rules page | A table "topic – how we do it", one rule per row, short cells. |

Write capability tables like a specification for readers who buy or decide:
**capability – what the reader gets – technical names**. Group fine-grained
functions into capabilities the reader recognizes; put identifiers such as tool,
API or table names in their own column so the prose stays readable and the
mapping stays checkable. State limits plainly: proven only in a lab, planned,
off by default, needs configuration. Do not let a capability table imply a
release that has not happened.

Explain a term once, where readers first meet it, in a small table of term,
meaning and where it is maintained. Link to the owning source for depth, such
as a specification or tool list in a repository, with a short pointer like
"full tool list in the repository". Do not copy specifications into the base.

## Keep generated and hand-written parts apart

When facts come from a canonical source, such as a product model, a repository
or release tags, let a script write them into clearly marked blocks and keep the
hand-written explanation outside those blocks. Mark the blocks for the tool, not
for the reader, and record provenance as page properties. Never edit a generated
block by hand; change its source or its generator. Where hand-written text must
match a source, such as a capability table naming every tool, add a check that
reports the difference instead of trusting memory.

## Keep the base current

Retain useful tasks, decisions, reminders and context. This method imposes no
mandatory fields; local guidance or templates may. Code and infrastructure work
belongs in its repository: link its plan or issue instead of keeping a second
roadmap. Durable records stay with their owner; improving a page does not
authorize moving them.

For an authorized update, read the current content and reconcile in place.
Update existing statements; remove completed, obsolete or duplicate material
within the requested scope. Do not append recurring review reports or build
archive pages by default. Preserve manual edits. Missing evidence does not mean
finished, wrong or safe to delete; keep unresolved material visible.

## Use figures

Load `diagram-design` when relationships, flows or a subject's surface become
clearer visually; pass the verified model, reader and output, and let it own
sources, export and checks. In a knowledge base:

- One figure per subject page with one takeaway, embedded below the lead.
- Readable on light and dark themes, for example drawn on its own panel.
- No versions, counts or identifiers that change often inside the figure; they
  belong in the tables beside it.
- Keep the editable source with its owner and copy it into the base, so the
  copy can be refreshed rather than edited.

If `diagram-design` is unavailable, disclose that and use a list or table; an
explicitly requested figure stays open.

## Write for Obsidian

Obsidian vaults are Markdown folders read in the Obsidian app, often synced
through a shared drive. Unless the vault's guidance says otherwise:

- **No title heading.** Obsidian shows the file name as the note's title. A
  leading `# Heading` that repeats or rephrases it appears twice. Open with a
  sentence saying what the note is for, then use `##` sections. A name that
  needs a better title is renamed, not repeated as H1.
- **Metadata as properties.** Put tags, status and provenance in YAML front
  matter. `%% comments %%` show as grey text in live preview, so keep them for
  markers a tool needs.
- **Links by name.** Link notes as `[[Note]]`, sections as `[[Note#Heading]]`,
  and embed figures as `![[file.svg]]`. Keep file names unique in the vault so
  name links stay unambiguous. Inside a table, escape an alias pipe:
  `[[Note\|Label]]`.
- **Tables and lists by shape.** A table when entries share attributes, with
  short cells and no paragraphs inside them; a list for anything else. Use
  `> [!note]` callouts sparingly for a condition the reader must not miss.
- **Moves keep links only inside Obsidian.** Moving or renaming files on disk
  bypasses Obsidian's link updates. Check for path links first, then update
  references outside the vault, such as workspace maps.
- **Synced vaults.** Read a note right before changing it, write UTF-8 with LF
  line endings, and merge sync conflict copies instead of silently deleting one
  side.
- **Agent instructions.** One canonical `AGENTS.md` at the vault root, with
  `CLAUDE.md`, `GEMINI.md` or similar files that only point to it. Create or
  change them only within an authorized organization task.

## Write for ChatGPT Pages and Spaces

Map the logical hierarchy to the structure the host supports; do not invent
nested folders. Use the host-managed Pages writing, maintenance or organization
skill for native operations and verification. Change an existing Page structure
only within an authorized organization task.

## Save only the requested result

A chat draft or open page is not a write request. In an Obsidian vault, write
the Markdown files directly within the task's authorization. Before saving,
check topic ownership, links, conditions and protected manual content. Read back
the affected content to establish what was saved, and report any unsupported
operation precisely.
