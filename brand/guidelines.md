# Nux logo guidelines

The logo is a solid purple square with an N and a bar cut out of it. The bar comes from the old Nux logo, where it stood under the U.
The N and the bar are holes, so the ground shows through them.

## Colours

Nux has no palette file. The purple is the colour of the old logo (`#8938EC`). The light purple, the dark ground and the text colours are derived for this kit.

| Use | Ground | Mark colour | Contrast |
|---|---|---|---|
| Default | Light (`#ffffff`) | `#8938EC` | 5.5:1 |
| Default | Dark (`#14101f`) | `#b388f5` | 6.9:1 |
| App icon, avatar | Tile `#8938EC` | N and bar `#ffffff` | 5.5:1 |
| One colour, print | White | `#000000` | 21:1 |
| One colour, on a photo or a dark ground | Any dark | `#ffffff` | 18:1 on `#14101f` |

The rule is short:

- **On a light ground the mark is `#8938EC` or black.**
- **On a dark ground the mark is `#b388f5` or white.**

`#8938EC` on a dark ground has 3.4:1 only. Do not use it there.
The mark has one colour. The N and the bar are holes: do not fill them with another colour (the app icon is the one exception, see Files).

## Files

| File | Use |
|---|---|
| `svg/symbol-ink.svg` | Light grounds. |
| `svg/symbol-pale.svg` | Dark grounds. |
| `svg/symbol-white.svg`, `svg/symbol-black.svg` | One colour: photos, print. |
| `svg/symbol-pixel-ink.svg`, `svg/symbol-pixel-pale.svg` | Exactly 16, 32 or 48 px. Drawn on a 16 x 16 pixel grid: the edges are sharp. |
| `svg/favicon.svg`, `favicon.ico` | Browser tab. The mark is a tile already, so it has no extra tile. The SVG follows the browser theme. |
| `svg/app-icon.svg` | Full square tile with the N and the bar in white. The platform rounds the corners. |
| `svg/app-icon-rounded.svg` | Tile with rounded corners, for the README header only. |
| `png/avatar-512.png` | GitHub avatar. |
| `png/apple-touch-icon-180.png` | Apple touch icon. It has a solid ground on purpose. |
| `previous/` | The logo before the redesign. Do not use it. |

## Size and clear space

- Use the main cut from 40 px up.
- At exactly 16, 32 or 48 px (or a whole multiple) use the pixel cut. In the pixel cut the diagonal of the N steps one pixel a row.
  Do not show the pixel cut at other sizes, or large.
- Smallest size: 16 px.
- Clear space: keep free space of one quarter of the mark width on every side.

## Do not

- Do not round the corners of the mark. Sharp corners are part of the shape.
- Do not move the bar. It stays under the N, with a gap equal to its own thickness (16 units on a 200 grid, the lines are 28).
- Do not turn or mirror the N.
- Do not add a gradient, a shadow or an outline.
- Do not use a mark colour that is not in the table above.
- Do not put the name in a font and call it a wordmark. The logo has no wordmark.
