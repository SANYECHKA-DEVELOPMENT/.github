# SPDX-License-Identifier: GPL-3.0-only
"""The picture and the banner of SANYECHKA DEVELOPMENT: Sanyechka himself, as in a visual novel, in the colours of MISH.

    python3 draw.py <folder with the IBM Plex fonts> <folder of ttf.py> <where to>

`ttf.py` is tools/brand/ttf.py of MISH Effects: letters are drawn as curves, so no font is needed.
"""
import math
import sys

fonts, tools, out = sys.argv[1:4]
sys.path.insert(0, tools)
from ttf import Font, path as outline  # noqa: E402

P, L, W, C = "#0E2A2B", "#E6FF5C", "#FFF6E5", "#FF7A66"  # petrol, lemon, warm white, coral
INK, RAY, SEA = "#08201F", "#12393A", "#1F6F70"
SKIN, SHADE, HAIR_DARK, HOOD = "#FFE7D6", "#F7C9B4", "#E2574A", "#E7DCC6"
LINE = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

bold = Font(f"{fonts}/IBMPlexSans-SemiBold.ttf")
plain = Font(f"{fonts}/IBMPlexSans-Medium.ttf")


def text(font, s, size, x, y, spacing=0.0):
    """The path of a line of letters, and where each of them ends. `y` is the line they stand on."""
    k = size / font.upm
    d, ends = [], []
    for ch in s:
        g = font.cmap[ord(ch)]
        d.append(outline(font.contours(g), x, y, k))
        x += font.advance(g) * k + spacing
        ends.append(x - spacing)
    return " ".join(d), ends


def bow(cx, cy, s, turn, fill):
    loop = "M0 0C-18 -62 -112 -78 -118 -34C-122 0 -122 8 -118 38C-112 80 -18 62 0 0Z"
    fold = "M-20 -4C-44 -18 -66 -22 -84 -20M-20 8C-44 20 -66 24 -84 24"
    tail = "M-6 10C-22 52 -34 78 -62 104L-22 100L-10 128C8 88 12 50 8 10Z"
    side = lambda flip: (
        f'<g transform="scale({flip} 1)"><path d="{tail}" fill="{fill}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
        f'<path d="{loop}" fill="{fill}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
        f'<path d="{fold}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>'
    )
    knot = f'<rect x="-27" y="-27" width="54" height="56" rx="18" fill="{fill}" stroke="{INK}" stroke-width="11"/>'
    return f'<g transform="translate({cx} {cy}) rotate({turn}) scale({s})">{side(1)}{side(-1)}{knot}</g>'


def eye(cx, cy, smug, look, moves):
    """One large eye around its middle. `look` is how far it looks aside."""
    blink = (
        '<animateTransform attributeName="transform" type="scale" values="1 1;1 1;1 .08;1 1;1 1" '
        'keyTimes="0;.44;.47;.5;1" dur="4.6s" repeatCount="indefinite"/>'
        if moves
        else ""
    )
    lid = (
        f'<path d="M-32 -36H32V-3L-32 3Z" fill="{SKIN}"/><path d="M-27 3L27 -3" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
        if smug
        else f'<path d="M-27 -8C-19 -31 19 -31 27 -8" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
    )
    return (
        f'<g transform="translate({cx} {cy})"><g>{blink}'
        f'<ellipse rx="23" ry="27" fill="#FFFFFF"/>'
        f'<ellipse cx="{look}" cy="3" rx="18" ry="23" fill="{SEA}"/>'
        f'<ellipse cx="{look}" cy="13" rx="13" ry="12" fill="{L}"/>'
        f'<ellipse cx="{look}" cy="3" rx="8" ry="12" fill="{INK}"/>'
        f'<circle cx="{look - 8}" cy="-9" r="7" fill="#FFFFFF"/><circle cx="{look + 8}" cy="13" r="3.5" fill="#FFFFFF"/>'
        f"{lid}</g></g>"
    )


