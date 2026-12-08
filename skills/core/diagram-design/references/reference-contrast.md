# Reference vs failed earlier output

Use these actual cropped visual examples of the **same** diagram. Images are comparisons, not source-of-truth network protocol documents.

**Reference crop (the density to aim for), supplied with the original skill:** `assets/reference-handshake-crop.png`

![User reference, compact three-way handshake](../assets/reference-handshake-crop.png)

**Earlier skill output — anti-pattern:** `assets/anti-pattern-handshake.png`

![Old over-labeled sequence diagram](../assets/anti-pattern-handshake.png)

## The key difference

- Reference: arrows and their directions/time order are dominant; two actors, three large labels and two API chips make the relationship recognizable without reading a paragraph.
- Old output: fixed paper background, article-style title/subtitle, container cards with redundant metadata, numbered badges outside the main exchange, and a long bottom success callout all compete with the arrows.
- Fix: tight artboard, transparent canvas, no embedded article heading/caption, only actor names, three message names, and two small endpoint chips. Let prose outside explain TCP reliability, OS ownership, and exceptions.
- The reference screenshot includes chat surface framing and prose outside the illustration. **Do not bake the chat frame, dark background or surrounding prose into the SVG.** An editable exported SVG cannot automatically reproduce native ChatGPT layout behavior merely by being an SVG file.

## Additional reference principles

- In the entropy screenshot, the only important image is eight adjacent position boxes in two states: one selected position, then eight possibilities. Typography communicates '1 vs 8' but does not replace this visual contrast.
- In packet encapsulation, colored segment widths, stacking and nesting explain encapsulation; labels name headers but a verbose paragraph sits outside the graphic.
- In endpoint communication, two object icons and bidirectional arrows carry the story. Ports/IP are identifiers, not card descriptions.

## Five-second test

View the graphic at its actual insertion width. Before reading surrounding paragraphs, can a reader answer *what moved, where, in what order, or what changed?* If the answer requires reading more than a couple of sentences inside the SVG, the SVG is overloaded. Delete, split, or move words outside.

## Form choice and placement

| Source material | Failed treatment | Better fit |
| --- | --- | --- |
| A local startup command and two independent HTTP checks | Repeat the command as a workflow. Connect it to two outcome boxes, leaving the shared address to float elsewhere. | Put the commands in the quickstart. Put a response specimen or small comparison beside the verification commands. Align each endpoint with its expected response and what it proves. Show the common address once. |
| A composition root builds an engine with injected collaborators and state stores | Route a wire around the page for each constructor argument. Equal cards flatten the engine, adapters and persistence into peers. | Use a UML component or package view that groups process boundaries, the runtime, collaborators and storage. Distinguish assembly from ownership. Draw a dependency only when its direction adds information, and place the endpoints on a shared axis. |

Inspect the figure without reading the labels. If the longest stroke gets noticed before the main component or comparison, move the elements, group relationships with the same meaning, or choose a different form. Extra bends cannot fix a misplaced element. A command reference can use a table, while a genuine network exchange still benefits from sequence arrows.

Align peers on a common reading axis. Use asymmetric placement when it separates a focal element from supporting details. For comparisons, align rows or use a shared scale for comparable values. Use a labeled time axis or a graph when position or magnitude carries the explanation. Let the subject determine the balance.
