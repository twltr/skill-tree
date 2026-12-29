# Advanced SVG Techniques

## Gradient Tips for Logos

- Use gradients sparingly. A logo should work in flat/monochrome first.
- Prefer 2-3 stops max. Complex gradients don't scale down well.
- Always provide a flat-color fallback version of gradient logos.
- Use `gradientUnits="userSpaceOnUse"` when applying the same gradient across multiple shapes to get a unified gradient rather than per-shape gradients.

## Let a shape become transparent

Keep the pigment and vary its alpha. This taper belongs to the sleeve itself.
The visible background can change without altering the SVG.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 64" color="#bc985a">
  <defs>
    <linearGradient id="sleeve" gradientUnits="userSpaceOnUse"
                    x1="58" y1="21" x2="109" y2="49">
      <stop offset="0" stop-color="currentColor"/>
      <stop offset="0.45" stop-color="currentColor" stop-opacity=".76"/>
      <stop offset="1" stop-color="currentColor" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <path fill="url(#sleeve)" d="M5 36Q32 0 67 15T118 46Q87 62 57 42T5 36Z"/>
</svg>
```

Choose the direction and length for each fold. An intentional hard outline
can stay solid. Redraw a cut-off contour first. Never put a mask, covering
rectangle or page-colored gradient over the illustration.

## When to Use Filters in Logos

Almost never. Filters are raster operations that:
- Don't scale cleanly at different sizes
- Increase rendering cost
- Add complexity to the SVG

If you need a shadow or glow on a logo, consider:
- Using a slightly offset duplicate shape with reduced opacity
- Applying the shadow via CSS `filter: drop-shadow()` on the container instead
- Creating the shadow effect with actual vector shapes

## SVG Transform vs CSS Transform

| Aspect | SVG `transform` attribute | CSS `transform` property |
|--------|--------------------------|-------------------------|
| Default origin | `0 0` (top-left of SVG canvas) | `50% 50%` (center of element) |
| Origin control | Via `rotate(angle, cx, cy)` parameter | Via `transform-origin` property |
| Priority | Lower (CSS overrides) | Higher |
| Animation | Harder (SMIL or JS) | Easier (CSS transitions/keyframes) |
| Units | SVG user units only | Supports px, %, em, etc. |

**When baking transforms into path data is better:** For distributed icons, flatten transforms into the path coordinates. This avoids rendering differences and makes the SVG simpler. Design tools do this on export. For dynamic/animated SVGs, keep transforms as attributes or CSS.
