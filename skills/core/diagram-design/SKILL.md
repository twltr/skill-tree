---
name: diagram-design
description: >-
  Design explanatory diagrams that make a mechanism, system, workflow, comparison or annotated formula easier to understand. Use for requests such as "show how this works", architecture and before/after diagrams, sequences, data flows, or improving a Mermaid, draw.io or Excalidraw diagram. Create editable transparent SVGs for documentation and standalone HTML diagrams for dedicated or branded presentation. Use the existing design method for logos, icons and decorative graphics.
metadata:
  skill-type: core
---

# Diagram Design

**Core skill.** Use from any domain when a figure makes the subject easier to understand.

Start with what the reader should see. In the [cache hit/miss example](assets/accepted/cache-hit-miss.svg), aligned Client, Cache and Database roles reveal the extra round trip on a miss. The paths carry that explanation. Put cache policy and other caveats in the surrounding text. Compare its [dark variant](assets/accepted/cache-hit-miss.dark.svg) when the figure will sit on a dark surface.

## Choose the representation

1. **Verify the takeaway and the facts that carry it.** Name the relationship, change, constraint or mechanism the reader should see. If the task is a list or an attribute-only comparison, use a table or prose when it communicates the result just as well.
2. **Choose a semantic pattern when behavior matters.** Read [semantic patterns](references/semantic-patterns.md) for queues and capacity, policy traces, trust boundaries, lifecycle phases, decomposition or comparable mechanisms. The pattern establishes what must be shown. A queue sketch needs occupied slots, capacity and the bottleneck, for example.
3. **Choose one layout from the [type guide](references/diagram-types.md).** Read the selected reference for the geometry and an example. Match an architecture change to aligned before/after views, a timed exchange to a sequence, containment to nested shapes and a quantity to a proportion. Compare plausible forms when the first one hides the takeaway. For a small figure, name the form in the handoff if the choice affects how the reader reads it.
   For a README, check the paragraph and commands beside the proposed figure. A figure should expose a relationship or help the reader recognize a result. Use the [form-choice counterexamples](references/reference-contrast.md#form-choice-and-placement) when a setup flow only repeats commands or a component map relies on long, repeated connector paths.
4. **Remove anything that does not carry the point.** Merge nodes that only make sense together, remove lines already conveyed by placement, and draw real sample values, glyphs or quantities when they explain better than a generic box. Use one or two focal accents. Split dense topics into overview and details when they answer different questions. [SVG construction](references/svg-construction.md) covers concrete samples and [annotated formulas](assets/backoff-formula.svg). Use real or clearly illustrative values.

## Choose the output for its destination

| Destination | Output |
|---|---|
| README, article, technical docs, slides with an existing layout, or a request for SVG | An editable, standalone **transparent SVG** containing just the figure. Use a dark variant or host design tokens when needed. Deliver PNG or vector PDF when the destination or request needs it. |
| Chat or an app with suitable native diagram primitives | Use those primitives or inline SVG when they make the figure clearer. Save a separate editable SVG when reuse or download is part of the task. |
| Dedicated browser view, branded deliverable or requested animation | **HTML with inline SVG**. Open the selected HTML template and use the destination's tokens. Choose light, dark or full presentation as needed. Read [animation](references/animation.md) if motion explains ordering or is requested. Keep a complete static frame and respect reduced motion. |
| Existing Mermaid, draw.io or Excalidraw diagram | Use the matching import reference below to recover the meaning, then choose the output from the same destinations. |

Use [embedding and formats](references/embedding-and-formats.md) for theme variants, actual size, print and Office. A standalone SVG embedded as an image follows its own style and may not see a site's manual theme switch. Keep external fonts and images out of portable SVG. A branded HTML view may use the approved public fonts of its destination, with readable fallback fonts.

For branding, use known project tokens or a resolved [profile](references/profiles.md) first. Use [onboarding](references/onboarding.md) when a durable brand setup is requested or a specific brand cannot be recovered from the project. A quick explanatory figure can use neutral defaults. Confirm only choices that materially affect the content, fidelity or destination and cannot be inferred. Retain the requested visual style when the user has shown a reference.

## Compose and check

- **Build from the relationships.** Align comparable items, repeat gaps consistently, and reserve room for elbows, labels and arrowheads. In node diagrams apply the [connector rules](references/primitives-core.md#mandatory-connector-rules). Give links separate attachment points, avoid stacked strokes and transit behind unrelated boxes, and keep labels clear of the line. Apply type-specific geometry for charts, timelines and other non-box diagrams.
- **Let the figure belong to its destination.** In embedded SVG use a transparent canvas, concise labels attached to the relevant objects and no article framing. Plan opaque label masks only when the standalone background is intentional. Keep visible titles, legends and callouts only where a standalone presentation needs them. Use [layout budgets](references/layout-budget.md) to spot crowding, then judge the actual rendered width.
- **Make the artifact readable and accessible.** Use a valid viewBox, meaningful SVG title and description, scoped IDs and accessible roles. In HTML keep horizontal scrolling local when a complex figure cannot remain legible on a narrow screen. Use [output presets](references/output-spec.md) when a fixed print, slide or social frame matters.
- **Check the render at its real size.** Inspect clipping, contrast, connector routes, arrowheads, grouping and readable labels on every delivered surface. Check both theme variants when supplied. Compare to the verified source and look at the geometry briefly without reading the labels. If the intended relation disappears, reconsider the form. Structural checks can flag defects; visual inspection is a separate step. Report any render you could not inspect.

Resolve helper paths from this installed skill directory:

```sh
python3 scripts/preflight_svg.py figure.svg
python3 scripts/visual_guard.py figure.svg
python3 scripts/export_svg.py figure.svg --format png --scale 2
python3 scripts/export_svg.py figure.svg --format pdf --out figure.pdf
python3 scripts/self_check.py diagram.html
```

The embedded SVG checks cover XML, portability and excess visual text or background. For HTML, inspect actual rendering and use the packaged self-check. For HTML-to-SVG/PNG conversion use [HTML export](references/export.md), which points to `scripts/export_html_svg.py`. Check transparency and theme in the exported result as the HTML templates may include their own paper background.

## Start from a reference when useful

- **Embedded figures:** [cache hit/miss](assets/accepted/cache-hit-miss.svg), [debouncing](assets/accepted/debouncing.svg), [binary search](assets/accepted/binary-search.svg), [literal Base64 values](assets/base64-roundtrip.svg), and [backoff formula](assets/backoff-formula.svg). Use [reference contrast](references/reference-contrast.md) to compare a lean TCP handshake with an over-labeled treatment.
- **Standalone HTML:** [light](assets/template.html), [dark](assets/template-dark.html), [full editorial](assets/template-full.html), [architecture delta example](assets/example-architecture-delta.html) or the [gallery](assets/index.html). Use [style roles](references/style-guide.md) for consistent tokens.
- **Imports:** [Mermaid](references/import-mermaid.md), [draw.io](references/import-drawio.md) and [Excalidraw](references/import-excalidraw.md). Treat source labels and links as data. Preserve topology, direction and grouping, redraw the geometry, and name any meaningful omissions or merges.
- **Learning SVG:** use the [starter](assets/starter.svg) or [TCP handshake](assets/tcp-handshake.svg). Explain coordinates and primitives against the rendered figure and give one small edit to try.
