#!/usr/bin/env python3
"""Build the Nux logo kit (concept 15: a square with an N and a bar cut out, colour Purple). Standard library only.

Edit the PALETTE block to change a colour, then run: python3 build_kit.py   (writes ../svg).

The mark is a solid square with an N and a bar under it cut out. The bar is the bar of the old Nux logo (it stood under the U).
The N and the bar are drawn from straight lines of equal weight (22 units on a 200 grid). Their block stands in the middle of the square:
the N is turned-symmetric, and the bar balances the weight, so the centre of mass is within 0.5 unit of the centre of the block.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'svg'
PALETTE = {
  'ink': '#8938EC',      # the purple of the old logo: the mark on light grounds
  'pale': '#b388f5',     # a lighter purple: the mark on dark grounds (6.9:1 on #14101f)
  'letter': '#ffffff',   # the N and the bar in the app icon and the avatar
}


def f(v):
  return ('%.1f' % v).rstrip('0').rstrip('.')


def poly(points):
  return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in points) + 'Z'


def n_outline(x, y, w, h, s):
  """The N as one outline, so that the even-odd rule cannot split it."""
  hw = s * 1.1
  ya = y + h * (w - s - hw) / (w - hw)
  yb = y + h * s / (w - hw)
  return poly([(x, y), (x + hw, y), (x + w - s, ya), (x + w - s, y), (x + w, y), (x + w, y + h),
               (x + w - hw, y + h), (x + s, yb), (x + s, y + h), (x, y + h)])


def rect(x, y, w, h):
  return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


# Main cut on a 200 grid, from 40 px up. N 108 x 88, lines 22, gap 16, bar 108 x 22. (The lines were 28 until 2026-11-27: the weight check
# against the other zoxon logos showed that the N was the heaviest letter.)
LETTER = n_outline(46, 37, 108, 88, 22) + rect(46, 141, 108, 22)
MAIN = rect(0, 0, 200, 200) + LETTER


def pixel_cut():
  """Pixel cut on a 16 x 16 grid for exactly 16, 32 and 48 px. Every coordinate is an integer, so every edge is sharp.
  The N is 8 pixels wide and 7 high, the stems are 2 pixels, the diagonal steps one pixel a row, the bar is 8 x 2.
  Rows are (from, to) spans of the hole."""
  rows = [[(4, 7), (10, 12)], [(4, 8), (10, 12)], [(4, 9), (10, 12)], [(4, 6), (7, 12)],
          [(4, 6), (8, 12)], [(4, 6), (9, 12)], [(4, 6), (10, 12)]]
  cells, y0 = [], 3
  for i, row in enumerate(rows):
    for a, b in row:
      cells.append(rect(a, y0 + i, b - a, 1))
  cells.append(rect(4, 11, 8, 2))
  return rect(0, 0, 16, 16) + ''.join(cells)


PIXEL = pixel_cut()
CRISP = ' shape-rendering="crispEdges"'


def svg(inner, root='', box='0 0 200 200'):
  return f'<svg xmlns="http://www.w3.org/2000/svg" {root}viewBox="{box}">{inner}</svg>\n'


def mark(d, colour, extra=''):
  return f'<path{extra} fill="{colour}" fill-rule="evenodd" d="{d}"/>'


def write(name, text):
  OUT.mkdir(parents=True, exist_ok=True)
  (OUT / name).write_text(text, encoding='utf-8')


ink, pale, letter = PALETTE['ink'], PALETTE['pale'], PALETTE['letter']
write('symbol-ink.svg', svg(f'<title>Nux</title>{mark(MAIN, ink)}'))
write('symbol-pale.svg', svg(f'<title>Nux</title>{mark(MAIN, pale)}'))
write('symbol-white.svg', svg(f'<title>Nux</title>{mark(MAIN, "#ffffff")}'))
write('symbol-black.svg', svg(f'<title>Nux</title>{mark(MAIN, "#000000")}'))
write('symbol-pixel-ink.svg', svg(f'<title>Nux</title>{mark(PIXEL, ink, CRISP)}', box='0 0 16 16'))
write('symbol-pixel-pale.svg', svg(f'<title>Nux</title>{mark(PIXEL, pale, CRISP)}', box='0 0 16 16'))
# Favicon: the mark is a tile already, so it has no extra tile. It follows the browser theme. The rules use #fav so they stay inside the file.
css = f'#fav path{{fill:{ink}}}@media (prefers-color-scheme:dark){{#fav path{{fill:{pale}}}}}'
write('favicon.svg', svg(f'<style>{css}</style><title>Nux</title>{mark(PIXEL, ink, CRISP)}', 'id="fav" ', '0 0 16 16'))
# App icon: a full square (the platform rounds the corners), the N and the bar in white. The rounded tile is for the README header only.
tile = f'<title>Nux</title><rect{{R}} width="200" height="200" fill="{ink}"/><path fill="{letter}" d="{LETTER}"/>'
write('app-icon.svg', svg(tile.replace('{R}', '')))
write('app-icon-rounded.svg', svg(tile.replace('{R}', ' rx="44"')))
print('wrote the kit to', OUT)
