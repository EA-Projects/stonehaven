# Dot patterns

These scripts generate the halftone dot patterns in `assets/img/patterns/`. They are a local tool and are **not ported to Webflow**. Only the SVGs they produce are uploaded.

## The rule

Every pattern is sampled from the real mark, `assets/img/stonehaven-mark.png`. No curve is drawn by hand. The waves are the mark's own bands, and the shield outlines follow its own silhouette. The idea behind the dots: each dot is a risk, and pooled together they form the shield.

## Run

```sh
python3 -m venv .venv
.venv/bin/pip install -r tools/patterns/requirements.txt
.venv/bin/python tools/patterns/build.py              # every pattern
.venv/bin/python tools/patterns/build.py reinsurers   # one group
```

The output overwrites the files in `assets/img/patterns/`. If nothing changed in the scripts, the files come out identical, so `git status` shows no changes.

## What each group makes

| Group | Files | Source | Where it's used |
|---|---|---|---|
| `hero` | `hero-bands.svg`, `hero-bands-mobile.svg` | The three bands (`LIGHT`) | Hero background |
| `cta` | `cta-dots.svg`, `cta-dots-mobile.svg` | The three bands | CTA banners, behind the button |
| `claims` | `claims-shield-outline.svg`, `claims-shield-outline-mobile.svg` | Shield outline (`OUTLINE`), six or five concentric rings | Claims background |
| `reinsurers` | `reinsurers-wave.svg`, `reinsurers-wave-mobile.svg` | Middle band (`BANDS[1]`), rotated 90° | Reinsurers cards, one wave across the three |
| `wordmark` | `footer-wordmark.svg`, `footer-wordmark-mobile.svg` | `sources/wordmark-mask.png` ("Stonehaven" in Public Sans) | Footer closing wordmark |

## Files

- `halftone.py`: loads the mark and builds the masks (`LIGHT`, `DARK`, `HULL`, `BANDS`, `OUTLINE`). It also has the samplers: `halftone` (upright), `rotated` and `shield_rings`.
- `build.py`: one function per group, with the sizes, scale, fades and colors of each asset.
- `sources/wordmark-mask.png`: the word rendered at the footer's size, cropped to the container width (1134px). Re-render it if the wordmark font or size changes.

## Parameters

- **Scale `s`:** px per mark unit. The mark is 81 × 96 units.
- **`step`:** distance between dots, in px.
- **`rmax`:** radius of a dot over fully covered area.
- **`weight(x, y)`:** a 0–1 multiplier on the radius, used for fades and for size ramps (for example the Reinsurers wave: small dots on the left, larger on the right).
- **Opacity:** each layer's `fill-opacity`, kept low so the dots stay in the background.
