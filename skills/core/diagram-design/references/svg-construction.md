# SVG construction: compact visual explanations

This is a practical tutorial for building the compact TCP handshake shown in `assets/tcp-handshake.svg`. Load the actual SVG source while following the steps.

## 1. Define the coordinate system

```svg
<svg xmlns="http://www.w3.org/2000/svg"
     width="800" height="398" viewBox="0 0 800 398"
     role="img" aria-labelledby="handshake-title handshake-desc">
  <title id="handshake-title">TCP handshake</title>
  <desc id="handshake-desc">Client SYN, server SYN-ACK, client ACK.</desc>
  <!-- visual elements -->
</svg>
```

`width`/`height` establish a convenient default aspect ratio, while `viewBox` controls the internal coordinate space. `x` grows to the right and `y` grows downward. The visible SVG has **no page-colored background**. `<title>` and `<desc>` are accessibility metadata, not decorative text on the image.

## 2. Put actors far enough apart to see motion

```svg
<text x="146" y="32" text-anchor="middle">Client</text>
<text x="650" y="32" text-anchor="middle">Server</text>
<path d="M146 56 V357" stroke="#9CA8B0" stroke-dasharray="7 10"/>
<path d="M650 56 V357" stroke="#9CA8B0" stroke-dasharray="7 10"/>
```

The two vertical lifelines are a scaffold. Keep the visual field mostly open; a machine does not need a heavy rectangle.

## 3. Use paths for three movements

```svg
<path d="M146 118 L650 163" stroke="#397DA9" stroke-width="4"
      fill="none" marker-end="url(#arrow-blue)"/>
<path d="M650 190 L146 235" stroke="#0E8981" stroke-width="4"
      fill="none" marker-end="url(#arrow-teal)"/>
<path d="M146 270 L650 315" stroke="#397DA9" stroke-width="4"
      fill="none" marker-end="url(#arrow-blue)"/>
```

Create matching markers once in `<defs>` with IDs that exist and do not collide with other diagrams. Labels `SYN`, `SYN-ACK`, `ACK` should sit above the corresponding strokes without colliding. For ordered exchanges, slight diagonals can reinforce time progression; they are valid here even if architecture diagrams use orthogonal connectors.

## 4. Only two small API cues

Small chips marked `connect()` and `accept()` distinguish calling into the TCP stack from on-wire packets. Do not add an explanatory footer into the canvas saying what these do; explain that in the text alongside the SVG.

## 5. Class-based adaptive paint

The bundled default SVG contains semantic CSS classes with a light palette and a dark override:

```css
.f-ink { fill: #1C2936; }
.s-blue { stroke: #397DA9; }
@media (prefers-color-scheme: dark) {
  .f-ink { fill: #F1F4F6; }
  .s-blue { stroke: #4988B4; }
}
```

This follows the browser/OS `prefers-color-scheme` when honored by the SVG renderer. **It is not equivalent to inheriting a parent ChatGPT app theme.** For inline SVG in a host, prefer styling via the host's actual theme system; when using an external `.svg` in an `<img>`, use the authored light/dark variants if the site offers a manual theme toggle. Most raster/PDF converters render one static scheme; use the explicit variant appropriate to the destination.

The light and dark values for every semantic class are the `LIGHT` and `DARK`
tables in `scripts/build_examples.py`; take colors for a new figure from there
instead of sampling an example file.

## 6. Rebuild and test

From the skill folder:

```bash
python scripts/build_examples.py
python scripts/preflight_svg.py assets/tcp-handshake.svg
python scripts/visual_guard.py assets/tcp-handshake.svg
python scripts/export_svg.py assets/tcp-handshake.svg --format png --scale 2
python scripts/preview_themes.py assets/tcp-handshake.svg --dark assets/tcp-handshake.dark.svg --out handshake-preview.png
```

Open the composite preview. Check arrow direction, readable labels, no text collision, no white rectangle and natural space usage.

## 7. Exercise

Change the second arrow's label to `SYN + ACK` and shift its endpoints 15 SVG units downward. Verify that the label remains separated from the stroke. Then restore the correct original. If the label forces a long paragraph into the drawing, stop and move the explanation to prose.

## Make other figure types

- **Entropy:** 8 slot `<rect>` shapes per row, 1 selected `<circle>` on first row, all candidate circles on second. Keep all circles count-correct.
- **Packet encapsulation:** preserve blue payload identity, add only one new header/trailer per row; align segment widths to communicate composition.
- **Proportional parts:** compute each segment width as `total width × value / sum`; print the value beside the part's name. See `time_budget()` in `scripts/build_examples.py`.
- **Annotated formula:** one centred `<text>` per term at a fixed x, a three-sided bracket path beneath the term, the role label centred under the bracket. Do not rely on measured text widths; fallback fonts differ.
- **OSI:** 7 aligned colored bands and one short protocol exemplar per row; no visible title or prose in SVG.

Do not use SVG as an excuse to reconstruct an entire article out of `<text>` tags.

## Put the subject itself in the figure

A correct figure can still be lifeless: abstract nouns in identical boxes. The
reader understands faster when the figure contains the thing, not its name.
These are choices to weigh for every figure, not decoration to add.

- **Literal sample values.** Write `48 69 21` and `SGkh`, not "bytes" and
  "encoded text"; a real value lets the reader check the step
  ([base64-roundtrip.svg](../assets/base64-roundtrip.svg)).
- **Specimens.** Show the actual glyph, state or pattern with its code beneath
  instead of describing it ([quadrant-glyphs.svg](../assets/quadrant-glyphs.svg)).
- **Drawn quantities.** Let length or area carry a number and print the number
  beside it ([time-budget.svg](../assets/time-budget.svg)). Compute the geometry
  from the values; a bar that only looks about right is a false statement.
- **One accent.** Color the element the takeaway is about and leave its peers
  neutral ([login-routes.svg](../assets/login-routes.svg)). Color on everything
  marks nothing. Parts of a whole are the exception: each part is a subject and
  needs its own hue.
- **Chips and icons only where they separate peers.** A small tag or a simple
  drawn object earns its place when it tells two otherwise similar nodes apart.

Take sample values from the verified source or mark them as illustrative in
the surrounding text; an invented number that looks measured misleads.

## Formulas as figures

Running text gets its formulas from the destination's own math rendering. Draw
a formula when its *terms need pointing at*, or when the destination renders no
math at all (see [references/embedding-and-formats.md](embedding-and-formats.md#formulas)).
The figure adds what typeset math cannot: a bracket or color per term naming its
role, and where it helps, the behaviour the formula produces drawn beneath it.
[backoff-formula.svg](../assets/backoff-formula.svg) labels `cap`, `base` and `2ⁿ`
and shows the wait doubling until it meets the ceiling.

Set each term as its own centred `<text>` at a fixed x, so brackets stay under
their terms whichever fallback font renders the file. Hand-set only single-line
notation. Fractions, roots and stacked indices need a TeX-to-SVG renderer;
without one, rewrite the formula on one line or report the figure as open
instead of faking the layout with nudged text. Keep the formula as searchable
text beside the figure either way.
