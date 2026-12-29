# Skill Tree

A curated collection of agent skills for Claude Code, Codex, Kimi Code and
Gemini CLI, composed as **trees** rather than a flat list. Each skill is a
complete package — instructions, metadata, references, scripts, assets,
licenses and provenance — that works on its own, and the collection defines how
the skills route to each other so an agent loads only what a task needs.

- Find a skill, its type and its provenance in [SKILLS.md](SKILLS.md).
- See [how we decide what belongs here](#what-earns-a-place-in-the-tree)
  and [the research behind those choices](research/README.md).
- Open [Evaluations](evaluations/README.md) for the comparison history, test
  projects, setup and results. The [methods guide](evaluations/methods/README.md)
  explains how to measure selection, quality and cost. The [first study](evaluations/2026-12-18-engineering/README.md)
  includes offline replay and records which decisions survived testing.
- Read [AGENTS.md](AGENTS.md) before changing anything in this repository.
- The authoring method for new skills, including the full rules summarized
  below, is [Skill Issue](skills/core/skill-issue/SKILL.md) and its
  [architecture reference](skills/core/skill-issue/references/skill-architecture.md).

## The architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/skill-architecture.dark.svg">
  <img src="figures/skill-architecture.svg" width="840" alt="The agent starts in the middle with seven core skills and three domain trees; edges point only down or along the Road to Glory flow.">
</picture>

Picture a room. The agent stands in the middle. Around it are **core skills** it
can use anywhere, and **trees**, one per domain. A request enters a tree at its
root, which decides where in the tree the work belongs; the agent then moves
down that tree and nowhere else.

### Why trees

- **Routing can save context.** Only the roots and core skills compete for
  implicit selection. The engineering root exposes each method's selection
  cues so the agent can choose which full instructions to read. Whether the
  extra lookup pays for itself depends on the client and the task.
- **Flows define order and roles.** Multi-step work — especially with several
  agents — needs one place that says what happens in which order and who does
  it. The orchestrating agent follows the flow; delegates take single branches.
- **Leaves stay reusable.** A method that loads nothing and assumes no caller
  can serve any router, any flow, or a user who calls it by name.

The alternative this replaced was a mesh: in November 2026 the 30 skills formed 39
mutually referencing pairs, the three most important engineering methods were loaded in
none of 20 realistic coding requests in a trigger test, and a small task could
pull in half the collection.

### What earns a place in the tree?

**What would a capable agent miss without this skill?** Start with a task
where that omission matters. Try the smallest intervention first.
An import can pass every ordinary test while
silently discarding a malformed record. A reminder to replay inputs that
used to fail earns its place if it catches that loss. “Be thorough” gives
the agent no way to tell when it has done enough.

These are design guidelines for maintainers. Use the ones that bear on
the change. The [research notes](research/README.md) separate measurements,
field experience and our own judgments.

| Guideline | When editing this collection |
|---|---|
| **Make selection cheap** | Describe the decision, the signal to act and a nearby case that belongs elsewhere. Check what the agent actually sees. A menu entry proves discovery alone. |
| **Keep the first useful step close** | Put the decisive question, one worked example and a stopping point in the entry. Move specialized evidence behind a link that says when to open it. Keep detail that changes a decision. |
| **Give each method a distinct job** | Add another skill when it supplies a missing decision, capability or check. Let the router choose it. A useful pair may be worth loading together. A universal skill count would miss that distinction. |
| **Leave room for a simpler answer** | Show a case where the familiar pattern loses. Preserve a direct path for small work. Make clear what evidence would justify more process or a different design. |
| **Shape what gets copied** | When a mistake recurs, inspect the example, default or instruction that taught it. Fix that source. Retire a workaround once its reason has gone. Keep the hard case that caught the error. |
| **Compare the outcome and the cost** | Try the same input with the previous version and a new case it has never seen. Check guarantees, scope and the next edit, then compare time, tokens and extra reviewers. A higher invocation count alone earns no credit. |

**Example · Steering a codebase over time.** The [bonsai analogy](research/README.md#the-bonsai-analogy)
suggests guiding what grows, pruning competing paths and removing temporary
support once it has served its purpose. A new keyboard shortcut in a
timeline editor should move a clip with one undo step. [Engineering Practices](skills/software-engineering/engineering-practices/SKILL.md#evolutionary-design)
chooses the path future tools should follow.
[Improve Codebase Architecture](skills/software-engineering/improve-codebase-architecture/SKILL.md#assess-where-the-design-is-heading)
checks whether the examples and dependencies actually lead there.
[MinMax Codebase](skills/software-engineering/minmax-codebase/SKILL.md#prune-what-the-next-change-would-copy)
identifies a duplicate writer that can go and an old macro entry point that
must stay. These are complementary questions. This example adds no required
sequence, cleanup permission or automatic loading.

### Five types

| Type | What it is | Selected | Loads | In this profile |
|---|---|---|---|---|
| **Core** | Standalone method on the agent's surface, useful in any context | Implicitly | Nothing | Agent Failure Modes, Unslop, Diagram Design, MinMax Tokens, Puppeteer, Skill Issue, Workspace Management |
| **Domain** | Root of a tree; establishes the context and routes | Implicitly | Its children | Good Writing, Software Engineering, Design |
| **Parent** | Inner node that applies its children together | Through its domain or by name | Its children | Engineering Review over its lenses; Design Review over critique and accessibility |
| **Flow** | Runs steps left to right, with roles, inside a tree | Through its domain or by name | Coordinates the selected methods by role | Road to Glory |
| **Leaf** | Self-contained method with explicit selection | Through a routing skill or by a person | Nothing | Golden Comments, Customer Writing, Grilling, Grilling with Agents, … |

[Agent Failure Modes](skills/core/agent-failure-modes/SKILL.md) helps when
new evidence changes what deserves work. For example, a broken reporting
tool may still leave enough primary data to answer the question. Conflicting
primary records call for a targeted check. Routine steps need no extra review.

Domain, parent and flow skills are **routing skills**. A flow can
sequence the domain's selected methods through role handoffs. Every skill
has exactly one type.

**Selection decides the type.** Core skills and domain roots are eligible
for implicit selection. Parents, flows and leaves need explicit selection.
A router can select a specialist without the person naming it. A person can
also ask for it directly. The shared leaf Grilling is an exception to router
selection. The person starts that interview.

Good Writing selects the specialist for a reader's task. Software Engineering
first inspects the affected behavior and selects methods by consequence,
uncertainty and coordination needs. A reviewer can need different evidence
from an implementer, even on the same change.

### Why there is no core flow

A flow that stands on the surface and starts by itself sounds useful, but it
cannot exist, for three reasons that follow from each other:

1. **It could only use core skills.** A flow in `core/` that called skills from a
   tree would make core depend on that domain, and core must stand alone.
2. **Core skills cannot be put in order.** They fire by themselves whenever they
   apply. A flow that arranged them in steps could not hold its sequence; they
   would fire across it.
3. **A sequence needs steps that wait.** Steps that are only called when the
   flow reaches them are not core but leaves or parents, and a node that orders
   such children is the root of a tree — a domain.

So every attempt at a core flow turns into a domain: a process that should start
by itself is a domain whose routing runs a flow, or orders its children itself.
The repository shows the same rule: `core/` holds no routing skill at all, and
every flow lives inside a domain folder, below the one skill there that fires by
itself.

### How an agent moves

1. **Start in the middle.** Only core skills and domain roots are implicit;
   from the middle the agent may enter one tree or several.
2. **Go down.** A routing skill names its children; a child never names its
   caller and returns its result to whoever loaded it.
3. **Never cross trees.** When work in one tree needs another tree, the need
   goes back to the middle, and the agent opens the second domain itself.
4. **Do not reconnect branches.** When two siblings need the same child, their
   common parent loads it; when every tree needs it, it is core.
5. **Read flows left to right.** A lead coordinates dependent work and
   preserves necessary checks. Delegates take their assigned roles without
   restarting the sequence.

### Four walks through the profile

**A quick fix.** “Shipping should be free at exactly €50.” Compare the
existing rule with the cutoff and its tests. Correct the comparison and
verify the values around it. The direct path needs no new spec, planning
records or review ceremony.

**Substantial work.** “Add cancellation across ordering, inventory and
billing.” Settle refund behavior on timeout before designing recovery.
The lead coordinates dependent changes through Road to Glory. A reviewer
checks the change using both structural methods. Reconcile the accepted
behavior with tests, the spec and affected operating instructions before
closing the work.

**Two trees, one task.** "Update the README for the new event bus, and write a
customer email announcing it." The README is documentation maintained with
code, so the agent enters Software Engineering in the documenter role; the email
goes through Good Writing to Customer Writing. Neither tree calls into the
other. Both may use the core skills Unslop and Diagram Design, which the
agent applies from the middle.

**Choosing a test method.** An implementer and a reviewer can both use
Marshmallow Tests to decide whether any permanent check is warranted.
A label change can end with a rendered inspection. A stale account
showing another person’s data warrants a check across the switch.
To find out whether the suite catches a deliberately introduced fault, either
role can use Mutation Testing. The domain selects each leaf independently.

### Automatic engineering decisions

Start with the outcome in ordinary language. The [engineering entry](skills/software-engineering/software-engineering/SKILL.md)
contains the descriptions of the available methods. It compares alternatives
before loading their bodies. Treat the stages below as decisions, not a
requirement to produce twelve artifacts.

| Work | What happens |
|---|---|
| Understand and assess | Read the affected contract and callers. Check impact, reversibility, knowledge gaps and coordination. |
| Specify, scout and decide | Settle any changed promise, inspect options and gather evidence that could change the choice. |
| Plan and track | Use Road to Glory for dependent deliveries, coordinated rollout or recovery. Reuse existing records within authority. |
| Implement and verify | Keep ownership and reasons discoverable. Test the actual risk, including UI states where applicable. |
| Review | Request an independent check for substantial work or material risk. Review applies both architecture and simplification criteria. |
| Reconcile and complete | Compare the verified result with its promises, checks and explanations. Close only what the evidence supports. |

**Spend planning effort where a choice can still change.** A future
item usually needs an outcome, an owner and a blocker. An active plan
needs a credible next step and a way to prove it. Check a future constraint
now if today's choice could eliminate it.

| Method | Where it makes a difference |
|---|---|
| Software Engineering | Decide which work is active and which specialists can help. |
| Engineering Practices | Test competing designs on the same guarantees and failure cases. |
| [Puppeteer](skills/core/puppeteer/SKILL.md) | Bring in an independent alternative before a costly commitment, or split work that can progress independently. |
| Grilling with Agents | When explicitly started, let specialists question the lead in rounds and settle dependencies without interviewing the user. |
| Road to Glory | Coordinate active packages, dependencies, recovery and verified handoffs. |
| Engineering Review | Independently assess what the next owner will rely on. |
| Agent Failure Modes | Reconsider whether a new finding deserves work at all. |
| MinMax Tokens | Reduce repeated reading while preserving the evidence that matters. |

**Direct** handles local, low-risk work. **Standard** can use a spec,
technical comparison, research or review separately. **Coordinated** adds
the flow. For example, a small change to a public rule may need a spec
without a project plan. A staged migration can need a plan without changing
the rule.

Optional cues are ordinary text for one task. “Check this independently”
requests a reviewer. “Council 9” asks for separate first opinions with a
target of nine out of ten. A score cannot erase a defect or justify another
round by itself. “Deep” on a research question requests stronger scrutiny.
The host's invocation syntax varies. No command parser, hook, session state
or additional provider is required.

[Review depth](skills/software-engineering/engineering-review/SKILL.md#choose-depth-before-assigning-work)
depends on the decision and the evidence still obtainable. An isolated
experiment can stop at verified local results with a stated measurement gap.
A substantial delivery needs independent judgment. Both structural checks
apply, with separate deeper guides for deliberate simplification and
architecture planning. See the [comparison](evaluations/2026-12-18-review-depth/README.md)
and [sources](research/review-depth.md).

After changing a specialist's frontmatter description or the review parent's
required children, run `python3 scripts/engineering_catalog.py` with PyYAML
and commit the refreshed table. `python3 scripts/engineering_catalog.py --check`
detects drift. The shipped entry works without Python or runtime generation.

### Declaring types and dependencies

The [Agent Skills specification](https://agentskills.io/specification) has no
field for dependencies between skills; its `metadata` field is a free map of
strings. Each skill therefore declares its place in `metadata`:

```yaml
metadata:
  skill-type: parent
  skill-tree: software-engineering
  skill-requires: minmax-codebase improve-codebase-architecture
```

The agent reads the same facts in the first line of the body, after it has
chosen the skill, including what to do when a required child is missing: stop
and report the skill as incomplete rather than run it partially. Descriptions
stay free of both, because they decide selection. Humans see the type in the
catalog: every short description starts with it, as in
`Leaf: Complete replacements and model corrections`.

Dependencies are best checked when installing, not while working: an
installer should refuse a routing skill whose required children are missing
and report edges that point up or across trees. Packaging a whole tree
together, for example as one plugin, is the planned distribution unit.

## Status

The three domains have different selection mechanisms.

- **Software Engineering** is the sole implicit engineering entry. The
  [notice](skills/software-engineering/software-engineering/NOTICE.md) distinguishes
  the earlier role-based router's trigger measurements from the adaptive version.
- **Good Writing** routes to explicit-only writing specialists. It loaded on 19
  of 20 writing requests and 12 of 12 unseen ones, with no false positives
  ([its notice](skills/writing/good-writing/NOTICE.md)).
- **Design** selects Frontend Design, Design System, Chevron Spacing,
  Motion Design, GSAP, SVG Design, UX Copy, Design Handoff and the Design Review
  parent; five of these were adapted from Anthropic's design plugin (Apache-2.0).
  Before Chevron Spacing was added, the router without the plugin loaded on
  20 of 20 design requests and 12 of 12 unseen ones, with no false positives,
  against 12 of 20 for the previous implicit
  skills; the evidence is in [its notice](skills/design/design/NOTICE.md).
  Diagram Design is core.
- **Writing and Software Engineering** share no edges: code-owned documentation
  and source comments belong to Software Engineering.

Every skill declares its type in `metadata`, in the first line of its body and
in the prefix of its short description. No skill names its caller or a sibling
leaf, no edge crosses between trees, and shared leaves are only suggested.
`skills/core/skill-issue/scripts/check_tree.py skills` lists every remaining rule
finding; the installer refuses a collection with a missing type or required child. The [writing map](SKILLS.md#writing-family-map) and the
[engineering matrix](SKILLS.md#engineering-tree-map) show what is left;
`skills/core/skill-issue/scripts/skill_graph.py` measures it.

## Layout

The folders follow the selection rule, so a skill's place tells how it is
reached:

- **`core/`** holds skills that fire by themselves on the first level and shape
  behavior throughout a session. A core skill may serve several domains — Unslop
  is about prose and Diagram Design about figures, yet both apply in any
  context, so neither waits below a domain.
- **`writing/`, `software-engineering/`, `design/`** each hold one tree. Only the
  domain's routing skill fires by itself; everything else in the folder is
  reached through it or by name.
- **`extras/`** holds shared leaves: explicit-only skills that several domains
  can use, outside every tree, such as Grilling and Grilling with Agents. A
  person starts them; a routing skill may suggest one under a stated condition
  but never loads it.

The domain folders are also the planned packaging units: Writing, Software
Engineering and Design can each ship as one plugin; core and extras install as
plain skills.

```text
skills/core/                   Core skills: automatic, cross-domain
skills/writing/                Good Writing and its specialists
skills/software-engineering/   Software Engineering, its flow, parent and leaves
skills/design/                 Design, its leaves and the Design Review parent
skills/extras/                 Manually selected skills outside every tree
figures/                       Editable SVG maps of the collection, light and dark
research/                      Research and practitioner evidence for maintainers
evaluations/                   Dated comparisons, decisions and reproducible checks
archive/                       Complete previous package snapshots (ZIP + manifest)
```

Installation is flat: each client sees `<skill-root>/<skill-name>/SKILL.md`;
the folders above group ownership and routing, not installation paths.

## Using the skills

Copy a complete skill folder — never only `SKILL.md` — into your client's skill
root, for example `~/.claude/skills/` for Claude Code or `~/.codex/skills/` for
Codex. Install a routing skill together with the children it lists in
`skill-requires`. To cover every engineering route, install the complete
engineering family as siblings. The catalog describes optional methods even
when a local installation lacks them. Explicit-only skills declare that in
`agents/openai.yaml`
(`policy.allow_implicit_invocation: false`); for Claude Code, set
`disable-model-invocation: true` in the frontmatter of the installed copy.
Tools, MCP servers and accounts a skill mentions are not installed by copying it.
In Codex Desktop, type `$` in the composer to select a skill by name, for
example `$grilling-with-agents`. Its explicit-only policy controls automatic
selection. [Codex skill invocation](https://learn.chatgpt.com/docs/reference/slash-commands#use-a-slash-command)

### Check what the agent can actually see

A name in a menu proves discovery. For automatic selection, inspect the
initial model input in a fresh session. The domain entry should include its
authored description. A path alone loses the cues for a quick fix, a review
or an unfamiliar request. In a Codex CLI build with `debug prompt-input`,
compare the `software-engineering` entry with its frontmatter. In versions
with `features.omit_skill_descriptions`, setting it to `true` hid the text
in our [controlled check](skills/software-engineering/software-engineering/NOTICE.md).
Check the effective client and profile separately. Keep raw prompts private.

Then try a plain-language request without naming a method. Inspect what the
agent actually read and what it did. A boundary bug should reach the domain,
an existing rule and a distinguishing test. A request to change a lasting
rule should reach the spec method. A general explanation outside a project
should need neither. Report discovery, visible description, selection and
application separately. Seeing a specialist in the domain's table proves
only that the choice was available after the entry loaded.

### What should survive an evaluation?

Record substantive comparisons in [Evaluations](evaluations/README.md).
Preserve the previous version, the distinguishing case and the reason for
keeping, changing or removing an instruction. Carry forward failures as well
as successes. Keep skill packages free of run output. Remove the scratch
copies once the saved evidence has been checked from a clean extraction.

### What should survive a finished task?

A useful feedback loop leaves evidence where the next change will find it.
Suppose a provider accepted a shipment and the caller timed out. The spec
states that a retry must not create another shipment. One implementation
owner keeps the same request ID, a comment explains why it must outlive
the retry, and a test drops the reply after acceptance. An operational
guide earns its place if someone must reconcile an unknown external result.
The next review can exercise the same failure without reconstructing the
conversation. Reopen the choice if the provider guarantee changes.

Keep a second explanation only when it answers a different question.
Preserve existing evidence when it still proves the claim. A discovery
can justify a scoped correction to the work. It does not authorize edits
to global instructions, skill packages or personal memory.

## License

Original work in this repository — the skills that name no other source, the
documentation and the figures — is released under the [MIT License](LICENSE):
anyone may use, copy, modify, merge, publish and redistribute it, keeping the
copyright and permission notice. Each skill package carries its own license file,
so the terms travel with every installed copy.

When you reuse a skill, say where it comes from — "adapted from Skill
Tree's Golden Comments", "contains material from Matt Pocock's skills" — as
we do for every source below. Many skills are adapted from other people's work
and modified here. They keep
their original license beside a `NOTICE.md` that names the source and what we
changed:

| Skills | Source | License |
|---|---|---|
| Accessibility Review, Design Critique, Design Handoff, Design System, UX Copy | Anthropic design plugin 1.2.0 | Apache-2.0 |
| Frontend Design | Anthropic skills | Apache-2.0 |
| Skill Issue | Anthropic and OpenAI Skill Creator, earlier Matt Pocock influence | Apache-2.0 (see its notice) |
| Unslop | Pstack Unslop, Humanizer, Writing Clearly and Concisely | MIT |
| GSAP · Motion Design · SVG Design | GreenSock · LottieFiles · OpenData | MIT |
| Grilling, Grilling with Agents, Wizard, Writing Fragments, Domain Modeling, Improve Codebase Architecture | Matt Pocock | MIT |
| Engineering Review | Theo Browne | MIT |
| Road to Glory, Marshmallow Tests, Vertical Slices | Own work with adapted techniques from Matt Pocock | MIT (both notices) |

Good Writing and Commercial Writing are original work under MIT. Diagram Design
combines Cathryn Lavery’s MIT-licensed method with the repository’s original
Editorial SVG Diagrams method, also under MIT. [SKILLS.md](SKILLS.md) records
the provenance of every skill.