def sanyechka(smug, moves):
    """Sanyechka from the shoulders up, around the middle of his head, which is about 200 wide. A boy who
    likes bows: hair to the chin, a hoodie that is too large, a band around the neck."""
    look = 0 if smug else -5
    wag = (
        '<animateTransform attributeName="transform" type="rotate" values="-7 0 -112;9 0 -112;-7 0 -112" dur="2.4s" repeatCount="indefinite"/>'
        if moves
        else ""
    )
    brows = (
        "M-60 -30C-50 -38 -34 -38 -22 -32M22 -40C34 -48 50 -46 60 -38"
        if smug
        else "M-60 -38L-24 -26M60 -38L24 -26"
    )
    mouth = (
        f'<path d="M-17 56Q-9 69 0 58Q9 69 17 56" fill="none" {LINE}/><path d="M6 62L10 71L14 61Z" fill="#FFFFFF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        if smug
        else f'<path d="M-11 63Q-5 56 0 62Q6 69 12 61" fill="none" {LINE}/>'
    )
    cheek = lambda x: (
        f'<ellipse cx="{x}" cy="47" rx="19" ry="10" fill="{C}" opacity=".5"/>'
        f'<path d="M{x - 9} 52L{x - 4} 42M{x - 1} 52L{x + 4} 42M{x + 7} 52L{x + 12} 42" fill="none" stroke="{HAIR_DARK}" stroke-width="3" stroke-linecap="round"/>'
    )
    return (
        # The hair behind, cut at the chin; the hood, the neck with its band, the hoodie and its strings.
        f'<path d="M-118 -10C-124 -96 -60 -132 0 -132C60 -132 124 -96 118 -10C121 30 119 62 106 98L90 72L76 106L54 76H-54L-76 106L-90 72L-106 98C-119 62 -121 30 -118 -10Z" fill="{HAIR_DARK}" {LINE}/>'
        f'<path d="M-84 168C-96 122 -58 98 0 98C58 98 96 122 84 168C50 140 -50 140 -84 168Z" fill="{HOOD}" {LINE}/>'
        f'<path d="M-22 84V126H22V84Z" fill="{SHADE}" {LINE}/>'
        f'<path d="M-22 100H22V112H-22Z" fill="{INK}" {LINE}/><circle cy="116" r="6.5" fill="{L}" stroke="{INK}" stroke-width="4"/>'
        f'<path d="M-124 232C-120 166 -72 132 -30 124C-14 142 14 142 30 124C72 132 120 166 124 232Z" fill="{W}" {LINE}/>'
        f'<path d="M-14 140C-18 160 -18 176 -15 194M14 140C18 160 18 176 15 194" fill="none" stroke="{C}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="-15" cy="198" r="6" fill="{C}" stroke="{INK}" stroke-width="4"/><circle cx="15" cy="198" r="6" fill="{C}" stroke="{INK}" stroke-width="4"/>'
        # The face.
        f'<path d="M-92 4C-92 62 -44 104 0 106C44 104 92 62 92 4C92 -66 44 -98 0 -98C-44 -98 -92 -66 -92 4Z" fill="{SKIN}" {LINE}/>'
        + cheek(-56)
        + cheek(50)
        + eye(-40, 18, smug, look, moves)
        + eye(40, 18, smug, look, moves)
        + mouth
        # The hair in front: a fringe, a lock at each side, and one that will not lie down.
        + f'<path d="M-100 -44C-110 14 -108 58 -96 96L-74 70C-80 44 -76 8 -66 -40Z" fill="{C}" {LINE}/>'
        f'<path d="M100 -44C110 14 108 58 96 96L74 70C80 44 76 8 66 -40Z" fill="{C}" {LINE}/>'
        f'<path d="M-98 10C-104 -70 -50 -112 0 -112C50 -112 104 -70 98 10C92 -6 84 -24 76 -36L64 -4L44 -42L26 -8L4 -46L-18 -8L-38 -42L-58 -4L-74 -36C-84 -24 -92 -6 -98 10Z" fill="{C}" {LINE}/>'
        f'<path d="{brows}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        f'<g>{wag}<path d="M-4 -110C-12 -150 20 -172 44 -152C22 -152 12 -138 12 -110Z" fill="{C}" {LINE}/></g>'
        + bow(74, -100, 0.4, 16, L)
    )


def rays(cx, cy, turn):
    """Light from behind, as when something is told with much feeling."""
    n, far = 18, 1700
    d = []
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + 0.5) / n
        d.append(f"M{cx} {cy}L{cx + far * math.cos(a):.0f} {cy + far * math.sin(a):.0f}L{cx + far * math.cos(b):.0f} {cy + far * math.sin(b):.0f}Z")
    # A turn by one ray looks the same as none, so it goes round without a seam.
    go = (
        f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{360 / n} {cx} {cy}" dur="9s" repeatCount="indefinite"/>'
        if turn
        else ""
    )
    return f'<g>{go}<path d="{" ".join(d)}" fill="{RAY}"/></g>'


def star(x, y, r, begin):
    twinkle = f'<animate attributeName="opacity" values=".15;1;.15" dur="2.2s" begin="{begin}s" repeatCount="indefinite"/>'
    k = r * 0.24
    return f'<path d="M{x} {y - r}L{x + k} {y - k}L{x + r} {y}L{x + k} {y + k}L{x} {y + r}L{x - k} {y + k}L{x - r} {y}L{x - k} {y - k}Z" fill="{L}">{twinkle}</path>'


def write(name, w, h, label, body):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n'
    open(f"{out}/{name}", "w").write(s)


# The picture of the group: his face, pleased with himself. Nothing moves in it.
write(
    "avatar.svg",
    512,
    512,
    "SANYECHKA DEVELOPMENT",
    f'<rect width="512" height="512" fill="{P}"/>{rays(256, 300, False)}'
    f'<g transform="translate(256 292) scale(1.62)">{sanyechka(True, False)}</g>',
)

