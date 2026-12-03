# Paradigm brand and icons

## The mark (from v6.00)

The mark is a geodesic sphere: an icosahedron split into 80 triangles, lit from the top left, with thin white edges. It shows what Paradigm is about: meshes, triangles and light. It stands on its own, with no tile behind it, on light and dark grounds.

| File | Use |
|---|---|
| `mark.svg` | The mark (24 × 24 view box). Also inlined in the app as the `i-mark` symbol, and as the browser tab icon |
| `favicon-v6.svg`, `favicon-v6-32.png` | The home page's browser tab icon (SVG, with a 32 px PNG fallback) |
| `app-icon-v6-512.png`, `app-icon-v6-192.png` | The mark on a transparent ground, for installed apps (Windows, macOS, Android). The `v6` in the name makes installed apps pick up the new icon |
| `app-icon-v6-maskable-512.png` | Android adaptive icon: the mark at 62% on the dark ground `#0b0d12`, inside the safe circle |
| `app-icon-v6-180.png` | iPhone and iPad home screen: the mark at 76% on `#0b0d12` (iOS needs an opaque icon) |
| `icons-sprite.svg` | Every interface icon as an SVG sprite |
| `cube/` | The v3.00 to v5.17 mark (an isometric wireframe cube on a blue tile), kept for reference |

Colours: the mark's own blues (deep `#162268` to highlight `#bac9ff`). The interface accent is violet: `#9b8cff` in the dark theme, `#6a4ff0` in the light theme.

## Icon design rules

Every icon in the interface follows the same rules, so the set looks like one family:

1. **Grid:** 24 × 24, with the artwork inside 2 to 22 (a 2 px safe margin).
2. **Stroke:** 1.75 px, round caps and round joins. No other stroke widths.
3. **One colour:** interface icons (not the mark) draw in `currentColor`, so they take the text colour of whatever they sit in. That is why they follow Light, Dark, Red night and system themes with no extra work.
4. **Fills only for dots:** the only filled shapes are small "vertex dots", taken from the logo, and the half circle in the Appearance icon. Everything else is outline.
5. **Corners:** containers use 1.75 to 2.5 px rounded corners.
6. **No emoji or font symbols:** they render differently on every device and ignore the theme colours.

## Adding an icon

1. Add it to `ICONS` in `icons.py`, following the rules above, and give it a display name in `NAMES`.
2. Put the new sprite into the app with `sprite()` from `icons.py`.
3. Use it in the page with `<svg class="i"><use href="#i-NAME"/></svg>`, or from code with `ico('NAME')`.
4. Check it in all three themes before releasing.

Icon files carry `v6` in their names on purpose: browsers and installed apps cache icons by address, so a new design needs new file names to show up.
