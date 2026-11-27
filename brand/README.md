# Nux brand

The logo of Nux: a solid purple square with an N and a bar cut out of it.
Use `guidelines.md` for the rules. Use this file to find the files and to understand the choices.

## What is here

| Path | What it is |
|---|---|
| `svg/` | The logo files: colour for light and dark grounds, pixel cuts, one colour, favicon, app icon. |
| `png/` | PNG exports: avatar 512, Apple touch icon 180, the symbol from 16 to 1024 px. |
| `favicon.ico` | Icon with 16, 32 and 48 px, from the pixel cut. |
| `readme-header-light.svg`, `readme-header-dark.svg` | The README header as an image, one file for each GitHub theme. |
| `social-preview.png`, `social-preview.svg` | The GitHub social preview, 1280 x 640 px. The SVG is the source. |
| `guidelines.md` | Usage rules. |
| `preview.html` | The logo in real contexts. Open it in a browser. |
| `previous/` | The logo before the redesign (`logo.svg`). Kept, not used. |
| `scripts/` | `build_kit.py` builds `svg/`. |

## Quick use

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/readme-header-dark.svg">
  <img src="brand/readme-header-light.svg" width="520" alt="Nux: nano framework for UI components in TypeScript">
</picture>
```

- **GitHub avatar:** upload `png/avatar-512.png`.
- **GitHub social preview:** upload `social-preview.png` by hand (Settings, General, Social preview). GitHub has no API for it.
- **Favicon:** `svg/favicon.svg` and `favicon.ico`. Link the SVG first: it follows the browser theme.

## Rebuild

Change a colour in the `PALETTE` block of `scripts/build_kit.py`, then run:

```bash
python3 scripts/build_kit.py
```

`build_kit.py` needs only Python 3. The PNG files, `favicon.ico`, the README headers, `preview.html` and the social preview
come from the `design-logo` and `design-web-assets` skills of the `design` plugin.

## Decisions (2026-11-27)

This is a redesign. The old logo was the word NUX in purple (`#8938EC`) with a short bar under the U. It had no symbol for a favicon or an avatar.

**Kept from the old logo:** the purple, and the bar under a letter.

**Changed:**

- There is a symbol now: a square that works at 16 px and as an avatar.
- The letter is an N, the first letter of the name, cut out of the square. The old U stood alone in the word.
- The bar is as thick as the strokes of the N (22 units), and the gap is 16 units. The lines were 28 until 2026-11-27. A check of the line weight against the other zoxon logos showed that the N was the heaviest letter, so the lines were thinned to match the family (about 19 percent of the mark box).
- The N and the bar stand in the middle of the square. The N is symmetric, and the bar balances its weight, so no optical shift was needed.
- A pixel cut of the N for 16, 32 and 48 px: the diagonal steps one pixel a row.

**Colour:** Purple (`#8938EC` on light, `#b388f5` on dark). The old colour is the only brand colour. The light purple is derived.

**Not chosen, and why:**

| Concept | Reason |
|---|---|
| The wordmark NUX with an equal bar | No symbol for a favicon. |
| An X of four arms around a core, a cup with a dot, a square in a square | They do not carry the name, and read as a close icon, a magnet or a target. |
| A hexagon nut with a square core, a nut with the U and the bar, a nut with a square core cut from a tile | They carry "nut" and "nucleus", but they read as a hardware nut. |
| A nut ring with the U and the bar, a circle with the U | The ring is thin at 16 px. The circle reads as a smiling face. |
| The U and the bar in a square | The U is the closest to the old logo, but the N is the first letter of the name. |
| Two-colour versions (purple and slate, purple and white or black) | The purple tile with the letter as a hole is simpler, and one colour works on every ground. |

## Move to the new mark (done)

The project uses the new mark. The old logo is kept in `previous/logo.svg`.

| File | Change |
|---|---|
| `logo.svg` (project root) | Replaced by the new square (`brand/svg/symbol-ink.svg`), same path. |
| `Readme.md` | The picture header of `brand/` replaces the heading with the old word. It is aligned left. |
| `favicon.ico` | The project has no page, so none is needed. Use `brand/favicon.ico` and `brand/svg/favicon.svg` when a page appears. |

## Open checks

- Search for similar marks before public use. An N in a square is a common shape.
- Check the trademark "Nux" separately. The name is short and common.
- Check the favicon in a real browser tab, light and dark.
- Not tested: the shelf test next to other UI frameworks, the colour-blind view, the white version on photos, print.
- The app icon and the avatar fill the N and the bar with white. This is not a hole: the tile has no ground behind it.
- The mark has no wordmark. The README header and the social preview use plain system-font text, not outlines.
