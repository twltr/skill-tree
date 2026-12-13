# Skill Inventory

This inventory distinguishes repository-owned sources, reviewed external
snapshots and external catalog entries. A link is evidence of provenance, not a
claim that the latest upstream revision is installed locally.

Skills live in `skills/<group>/<skill>/`. Installation stays flat per client;
the groups mark ownership, routing and future packaging. Each entry starts with
the skill's type — core, domain, parent, flow or leaf — as defined in
the [README](README.md#five-types) and Skill Issue's
[architecture reference](skills/core/skill-issue/references/skill-architecture.md).

## Core skills

Cross-cutting methods on the agent's surface: delegation, skill authoring,
information economy, prose, explanatory figures and workspace context.
Judgment is a project-owned core method listed under
[project-owned skills](#project-owned-skills).

| Skill | Purpose and provenance |
|---|---|
| <img src="skills/core/diagram-design/assets/icon.svg" width="28" height="28" alt=""> [`diagram-design`](skills/core/diagram-design/SKILL.md) | **Core.** Explanatory diagrams for documents and standalone use. Adapted from Cathryn Lavery’s Diagram Design 2.6 (MIT) with the original Editorial SVG Diagrams method and benchmarks (MIT). [Provenance](skills/core/diagram-design/NOTICE.md). Implicit invocation enabled. |
| <img src="skills/core/minmax-tokens/assets/icon.svg" width="28" height="28" alt=""> [`minmax-tokens`](skills/core/minmax-tokens/SKILL.md) | **Core.** Repository-owned method for reducing unnecessary context and tool output without weakening verification. |
| <img src="skills/core/puppeteer/assets/icon.svg" width="28" height="28" alt=""> [`puppeteer`](skills/core/puppeteer/SKILL.md) | **Core.** Repository-owned delegation method for bounded tasks, shared-resource ownership and verified integration. |
| <img src="skills/core/skill-issue/assets/icon.svg" width="28" height="28" alt=""> [`skill-issue`](skills/core/skill-issue/SKILL.md) | **Core.** Repository-owned skill authoring, evaluation and review method, rebased on 2026-11-10 on Anthropic's Skill Creator: create–test–improve loop, progressive disclosure, triggering and description tuning, `evals/` cases, plus local router and composition rules and a `scripts/skill_graph.py` dependency audit. Earlier Matt Pocock and OpenAI influences remain; [sources and adaptation](skills/core/skill-issue/NOTICE.md) record the snapshots. All three source licenses are preserved. |
| <img src="skills/core/unslop/assets/icon.svg" width="28" height="28" alt=""> [`unslop`](skills/core/unslop/SKILL.md) | **Core.** Maintained adaptation of Pstack Unslop, Humanizer and Writing Clearly and Concisely. [Provenance](skills/core/unslop/NOTICE.md), pinned hashes and all three MIT licenses are preserved. Shared language rules for German and English; implicit invocation enabled. |
| <img src="skills/core/workspace-management/assets/icon.svg" width="28" height="28" alt=""> [`workspace-management`](skills/core/workspace-management/SKILL.md) | **Core.** Repository-owned workflow for provider-neutral, host-local Workspace context and AI-project bindings. |

## Writing

Good Writing is the implicit router; the specialists are explicit-only and
loaded by it. See the [writing family map](#writing-family-map).

| Skill | Purpose and provenance |
|---|---|
| <img src="skills/writing/commercial-writing/assets/icon.svg" width="28" height="28" alt=""> [`commercial-writing`](skills/writing/commercial-writing/SKILL.md) | **Leaf.** Own work from the same export (MIT). Evidence-grounded offers, sales arguments and commercial decisions. |
| <img src="skills/writing/customer-writing/assets/icon.svg" width="28" height="28" alt=""> [`customer-writing`](skills/writing/customer-writing/SKILL.md) | **Leaf.** Repository-owned method for external correspondence with customers and business partners. |
| <img src="skills/writing/good-writing/assets/icon.svg" width="28" height="28" alt=""> [`good-writing`](skills/writing/good-writing/SKILL.md) | **Domain.** Own work from the owner's 2026-09-23 export (MIT). Short common entry selecting the relevant writing specialist. |
| <img src="skills/writing/technical-writing/assets/icon.svg" width="28" height="28" alt=""> [`technical-writing`](skills/writing/technical-writing/SKILL.md) | **Leaf.** Standalone technical manuals, procedures and reference from verified specifications and source material, without assuming a codebase. [Scope and lineage](skills/writing/technical-writing/NOTICE.md). |
| <img src="skills/writing/knowledge-base-writing/assets/icon.svg" width="28" height="28" alt=""> [`knowledge-base-writing`](skills/writing/knowledge-base-writing/SKILL.md) | **Leaf.** Repository-owned method for a shared knowledge base in an Obsidian vault or OpenAI ChatGPT Pages and Spaces: entry, overview and subject pages, spec-like tables, figures, generated blocks, maintained in place. Formerly `workspace-writing`. |
| <img src="skills/writing/writing-fragments/assets/icon.svg" width="28" height="28" alt=""> [`writing-fragments`](skills/writing/writing-fragments/SKILL.md) | **Leaf.** Locally rewritten source scouting and selection method before writing: keeps evidence, context, uncertainty and figure candidates in a compact handoff. Originated in the same export adapting [Matt Pocock's Writing Fragments](https://github.com/mattpocock/skills/blob/main/skills/in-progress/writing-fragments/SKILL.md); its MIT license and attribution are preserved. Native implicit invocation remains disabled; Good Writing loads the method deliberately. |

## Software Engineering

These skills are maintained as part of this repository. Their primary source is
the owner's former global Engineering instructions and the revision decisions in the
joined `engineering-skills` Git history. Individual `NOTICE.md` files preserve
supplementary Matt Pocock attribution where applicable. Software Engineering is
the group's context router; every other skill in the group is explicit-only and
loaded through it, Road to Glory or Engineering Review, or called by name. See the [engineering map](#engineering-tree-map).

| Skill | Purpose and provenance |
|---|---|
| <img src="skills/software-engineering/all-or-nothing/assets/icon.svg" width="28" height="28" alt=""> [`all-or-nothing`](skills/software-engineering/all-or-nothing/SKILL.md) | **Leaf.** Complete an agreed replacement and retire the superseded owner. |
| <img src="skills/software-engineering/domain-modeling/assets/icon.svg" width="28" height="28" alt=""> [`domain-modeling`](skills/software-engineering/domain-modeling/SKILL.md) | **Leaf.** Locally maintained domain-language and naming method, adapted from Matt Pocock; keeps existing canonical owners and conditional structural handoffs. [Provenance](skills/software-engineering/domain-modeling/NOTICE.md). |
| <img src="skills/software-engineering/engineering-documentation/assets/icon.svg" width="28" height="28" alt=""> [`engineering-documentation`](skills/software-engineering/engineering-documentation/SKILL.md) | **Leaf.** Maintain numbered feature specs from decisions and evidence, an executable README, architecture and agent instructions. Uses visual explanations and ordered chapters. See [lineage and evidence](skills/software-engineering/engineering-documentation/NOTICE.md). |
| <img src="skills/software-engineering/engineering-practices/assets/icon.svg" width="28" height="28" alt=""> [`engineering-practices`](skills/software-engineering/engineering-practices/SKILL.md) | **Leaf.** Repository-owned decision criteria for architecture, configuration ownership, data, security, recovery, toolchains and delivery. Scaled to the actual project and change. [Source influences](skills/software-engineering/engineering-practices/NOTICE.md); current research belongs to State of the Art. |
| <img src="skills/software-engineering/engineering-review/assets/icon.svg" width="28" height="28" alt=""> [`engineering-review`](skills/software-engineering/engineering-review/SKILL.md) | **Parent.** Independent review of implementation, rendered UI and documentation, with traceable questions and corrections. [Source influences](skills/software-engineering/engineering-review/NOTICE.md). |
| <img src="skills/software-engineering/golden-comments/assets/icon.svg" width="28" height="28" alt=""> [`golden-comments`](skills/software-engineering/golden-comments/SKILL.md) | **Leaf.** Preserve design intent, system context and decision reasons beside source during ordinary implementation. |
| <img src="skills/software-engineering/improve-codebase-architecture/assets/icon.svg" width="28" height="28" alt=""> [`improve-codebase-architecture`](skills/software-engineering/improve-codebase-architecture/SKILL.md) | **Leaf.** Explicitly selected broad-to-fine architectural reassessment and planning handoff, adapted from Matt Pocock. [Provenance](skills/software-engineering/improve-codebase-architecture/NOTICE.md). |
| <img src="skills/software-engineering/marshmallow-tests/assets/icon.svg" width="28" height="28" alt=""> [`marshmallow-tests`](skills/software-engineering/marshmallow-tests/SKILL.md) | **Leaf.** Use boundary cases and mutation testing to prune redundant tests and verify retained protection. Track the test share including helpers. |
| <img src="skills/software-engineering/minmax-codebase/assets/icon.svg" width="28" height="28" alt=""> [`minmax-codebase`](skills/software-engineering/minmax-codebase/SKILL.md) | **Leaf.** Human-initiated structural and architectural improvement; preserves agreed capability. |
| <img src="skills/software-engineering/road-to-glory/assets/icon.svg" width="28" height="28" alt=""> [`road-to-glory`](skills/software-engineering/road-to-glory/SKILL.md) | **Flow.** Coordinate substantial work through living specs, versioned plans, conditional delegation, issues/PRs and separate implementation and documentation reviews. |
| <img src="skills/software-engineering/software-engineering/assets/icon.svg" width="28" height="28" alt=""> [`software-engineering`](skills/software-engineering/software-engineering/SKILL.md) | **Domain.** Context router and the implicit entry for code work: picks the role (implementer, orchestrator, reviewer, documenter) and loads its method pack. Engineering Practices, Golden Comments and Vertical Slices are explicit-only and loaded through it. [Trigger evidence](skills/software-engineering/software-engineering/NOTICE.md). |
| <img src="skills/software-engineering/state-of-the-art/assets/icon.svg" width="28" height="28" alt=""> [`state-of-the-art`](skills/software-engineering/state-of-the-art/SKILL.md) | **Leaf.** Repository-owned research method with problem-led discovery, current primary evidence, scoped alternatives and conditional agent challenge. [Provenance](skills/software-engineering/state-of-the-art/NOTICE.md). |
| <img src="skills/software-engineering/vertical-slices/assets/icon.svg" width="28" height="28" alt=""> [`vertical-slices`](skills/software-engineering/vertical-slices/SKILL.md) | **Leaf.** Make capabilities, coordinating mechanisms and participants visible through coherent modules and public boundaries. |

## Design

Design is a domain: only the `design` skill fires by itself and selects the
method by what is being made or judged. Explanatory figures belong to the core
skill Diagram Design; building the interface in code is software
engineering work.

| Skill | Purpose and provenance |
|---|---|
| <img src="skills/design/accessibility-review/assets/icon.svg" width="28" height="28" alt=""> [`accessibility-review`](skills/design/accessibility-review/SKILL.md) | **Leaf.** WCAG 2.1 AA audit of a design or page, adapted from Anthropic's design plugin 1.2.0 (Apache-2.0). [Provenance](skills/design/accessibility-review/NOTICE.md). |
| <img src="skills/design/design/assets/icon.svg" width="28" height="28" alt=""> [`design`](skills/design/design/SKILL.md) | **Domain.** Entry for design work: selects the method by what is made or judged — interface, design system, identity, motion, UX copy, handoff or review. The design leaves are explicit-only and loaded through it. [Trigger evidence](skills/design/design/NOTICE.md). |
| <img src="skills/design/design-critique/assets/icon.svg" width="28" height="28" alt=""> [`design-critique`](skills/design/design-critique/SKILL.md) | **Leaf.** Structured feedback on usability, hierarchy and consistency, adapted from Anthropic's design plugin 1.2.0 (Apache-2.0). [Provenance](skills/design/design-critique/NOTICE.md). |
| <img src="skills/design/design-handoff/assets/icon.svg" width="28" height="28" alt=""> [`design-handoff`](skills/design/design-handoff/SKILL.md) | **Leaf.** Developer handoff spec from a finished design, adapted from Anthropic's design plugin 1.2.0 (Apache-2.0). [Provenance](skills/design/design-handoff/NOTICE.md). |
| <img src="skills/design/design-review/assets/icon.svg" width="28" height="28" alt=""> [`design-review`](skills/design/design-review/SKILL.md) | **Parent.** Combines design critique and the WCAG 2.1 AA accessibility audit into one ordered list of findings. |
| <img src="skills/design/design-system/assets/icon.svg" width="28" height="28" alt=""> [`design-system`](skills/design/design-system/SKILL.md) | **Leaf.** Audit, document and extend a design system, adapted from Anthropic's design plugin 1.2.0 (Apache-2.0). [Provenance](skills/design/design-system/NOTICE.md). |
| <img src="skills/design/frontend-design/assets/icon.svg" width="28" height="28" alt=""> [`frontend-design`](skills/design/frontend-design/SKILL.md) | **Leaf.** Reviewed adaptation of [Anthropic's `frontend-design`](https://github.com/anthropics/skills/tree/2235be7c60b551f5de82ade908fd3816455afcda/skills/frontend-design) at commit `2235be7c60b551f5de82ade908fd3816455afcda`. [Local changes](skills/design/frontend-design/NOTICE.md); Apache-2.0 license preserved. |
| <img src="skills/design/gsap/assets/icon.svg" width="28" height="28" alt=""> [`gsap`](skills/design/gsap/SKILL.md) | **Leaf.** Repository-owned router around eight byte-preserved entrypoints from [GreenSock's official `gsap-skills`](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760/skills) at commit `aed9cfd3277740755f6bfc1155c7aa645403b760`. The manifest records each source hash; MIT license preserved. This is a standalone skill, not a plugin-managed installation. |
| <img src="skills/design/motion-design/assets/icon.svg" width="28" height="28" alt=""> [`motion-design`](skills/design/motion-design/SKILL.md) | **Leaf.** Reviewed adaptation of [LottieFiles `motion-design-skill`](https://github.com/LottieFiles/motion-design-skill/tree/b6606e101601ef027f01729a7289e97c329ad0cd/skills/motion-design) at commit `b6606e101601ef027f01729a7289e97c329ad0cd`. [Local changes](skills/design/motion-design/NOTICE.md); MIT license preserved. |
| <img src="skills/design/svg-design/assets/icon.svg" width="28" height="28" alt=""> [`svg-design`](skills/design/svg-design/SKILL.md) | **Leaf.** Locally maintained SVG design method for logos, icons, brand assets and website graphics. Includes eight technical references and a preview asset. The original installed files match an OpenData snapshot; [provenance and local changes](skills/design/svg-design/NOTICE.md), original hashes and MIT license are preserved. |
| <img src="skills/design/ux-copy/assets/icon.svg" width="28" height="28" alt=""> [`ux-copy`](skills/design/ux-copy/SKILL.md) | **Leaf.** Microcopy, error messages, empty states and CTAs, adapted from Anthropic's design plugin 1.2.0 (Apache-2.0). [Provenance](skills/design/ux-copy/NOTICE.md). |

## Extras

Shared leaves outside every tree: explicit-only, usable from any domain. Each
is a leaf whose root is the person who starts it, directly or after a routing
skill suggests it: Grilling interviews you, Grilling with Agents lets agents
question the lead, Wizard scripts the steps only you can perform.

| Skill | Purpose and provenance |
|---|---|
| <img src="skills/extras/grilling/assets/icon.svg" width="28" height="28" alt=""> [`grilling`](skills/extras/grilling/SKILL.md) | **Leaf.** Locally maintained adaptation of Matt Pocock's decision-tree interview. Native metadata disables implicit invocation. The complete skill, MIT license and [provenance](skills/extras/grilling/NOTICE.md) are included. |
| <img src="skills/extras/grilling-with-agents/assets/icon.svg" width="28" height="28" alt=""> [`grilling-with-agents`](skills/extras/grilling-with-agents/SKILL.md) | **Leaf.** Scouts question the lead and challenge its decisions. Every entry returns decisions, reasons and unresolved prerequisites without user questions; an existing plan owns the result. Native metadata keeps direct selection explicit. [Provenance](skills/extras/grilling-with-agents/NOTICE.md). |
| <img src="skills/extras/wizard/assets/icon.svg" width="28" height="28" alt=""> [`wizard`](skills/extras/wizard/SKILL.md) | **Leaf.** Snapshot of [Matt Pocock's Wizard](https://github.com/mattpocock/skills/tree/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/engineering/wizard) at commit `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`: generates an interactive bash script that walks a person through setup, credentials or a migration step by step. `template.sh` is byte-identical to upstream. Native metadata disables implicit invocation. MIT license and [provenance](skills/extras/wizard/NOTICE.md) are included. |

## Writing family

### Writing family map

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/writing-family.dark.svg">
  <img src="figures/writing-family.svg" width="860" alt="Good Writing routes to one of four explicit-only specialists; all require the core skill Unslop and may use the core skill Diagram Design; no specialist names its caller.">
</picture>

Good Writing is the only implicit entry: it prepares material through Writing
Fragments, then routes to exactly one specialist. The four specialists share
their outgoing edges, so the group stands for each of them. No edge leads into
the software engineering tree: code-owned documentation and source comments are
software engineering work.

| Line | Meaning |
|---|---|
| Thick blue | Router selects exactly one target |
| Solid teal | Required step whenever the target is available (Good Writing also applies Unslop to every route) |
| Grey dashed | Conditional: used only when the situation needs it, for example no source handoff yet or a figure that explains better |

Tinted nodes are implicitly invocable — Good Writing as the domain, Unslop and
Diagram Design as core skills; white nodes are explicit-only. The
editable sources are [`figures/writing-family.svg`](figures/writing-family.svg)
and its dark variant; the dependency counts come from
`skills/core/skill-issue/scripts/skill_graph.py`.

### Writing sources and composition

Good Writing, Commercial Director and Writing Fragments originated in the
user-supplied `writing-skills.zip` export, imported on 2026-09-23. Archive
SHA-256: `71bb4a17c423b91a779c1a7d060f23844d16508d3d98674be2e607cf19b74965`.
The [export manifest](skills/writing/writing-skills-export.json) identifies the
original 15 files, not the current adapted trees. Writing Fragments preserves its
MIT license and attribution; its local method now prepares material for writing
instead of running the original question-led fragment collection. Its native
metadata disables implicit invocation.

The 2026-10-09 revision replaces Good Writing's mandatory pipeline and reserved
director registry with a short router and four independent specialists.
`technical-writing` replaces Synopsis; `commercial-writing` replaces Writing
Commercial Director. Customer Writing and Workspace Writing own the former
business and Spaces references. The former names and references are retired
from the maintained source; historical export records keep their original names.

The 2026-12-08 revision renames Workspace Writing to `knowledge-base-writing`.
It now covers Obsidian vaults as well as ChatGPT Pages and Spaces and adds the
page patterns of a shared knowledge base; the previous package is archived.

The 2026-11-05 revision moves repository documentation to
`engineering-documentation`: README, repository AGENTS.md, code-owned SDK docs
and the ordered system book stay in one method with distinct responsibilities.
`technical-writing` now lives in General and owns standalone technical manuals,
procedures and reference material. Both retain the shared pencil and explicit
invocation policy. The previous complete packages are committed under `archive/`.

Good Writing is the default automatic router for the five writing specialists.
Commercial, Customer, Workspace, Engineering Documentation and Technical Writing disable implicit
invocation; they are loaded by the router, explicitly selected by the user, or
deliberately read by an authorized workflow for a scoped writing contribution.
Good Writing uses Writing Fragments for source preparation, scaled to the task.
Direct specialists reuse an existing handoff or prepare one without restarting
the router. Missing supporting methods have bounded, honest fallbacks.
Good Writing and every specialist use Unslop when available even when used directly, and
can call Diagram Design. Unslop and Diagram Design remain automatic.
Descriptions explain the task and intended outcome; `agents/openai.yaml` owns
the native invocation policy. Writing Fragments remains explicit-only. Policy
configuration does not prove an actual model invocation. Engineering Practices
and Golden Comments can call Engineering Documentation directly with their
existing evidence; a repository update need not wait for a separate writing request.
Knowledge Base Writing emphasizes hierarchical topic grouping and comparable tables.
For explanations, Engineering Documentation and Technical Writing favor
cohesive chapters with sections and anchors. Feature decisions have a
separate home in short numbered `specs/` files. Engineering Documentation
owns the format, evidence rules and size guidance.
Substantial independently useful guides can form topic folders; length or a new
module/role/pattern alone does not justify another Markdown file.
Explanatory figures replace the paragraphs they make unnecessary, with concise
text equivalents, necessary conditions and source anchors retained. It updates
legacy diagrams within an authorized revision.
Its documentation depth and shared fact ownership remain intact. The commercial
method retains evidence and decision rules. Duplicated language rules and
percentage-cut targets are retired. Unslop's
[notice](skills/core/unslop/NOTICE.md) owns the exact upstream revisions,
adaptation decisions and licenses. Humanizer and Writing Clearly and Concisely
are source material, not additional installed entry points.

The 2026-11-08 revision strengthens the connection from engineering decisions to
maintained explanations. Golden Comments preserves local design reasons and
system context while code is written. Vertical Slices exposes composition and
participant responsibilities without size or depth quotas. Engineering Practices
and Engineering Documentation retain named, source-backed pattern mappings;
the latter owns architecture navigation and operation, linking local rationale
instead of duplicating it. Good Writing remains the automatic writing router;
direct scoped workflow calls are explicit and native invocation policies unchanged.
The descriptions explicitly match ordinary source implementation, debugging,
refactoring and review. Their methods explain why named design traces should guide
future changes after conversation context is lost, including the interaction of
patterns and the assumptions that warrant reconsidering a decision. Selection and
correct application are verified separately; no comment quota or automatic-execution
guarantee is introduced.

The 2026-10-26 writing revision makes Unslop's prohibition on slogan-like
parallel phrasing explicit for paired and longer constructions, including
headings. Good Writing invokes its final wording check after the finished
artifact is assembled. Language rules remain owned by Unslop; routing and
invocation metadata are unchanged.

Diagram Design is the core owner for explanatory figures. The former Editorial SVG
Diagrams package was consolidated into it. The prior packages are preserved in
[archive](archive); the active package records both sources in its notice.

The writing skills preserve supported Cloud-normalized metadata. Their complete
packages reuse the original shared pencil icon for compact and large displays.
Their product list excludes `api`, which causes Codex CLI 0.159.0 and the Desktop
loader 0.162.0-alpha.2 to discard the whole metadata file and lose its invocation
policy. Verify both export parity and
native metadata loading after distribution. ChatGPT adds `api` back on export;
that host-generated product-list difference is the sole allowed exception to
local/Cloud equality. It does not change the matched invocation policies or method
content and must not be copied back into the Codex deployment.
The Pages plugin likewise remains host-managed. Each target host must expose
its own skill catalog and actual tools. A missing dependency is reported; no
skill is described as applied before its instructions have been read.

## Engineering tree map

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/engineering-family.dark.svg">
  <img src="figures/engineering-family.svg" width="760" alt="Adjacency matrix of 18 skills in tree order: the Software Engineering domain, its flow and parent, its leaves, the shared leaves and the core skills; a row references a column; only one Puppeteer boundary mention sits below the diagonal.">
</picture>

A row references a column. Rows and columns follow the tree: the domain, its
flow and parent (Software Engineering to Engineering Review), the leaves
(Engineering Practices to MinMax Codebase), the shared leaves (Grilling,
Grilling with Agents), then the core skills (Skill Issue to Puppeteer). In a
clean tree every mark sits above the diagonal; the tinted lower triangle holds
references that point up the tree.

| Mark | Meaning |
|---|---|
| Filled square | Required: listed in the skill's `skill-requires` |
| Outlined square | Conditional: loaded by role or situation, or a core hint |
| Cross | Points up the tree: the skill names a skill above it |
| Dot | Boundary mention only |

Regenerated on 2026-11-10 after the tree work, from the references
`skills/core/skill-issue/scripts/skill_graph.py` extracts. One edge points up:
a Puppeteer boundary sentence about Engineering Review. Engineering leaves name
only core skills; the domain, Road to Glory and Engineering Review route; and
the shared leaf Grilling with Agents is only suggested — by the domain, Road to
Glory and Engineering Practices — and loads nothing itself.

## Project-owned skills

These skills are linked here and maintained in their own repositories. Their
installed directories are deployment copies; do not vendor a second source into
the included collection above.

| Skill | Canonical source | Purpose and local binding |
|---|---|---|
| `judgment` | [`twltr/judgment`, `skills/judgment/`](https://github.com/twltr/judgment/tree/main/skills/judgment) | Neutral judge coordinating native defense and challenge teams for each claim, with multiple specialists per side as needed. Portable JSON/Markdown packages preserve evidence, uncertainty, actual assignments and subsequent review; no automatic single-agent fallback. Skill discovery and factual evaluation remain separate checks. |

## Intentionally outside this repository

- Other Matt Pocock workflows are omitted by choice.
- Codex system skills and skills supplied by plugins remain host-managed.
- `hatch-pet` remains a Codex-local specialist skill.
- `inkscape-mcp` is a plain MCP reference without valid skill metadata and is
  not treated as a distributable skill.
