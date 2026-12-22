"""Regenerates every dot pattern the site uses into assets/img/patterns/.

    python tools/patterns/build.py            # all of them
    python tools/patterns/build.py hero cta   # only some groups

Groups: hero, cta, claims, reinsurers, wordmark. See README.md for what each one is.
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from halftone import BANDS, LIGHT, ROOT, halftone, rotated, shield_rings, ss

OUT = ROOT / 'assets/img/patterns'
SOURCES = Path(__file__).resolve().parent / 'sources'

SKY = '#7FB7FF'        # color-brand/sky
BLUE = '#0F75E7'       # color-brand/blue
GREEN_300 = '#00D57B'  # color-green/300
GREEN_400 = '#008048'  # color-green/400


def save(name, content):
    (OUT / name).write_text(content)
    print(f'{name:36} {len(content):>8} bytes')


def hero():
    # Desktop: the three bands, right center. Dimmer across the navbar band, fading out at the bottom
    W, H, s = 760, 900, 11
    fade = lambda x, y: (.45 + .55 * ss((y - 80) / 180)) * ss((H - y) / 140)
    save('hero-bands.svg', halftone(W, H, s, W - 60 * s - 20, H / 2 - 48 * s, [(LIGHT, SKY, .12)], step=12, rmax=4.2, weight=fade))
    # Tablet down: the hero stacks, so the bands sit at the bottom and fade out upward
    W, H, s = 640, 760, 8
    fade = lambda x, y: ss((y - 260) / 260)
    save('hero-bands-mobile.svg', halftone(W, H, s, W - 60 * s - 10, H - 80 * s, [(LIGHT, SKY, .13)], step=11, rmax=3.8, weight=fade))


def cta():
    # Desktop: behind the button, fading out before the copy
    W, H, s = 380, 360, 4.2
    ramp = lambda x, y: ss((x / W - .34) / .36)
    save('cta-dots.svg', halftone(W, H, s, W - 60 * s - 30, H / 2 - 48 * s, [(LIGHT, SKY, .45)], rmax=3.0, weight=ramp))
    # Tablet down: a small crop in the bottom-right corner
    W, H, s = 240, 120, 3.2
    corner = lambda x, y: ss(1 - math.hypot((W - x) / 230, (H - y) / 115)) ** .6
    save('cta-dots-mobile.svg', halftone(W, H, s, W - 60 * s - 8, -40 * s, [(LIGHT, SKY, .45)], rmax=3.0, weight=corner))


def claims():
    # Desktop: six concentric shield outlines, shield centered in the asset; CSS puts that center on the right edge
    rings6 = [(1, .32), (1.5, .24), (2, .17), (2.5, .11), (3, .07), (3.5, .04)]
    save('claims-shield-outline.svg', shield_rings(880, 1040, 3.0, 440, 520, rings6, GREEN_400))
    # Tablet down: smaller, centered on the top-right corner
    rings5 = [(1, .32), (1.5, .24), (2, .17), (2.5, .11), (3, .06)]
    save('claims-shield-outline-mobile.svg', shield_rings(300, 260, 1.15, 300 - 40, 26, rings5, GREEN_400))


def reinsurers():
    # The mark's middle band rotated 90°: one S-wave across the three cards (1124 = container width).
    # Dots small on the left (readability), growing gently to the right
    W, H = 1124, 400
    grow = lambda x, y: .22 + .58 * ss(x / W)
    save('reinsurers-wave.svg', rotated(W, H, [(BANDS[1], GREEN_300, .17)], W / 2, H - 150, 29, 48, 12.8, 90, step=10, rmax=3.2, weight=grow))
    # Stacked cards (Tablet down): the whole wave fits each card's width
    W, H = 640, 260
    grow = lambda x, y: .22 + .58 * ss(x / W)
    save('reinsurers-wave-mobile.svg', rotated(W, H, [(BANDS[1], GREEN_300, .17)], W / 2, H - 95, 29, 48, 7.4, 90, step=8, rmax=2.6, weight=grow))


def wordmark():
    # "Stonehaven" in Public Sans, rendered at the footer's size and cropped to the container width
    # (sources/wordmark-mask.png, black type on white; the crop keeps the top of the word, so the page bottom cuts it)
    m = 1 - np.array(Image.open(SOURCES / 'wordmark-mask.png').convert('L')).astype(float) / 255
    h, w = m.shape

    def render(step, rmax, opacity, threshold, grid):
        dots = []
        for y in grid(step / 2 if grid is np.arange else step // 2, h, step):
            for x in grid(step / 2 if grid is np.arange else step // 2, w, step):
                cell = m[max(0, int(y - step / 2)):int(y + step / 2), max(0, int(x - step / 2)):int(x + step / 2)]
                r = rmax * math.sqrt(cell.mean())
                if r > threshold:
                    dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.2f}"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g fill="{BLUE}" fill-opacity="{opacity}">{"".join(dots)}</g></svg>'

    save('footer-wordmark.svg', render(8, 3.4, '.4', .45, range))
    # Mobile L down: coarser grid, so the dots stay legible at ~342px wide
    save('footer-wordmark-mobile.svg', render(18, 7.8, '.45', 1, np.arange))


GROUPS = {'hero': hero, 'cta': cta, 'claims': claims, 'reinsurers': reinsurers, 'wordmark': wordmark}

if __name__ == '__main__':
    names = sys.argv[1:] or list(GROUPS)
    for name in names:
        GROUPS[name]()
