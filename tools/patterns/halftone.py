"""Halftone sampler for the Stonehaven dot patterns.

Every pattern is sampled from the real mark (assets/img/stonehaven-mark.png), never from
hand-drawn curves. The 81x96 PNG is upscaled into three masks:

  LIGHT  the three bands (light blue pixels)
  DARK   the lens, the solid leaf on the right (dark blue pixels)
  HULL   the convex hull of the whole mark, i.e. the shield silhouette

Coordinates: "mark units" are the PNG's own pixels (u across 0..81, v down 0..96).
Each dot's radius is rmax * sqrt(coverage of the mask under its grid cell) * weight,
so a dot's area follows how much of the shape it covers.
"""
import math
from pathlib import Path

import numpy as np
from PIL import Image
from skimage import filters, measure, morphology, transform

ROOT = Path(__file__).resolve().parents[2]
MARK = ROOT / 'assets/img/stonehaven-mark.png'

R = 16    # hi-res pixels per mark unit
PAD = 4   # mark units of padding around the PNG

_im = np.array(Image.open(MARK).convert('RGBA')).astype(float)
_alpha = _im[..., 3] / 255
_green = _im[..., 1]


def _hires(m):
    m = np.pad(m, PAD)
    up = filters.gaussian(transform.resize(m, (m.shape[0] * R, m.shape[1] * R), order=3), sigma=R * .45)
    return (up > .5).astype(float)


LIGHT = _hires(np.where(_green >= 121, _alpha, 0))
DARK = _hires(np.where(_green < 121, _alpha, 0))
HULL = morphology.convex_hull_image(_hires(_alpha) > 0).astype(float)

# The three bands as separate masks: 1 middle, 2 inner (next to the lens), 3 outer
_labels = measure.label(LIGHT > 0)
BANDS = {i: (_labels == i).astype(float) for i in (1, 2, 3)}

# Shield outline: a 2.2-unit-wide ring along the edge of the hull
OUTLINE = HULL - morphology.erosion(HULL, morphology.disk(int(2.2 * R)))
SHIELD_CENTER = (40.5, 48)  # (u, v) center of the hull


def cov(mask, u0, v0, u1, v1):
    """Mean coverage of mask over the mark-unit box [u0,u1] x [v0,v1]."""
    x0 = int((u0 + PAD) * R); x1 = max(x0 + 1, int((u1 + PAD) * R))
    y0 = int((v0 + PAD) * R); y1 = max(y0 + 1, int((v1 + PAD) * R))
    h, w = mask.shape
    x0, x1 = max(0, x0), min(w, x1)
    y0, y1 = max(0, y0), min(h, y1)
    if x0 >= x1 or y0 >= y1:
        return 0.0
    return float(mask[y0:y1, x0:x1].mean())


def ss(x):
    """Smoothstep on [0,1], used for fades."""
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


def svg(W, H, groups):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{"".join(groups)}</svg>'


def group(color, opacity, dots):
    return f'<g fill="{color}" fill-opacity="{opacity}">{"".join(dots)}</g>'


def halftone(W, H, s, ox, oy, layers, step=10, rmax=3.4, weight=lambda x, y: 1.0, flip=False):
    """Mark drawn upright at scale s: mark unit (u,v) -> px (ox + u*s, oy + v*s).
    layers: [(mask, color, opacity)]. flip mirrors it horizontally."""
    out = []
    for mask, color, op in layers:
        dots = []
        for y in range(step // 2, H, step):
            for x in range(step // 2, W, step):
                w = weight(x, y)
                if w <= .01:
                    continue
                u = (x - ox) / s; v = (y - oy) / s; hs = step / 2 / s
                r = rmax * math.sqrt(cov(mask, u - hs, v - hs, u + hs, v + hs)) * w
                if r > .4:
                    dots.append(f'<circle cx="{(W - x) if flip else x}" cy="{y}" r="{r:.2f}"/>')
        out.append(group(color, op, dots))
    return svg(W, H, out)


def rotated(W, H, layers, cx, cy, uc, vc, s, deg, step=12, rmax=3.6, weight=lambda x, y: 1.0):
    """Mark rotated by deg around px (cx,cy), which maps to mark unit (uc,vc), at scale s."""
    t = math.radians(deg); c, sn = math.cos(t), math.sin(t); hs = step / 2 / s
    out = []
    for mask, color, op in layers:
        dots = []
        for y in range(step // 2, H, step):
            for x in range(step // 2, W, step):
                w = weight(x, y)
                if w <= .01:
                    continue
                dx, dy = x - cx, y - cy
                u = uc + (dx * c + dy * sn) / s; v = vc + (-dx * sn + dy * c) / s
                r = rmax * math.sqrt(cov(mask, u - hs, v - hs, u + hs, v + hs)) * w
                if r > .45:
                    dots.append(f'<circle cx="{x}" cy="{y}" r="{r:.2f}"/>')
        out.append(group(color, op, dots))
    return svg(W, H, out)


def shield_rings(W, H, s, cx, cy, rings, color, step=10, rmax=3.2):
    """Concentric shield outlines centered at px (cx,cy). rings: [(scale factor, opacity)]."""
    cu, cv = SHIELD_CENTER
    out = []
    for f, op in rings:
        dots = []
        for y in range(step // 2, H, step):
            for x in range(step // 2, W, step):
                u = (x - cx) / (s * f) + cu; v = (y - cy) / (s * f) + cv; hs = step / 2 / (s * f)
                r = rmax * math.sqrt(cov(OUTLINE, u - hs, v - hs, u + hs, v + hs))
                if r > .45:
                    dots.append(f'<circle cx="{x}" cy="{y}" r="{r:.2f}"/>')
        out.append(group(color, op, dots))
    return svg(W, H, out)