# The banner: a scene of a visual novel. He says it as one who would never admit it, a page at a time.
LONG = 28.0
PAGES = [
    ["I-it's not like I made these programs for you!", "They're just... free. No accounts. B-baka."],
    ["And yes, I'm a boy. The bow stays on.", "Programming socks give +10 to Rust. It's science."],
]


def typed(line, y, start, end, gone, still):
    """A line that is written letter by letter, stays, and is gone for the next page. Where nothing moves,
    the first page alone is there: `still` says whether this line is of it."""
    d, ends = text(plain, line, 31, 84, y)
    shown = [round(e - 84 + 4) for e in ends]
    at = [start + (end - start) * (i + 1) / len(ends) for i in range(len(ends))]
    values = ";".join(str(v) for v in [0, *shown, 0])
    times = ";".join(f"{t / LONG:.4f}" for t in [0, *at, gone])
    name = f"said{round(y)}at{round(start)}"
    return (
        f'<clipPath id="{name}"><rect x="80" y="{y - 34}" width="{shown[-1] if still else 0}" height="48">'
        f'<animate attributeName="width" calcMode="discrete" values="{values}" keyTimes="{times}" dur="{LONG}s" repeatCount="indefinite"/></rect></clipPath>'
        f'<path d="{d}" fill="{W}" clip-path="url(#{name})"/>'
    )


def waits(spans):
    """The small arrow that blinks while a page stays to be read."""
    values, times = ["0"], [0.0]
    for begin, end in spans:
        t, on = begin, True
        while t < end:
            values.append("1" if on else "0")
            times.append(t)
            t, on = t + 0.55, not on
        values.append("0")
        times.append(end)
    return (
        f'<path d="M1180 382H1204L1192 398Z" fill="{L}"><animate attributeName="opacity" calcMode="discrete" '
        f'values="{";".join(values)}" keyTimes="{";".join(f"{t / LONG:.4f}" for t in times)}" dur="{LONG}s" repeatCount="indefinite"/></path>'
    )


title, _ = text(bold, "SANYECHKA", 104, 56, 138, 3)
under, _ = text(plain, "DEVELOPMENT", 52, 60, 200, 10.5)
small, _ = text(plain, "free programs · no accounts · no subscriptions", 24, 60, 244, 0.4)
tag, tag_ends = text(bold, "Sanyechka", 28, 96, 299)
huff, _ = text(bold, "hmph!", 32, 0, 0, 1)
vein = (
    f'<g transform="translate(962 78)"><g><animateTransform attributeName="transform" type="scale" values="1;1.25;1" dur=".9s" repeatCount="indefinite"/>'
    f'<path d="M-16 -6Q-6 -6 -6 -16M6 -16Q6 -6 16 -6M16 6Q6 6 6 16M-6 16Q-6 6 -16 6" fill="none" stroke="{C}" stroke-width="7" stroke-linecap="round"/></g></g>'
)
bob = '<animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="3.2s" repeatCount="indefinite"/>'
write(
    "banner.svg",
    1280,
    440,
    "SANYECHKA DEVELOPMENT. Sanyechka says: " + " ".join(PAGES[0] + PAGES[1]),
    f'<clipPath id="frame"><rect width="1280" height="440" rx="28"/></clipPath><g clip-path="url(#frame)">'
    f'<rect width="1280" height="440" fill="{P}"/>{rays(1090, 180, True)}'
    + star(884, 168, 13, 0)
    + star(1236, 96, 10, 0.7)
    + star(778, 62, 8, 1.4)
    + f'<path d="{title}" fill="{W}"/><path d="{under}" fill="{L}"/><path d="{small}" fill="#9DB3AE"/>'
    f'<path d="{huff}" fill="{C}" transform="translate(826 118) rotate(-11)"/>'
    f'<g transform="translate(1090 178)"><g>{bob}{sanyechka(False, True)}</g></g>{vein}'
    # What he says, in a box with his name on it, and the sign that he is a boy.
    f'<rect x="40" y="290" width="1200" height="124" rx="18" fill="{INK}" fill-opacity=".93" stroke="{L}" stroke-width="3"/>'
    f'<rect x="76" y="266" width="{round(tag_ends[-1] - 96 + 78)}" height="46" rx="12" fill="{C}" stroke="{INK}" stroke-width="4"/><path d="{tag}" fill="{INK}"/>'
    f'<g transform="translate({round(tag_ends[-1] + 20)} 293)" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="-2" cy="2" r="8.5"/><path d="M4 -4L13 -13M5 -13H13V-5"/></g>'
    + typed(PAGES[0][0], 348, 0.6, 3.6, 13.3, True)
    + typed(PAGES[0][1], 390, 4.3, 7.2, 13.3, True)
    + typed(PAGES[1][0], 348, 14.6, 17.2, 27.3, False)
    + typed(PAGES[1][1], 390, 17.9, 21.3, 27.3, False)
    + waits([(7.5, 13.0), (21.6, 27.0)])
    + "</g>",
)
