# SPDX-License-Identifier: GPL-3.0-only
"""The mark and the banner of SANYECHKA PRODUCTION: a clapperboard with a bow, in the colours of MISH.

    python3 draw.py <folder with the IBM Plex fonts> <folder of ttf.py> <where to>

`ttf.py` is tools/brand/ttf.py of MISH Effects: letters are drawn as curves, so no font is needed.
"""
import math
import sys

fonts, tools, out = sys.argv[1:4]
sys.path.insert(0, tools)
from ttf import Font, path as outline  # noqa: E402

P, L, W, C = "#0E2A2B", "#E6FF5C", "#FFF6E5", "#FF7A66"  # petrol, lemon, warm white, coral
DARK = "#08201F"


def text(font, s, size, x, y, spacing=0.0):
    """The path of a line of letters, and where it ends. `y` is the line they stand on."""
    k = size / font.upm
    d = []
    for ch in s:
        g = font.cmap[ord(ch)]
        d.append(outline(font.contours(g), x, y, k))
        x += font.advance(g) * k + spacing
    return " ".join(d), x - spacing


def bar(x, y, w, h, r, name):
    """A bar of the clapper with slanted stripes."""
    step = w / 5
    stripes = "".join(
        f'<path d="M{x + step * i:.1f} {y + h}l{h * 0.75:.1f} {-h}h{step / 2:.1f}l{-h * 0.75:.1f} {h}z"/>'
        for i in range(-1, 6)
    )
    return (
        f'<clipPath id="{name}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
        f'<g clip-path="url(#{name})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{L}"/>'
        f'<g fill="{DARK}">{stripes}</g></g>'
    )


def bow(cx, cy, s, turn):
    loop = "M0 0C-18 -62 -112 -78 -118 -34C-122 0 -122 8 -118 38C-112 80 -18 62 0 0Z"
    fold = "M-20 -4C-44 -18 -66 -22 -84 -20M-20 8C-44 20 -66 24 -84 24"
    tail = "M-6 10C-22 52 -34 78 -62 104L-22 100L-10 128C8 88 12 50 8 10Z"
    side = lambda flip: (
        f'<g transform="scale({flip} 1)"><path d="{tail}" fill="{C}" stroke="{P}" stroke-width="10" stroke-linejoin="round"/>'
        f'<path d="{loop}" fill="{C}" stroke="{P}" stroke-width="10" stroke-linejoin="round"/>'
        f'<path d="{fold}" fill="none" stroke="{P}" stroke-width="8" stroke-linecap="round"/></g>'
    )
    knot = f'<rect x="-27" y="-27" width="54" height="56" rx="18" fill="{C}" stroke="{P}" stroke-width="10"/>'
    return f'<g transform="translate({cx} {cy}) rotate({turn}) scale({s})">{side(1)}{side(-1)}{knot}</g>'


bold = Font(f"{fonts}/IBMPlexSans-SemiBold.ttf")
plain = Font(f"{fonts}/IBMPlexSans-Medium.ttf")


def mark():
    letter, end = text(bold, "S", 214, 0, 0)
    letter, _ = text(bold, "S", 214, 256 - end / 2, 419)
    return (
        f'<rect x="92" y="246" width="328" height="200" rx="26" fill="{W}"/>'
        f'<path d="{letter}" fill="{P}"/>'
        + bar(92, 196, 328, 50, 12, "low")
        + f'<g transform="rotate(-15 104 190)">{bar(92, 138, 328, 50, 12, "high")}</g>'
        + f'<circle cx="112" cy="196" r="10" fill="{W}"/>'
        + bow(372, 116, 0.72, 10)
    )


def write(name, w, h, body):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="SANYECHKA PRODUCTION"><title>SANYECHKA PRODUCTION</title>{body}</svg>\n'
    open(f"{out}/{name}", "w").write(s)


write("avatar.svg", 512, 512, f'<rect width="512" height="512" fill="{P}"/>{mark()}')

big, a = text(bold, "SANYECHKA", 118, 404, 172, 3)
low, b = text(plain, "PRODUCTION", 60, 408, 246, 14)
note, _ = text(plain, "Санечка продакшн", 34, 408, 304, 0.5)
write(
    "banner.svg",
    1280,
    360,
    f'<rect width="1280" height="360" rx="28" fill="{P}"/>'
    f'<svg x="40" y="10" width="340" height="340" viewBox="0 0 512 512">{mark()}</svg>'
    f'<path d="{big}" fill="{W}"/><path d="{low}" fill="{L}"/><path d="{note}" fill="#9DB3AE"/>',
)
print(round(a), round(b))
