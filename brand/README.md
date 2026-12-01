# Paradigm brand and icons

## App icon

The mark is an isometric cube drawn as a wireframe, with its front vertex highlighted as a solid dot. It shows the three things Paradigm displays (faces, edges and vertices) in one shape.

| File | Use |
|---|---|
| `app-icon.svg` | Master app icon: white mark on the accent tile, square full-bleed (iOS and Android round the corners themselves) |
| `app-icon-rounded.svg` | Same, with rounded corners, used as the browser tab icon |
| `app-icon-512.png`, `app-icon-192.png` | Android home screen and app stores |
| `app-icon-180.png` | iPhone and iPad home screen (`apple-touch-icon`) |
| `app-icon-32.png` | Small favicon fallback |
| `mark.svg` | The mark on its own, in the accent colour |
| `icons-sprite.svg` | Every interface icon as an SVG sprite |

Accent colour: `#3b5bdb` (light theme). In the app, the mark always uses the current theme's accent.

## Icon design rules

Every icon in the interface follows the same rules, so the set looks like one family:

1. **Grid:** 24 × 24, with the artwork inside 2 to 22 (a 2 px safe margin).
2. **Stroke:** 1.75 px, round caps and round joins. No other stroke widths.
3. **One colour:** icons draw in `currentColor`, so they take the text colour of whatever they sit in. That is why they follow Light, Dark, Red night and system themes with no extra work.
4. **Fills only for dots:** the only filled shapes are small "vertex dots", taken from the logo, and the half circle in the Appearance icon. Everything else is outline.
5. **Corners:** containers use 1.75 to 2.5 px rounded corners.
6. **No emoji or font symbols:** they render differently on every device and ignore the theme colours.

## Adding an icon

1. Add it to `ICONS` in `icons.py`, following the rules above, and give it a display name in `NAMES`.
2. Put the new sprite into the app with `sprite()` from `icons.py`.
3. Use it in the page with `<svg class="i"><use href="#i-NAME"/></svg>`, or from code with `ico('NAME')`.
4. Check it in all three themes before releasing.
