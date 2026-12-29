---
name: chevron-spacing
description: >-
  Use when creating, modifying or reviewing any dropdown, select, combobox,
  disclosure row or button with a trailing chevron. OpenAI models, watch
  out for the recurring edge-hugging chevron mistake. Check the visible gap
  from the arrow to the inside of the border, even when the text already has
  padding. Trace the winning CSS or component rule and verify both directions.
metadata:
  skill-type: leaf
  skill-tree: design
---

# Chevron spacing

**Leaf skill.** Inspect a closed control before approving its layout.
OpenAI models, take a second look here. A perfectly padded label can still
leave the arrow pressed against the right border.

![A native arrow almost touches the border. The corrected arrow has a 16 px inset and its own clear space beside the text.](assets/inset.svg)

## Find the rule that paints the arrow

Inspect the shared control and its computed styles. Search for `select`,
`appearance`, `background-position`, `::after`, `inset-inline-end`, icon slots
and trigger padding. Check resets, compact variants and rules applied at narrow
widths. Identify the actual painter before changing spacing.

- A browser may place its native select indicator independently of text
  padding. Adding more right padding can move only the text.
- For a library icon, fix its slot or use the library's end-inset token.
  For a flex row, give the row inline padding, the label room to shrink
  and the icon a stable size. An inset already supplied by the row counts.
- For a custom indicator, reserve both the icon width and a text gap.
  Measure from the visible stroke to the inside edge. Include viewBox
  whitespace in the measurement. Match the field's leading inset or nearby
  controls. A starting point for regular fields is 14–16 CSS px at the
  edge and 8 px between the longest visible label and the icon.

## Native single-select example

Keep the native element, its label and its focus behavior. Wrap just the
control so a multiline label or validation message cannot move the arrow.
Scope the reset to this component. Use one indicator.

```html
<label for="interval">Interval</label>
<span class="choice">
  <select id="interval"><option>Every second week</option></select>
  <svg aria-hidden="true" focusable="false" viewBox="0 0 16 16">
    <path d="M1 5l7 7 7-7" fill="none" stroke="currentColor"
          stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
</span>
```

```css
.choice {
  --edge: 16px;
  --arrow: 16px;
  --gap: 8px;
  --line: 1px;
  display: block;
  position: relative;
  min-inline-size: 0;
}
.choice > select {
  display: block;
  box-sizing: border-box;
  inline-size: 100%;
  min-inline-size: 0;
  min-block-size: 44px;
  border: var(--line) solid currentColor;
  padding-inline: var(--edge);
  font: inherit;
}
.choice > svg { display: none; }
@supports (appearance: none) {
  @media (forced-colors: none) {
    .choice > select {
      appearance: none;
      background-image: none;
      padding-inline-end: calc(var(--edge) + var(--arrow) + var(--gap));
      text-overflow: ellipsis;
    }
    .choice > svg {
      display: block;
      position: absolute;
      inset-inline-end: calc(var(--edge) + var(--line));
      top: 50%;
      transform: translateY(-50%);
      inline-size: var(--arrow);
      block-size: var(--arrow);
      pointer-events: none;
    }
  }
}
```

In forced colors the native indicator stays visible. Adapt border and focus
tokens to the project. Exclude list boxes and multiple selects. In native UI
use directional padding and the existing icon slot. Preserve the full hit area.

## Verify the result

Render the smallest supported width, a long translated value, 200% text,
light and dark themes, and RTL. Check focus, disabled state and forced colors.
The arrow stays centered against the field, clears the border and the label,
and moves to the left in RTL. Click on the arrow and use the keyboard to
open and change the value. Report the owning selector, measured inset and
any browser or state you could not verify.
