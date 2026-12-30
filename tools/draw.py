# SPDX-License-Identifier: GPL-3.0-only
"""The picture and the banner of SANYECHKA DEVELOPMENT: Sanyechka himself, as in a visual novel, in the colours of MISH.

    python3 draw.py <folder with the IBM Plex fonts> <folder of ttf.py> <where to> [<second> ...]

`ttf.py` is tools/brand/ttf.py of MISH Effects: letters are drawn as curves, so no font is needed.

A program that makes a PNG draws the banner only as it stands at first. To look at another moment of it, name
seconds after the folder: each is written there as `banner-<second>s.svg` with nothing left to move. That is
for checking, so give it a folder of its own.
"""
import math
import re
import sys
import xml.etree.ElementTree as ET

fonts, tools, out = sys.argv[1:4]
sys.path.insert(0, tools)
from ttf import Font, path as outline  # noqa: E402

P, L, W, C = "#0E2A2B", "#E6FF5C", "#FFF6E5", "#FF7A66"  # petrol, lemon, warm white, coral
INK, RAY, SEA = "#08201F", "#12393A", "#1F6F70"
SKIN, SHADE, HAIR_DARK, HOOD = "#FFE7D6", "#F7C9B4", "#E2574A", "#E7DCC6"
LINE = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'

# The banner goes round once in LONG seconds, and what moves by the clock keeps to it. At NEWS, while the first
# page stays to be read, a word from senpai comes, and what it does to him is counted from there.
LONG = 28.0
NEWS = 7.9
# Where he looks in a turn: a moment, then how far aside and how far down from where the eyes rest. He does not
# look long at whom he talks to. The note he reads, looks away from, and peeks at again.
GLANCES = [(1.5, 12, 1), (2.6, 0, 0), (4.4, -8, 0), (5.1, 0, 0), (6.4, 9, 4), (7.0, 0, 0)]
GLANCES += [(NEWS + 0.35, -8, -7), (NEWS + 1.5, 12, 5), (NEWS + 2.4, -8, -7), (NEWS + 2.9, 12, 3), (NEWS + 4.1, -7, -9), (NEWS + 4.6, 0, 0)]
GLANCES += [(15.8, 9, -8), (16.6, 0, 0), (18.6, -6, 6), (19.4, 0, 0), (20.6, 11, 0), (21.4, 0, 0)]
GLANCES += [(23.5, -8, 1), (24.0, 10, 1), (24.4, 0, 0), (26.2, 0, -8), (27.0, 0, 0)]
# The blinks besides the one he always has: twice at what he has read, and once to be himself again.
BLINKS = [NEWS + 0.8, NEWS + 1.1, NEWS + 4.9]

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


def keyed(frames, rest):
    """What a movement needs to go through `frames`, pairs of a moment in seconds and a value, once in a turn
    of the banner. At both ends of the turn it is at `rest`, so there is no seam and nothing drifts."""
    frames = [(0, rest), *frames, (LONG, rest)]
    assert all(a[0] < b[0] for a, b in zip(frames, frames[1:])), frames
    return (
        f'values="{";".join(str(v) for _, v in frames)}" '
        f'keyTimes="{";".join(f"{t / LONG:.4f}" for t, _ in frames)}" dur="{LONG}s" repeatCount="indefinite"'
    )


def after(rest, *frames):
    """`keyed` for what the word from senpai does: the moments are counted from NEWS."""
    return keyed([(NEWS + t, v) for t, v in frames], rest)


def darts(moves, rest, quick=0.12):
    """Frames of what stays where it is and then jumps: each of `moves` is a moment and where to be soon after it."""
    frames, was = [], rest
    for t, to in moves:
        frames += [(t, was), (t + quick, to)]
        was = to
    return frames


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
    white = '<ellipse rx="23" ry="27" fill="#FFFFFF"/>'
    within = (
        f'<ellipse cx="{look}" cy="3" rx="18" ry="23" fill="{SEA}"/>'
        f'<ellipse cx="{look}" cy="13" rx="13" ry="12" fill="{L}"/>'
        f'<ellipse cx="{look}" cy="3" rx="8" ry="12" fill="{INK}"/>'
        f'<circle cx="{look - 8}" cy="-9" r="7" fill="#FFFFFF"/><circle cx="{look + 8}" cy="13" r="3.5" fill="#FFFFFF"/>'
    )
    if not moves:
        return f'<g transform="translate({cx} {cy})"><g>{blink}{white}{within}{lid}</g></g>'
    # He looks about. What is within the eye goes where he looks and is cut by its edge, and the pupil does not
    # come to that edge at all.
    for _, x, y in GLANCES:
        rim = [(look + x + 8 * math.cos(a), 3 + y + 12 * math.sin(a)) for a in (i * math.pi / 8 for i in range(16))]
        assert all((px / 23) ** 2 + (py / 27) ** 2 < 1 for px, py in rim), (x, y)
    gaze = keyed(darts([(t, f"{x} {y}") for t, x, y in GLANCES], "0 0"), "0 0")
    shut = keyed([f for t in BLINKS for f in ((t, "1 1"), (t + 0.09, "1 .08"), (t + 0.18, "1 1"))], "1 1")
    return (
        f'<g transform="translate({cx} {cy})"><g>{blink}<g><animateTransform attributeName="transform" type="scale" {shut}/>'
        f'{white}<clipPath id="eye{cx}"><ellipse rx="23" ry="27"/></clipPath>'
        f'<g clip-path="url(#eye{cx})"><g><animateTransform attributeName="transform" type="translate" {gaze}/>{within}</g></g>'
        f"{lid}</g></g></g>"
    )


def flustered(frown):
    """What the word from senpai does to him, to be put where it belongs in his face: the head shakes, the
    cheeks go red, the brows `frown` no more, the mouth cannot keep still, and he is hot. Then he is as he was."""
    no = [(1.6 + 0.17 * i, a) for i, a in enumerate([0, -3, 3, -3, 3, -2, 2, -1, 0])]
    no += [(3.3 + 0.17 * i, a) for i, a in enumerate([0, -2, 2, -1, 0])]
    shake = f'<animateTransform attributeName="transform" type="rotate" {after("0 0 100", *[(t, f"{a} 0 100") for t, a in no])}/>'
    # The red lies over the cheeks he always has, with their lines drawn again and two more beside them. A little
    # of it comes back when he has to say that the bow stays on.
    red = lambda x: (
        f'<ellipse cx="{x}" cy="47" rx="28" ry="16" fill="{C}" opacity=".8"/>'
        f'<path d="{"".join(f"M{x + k - 2} 54L{x + k + 5} 40" for k in (-16, -8, 0, 8, 16))}" fill="none" stroke="{HAIR_DARK}" stroke-width="3.5" stroke-linecap="round"/>'
    )
    reddens = keyed([(NEWS + 1.0, 0), (NEWS + 1.7, 1), (NEWS + 4.3, 1), (NEWS + 5.3, 0), (16.0, 0), (16.4, 0.6), (17.4, 0.6), (18.2, 0)], 0)
    blush = f'<g opacity="0"><animate attributeName="opacity" {reddens}/>{red(-56)}{red(50)}</g>'
    raised, shy = "M-60 -47L-24 -45M60 -47L24 -45", "M-61 -39L-25 -46M61 -39L25 -46"
    brow = f'<animate attributeName="d" {after(frown, (0.35, frown), (0.5, raised), (1.2, raised), (1.45, shy), (4.4, shy), (4.8, frown))}/>'
    # The mouth is the line it always is, cut in four so that it can turn into a round one and into a wave.
    calm, gasp = "M-11 63Q-8 59.5 -5.25 59.25Q-2.5 59 0 62Q3 65.5 6 65.25Q9 65 12 61", "M-5 62Q-5 56 0 56Q5 56 5 62Q5 68 0 68Q-5 68 -5 62"
    wave = lambda up: "M-17 62" + "".join(f"Q{x - 4.25:g} {62 - 7 * way} {x:g} 62" for x, way in zip((-8.5, 0, 8.5, 17), (up, -up, up, -up)))
    squirm = [(1.4 + 0.25 * i, wave(1 - 2 * (i % 2))) for i in range(13)]
    lips = f'<animate attributeName="d" {after(calm, (0.35, calm), (0.5, gasp), (1.2, gasp), *squirm, (4.7, calm))}/>'
    # A drop runs down his temple, and steam goes up from his head, a puff after a puff.
    drop = (
        f'<g transform="translate(102 -28)" opacity="0"><animate attributeName="opacity" {after(0, (1.5, 0), (1.65, 1), (3.6, 1), (3.9, 0))}/>'
        f'<g><animateTransform attributeName="transform" type="translate" {after("0 0", (1.5, "0 0"), (3.9, "0 20"), (4.0, "0 0"))}/>'
        f'<path d="M0 -15C8 -4 10 1 10 6A10 10 0 0 1 -10 6C-10 1 -8 -4 0 -15Z" fill="#FFFFFF" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
        f'<path d="M5 5A5.5 5.5 0 0 1 -1 11" fill="none" stroke="{SEA}" stroke-width="2.5" stroke-linecap="round"/></g></g>'
    )
    puff = lambda x, y, t: (
        f'<g transform="translate({x} {y})" opacity="0"><animate attributeName="opacity" {after(0, (t, 0), (t + 0.2, 1), (t + 0.8, 1), (t + 1.2, 0))}/>'
        f'<g><animateTransform attributeName="transform" type="translate" {after("0 0", (t, "0 0"), (t + 1.2, "0 -26"), (t + 1.3, "0 0"))}/>'
        f'<path d="M-10 8A8 8 0 0 1 -12 -5A9 9 0 0 1 5 -9A9 9 0 0 1 10 8Z" fill="{W}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/></g></g>'
    )
    return shake, blush, brow, lips, drop + puff(-68, -126, 1.9) + puff(-32, -138, 2.3) + puff(-56, -130, 2.7) + puff(-26, -134, 3.1)


def drawn(attributes, moving):
    """A path, with what moves it within it if anything does."""
    return f"<path {attributes}>{moving}</path>" if moving else f"<path {attributes}/>"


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
    shake, blush, brow, lips, heat = flustered(brows) if moves else [""] * 5
    mouth = (
        f'<path d="M-17 56Q-9 69 0 58Q9 69 17 56" fill="none" {LINE}/><path d="M6 62L10 71L14 61Z" fill="#FFFFFF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
        if smug
        else drawn(f'd="M-11 63Q-5 56 0 62Q6 69 12 61" fill="none" {LINE}', lips)
    )
    cheek = lambda x: (
        f'<ellipse cx="{x}" cy="47" rx="19" ry="10" fill="{C}" opacity=".5"/>'
        f'<path d="M{x - 9} 52L{x - 4} 42M{x - 1} 52L{x + 4} 42M{x + 7} 52L{x + 12} 42" fill="none" stroke="{HAIR_DARK}" stroke-width="3" stroke-linecap="round"/>'
    )
    # The hair behind, cut at the chin; the hood, the neck with its band, the hoodie and its strings.
    behind = f'<path d="M-118 -10C-124 -96 -60 -132 0 -132C60 -132 124 -96 118 -10C121 30 119 62 106 98L90 72L76 106L54 76H-54L-76 106L-90 72L-106 98C-119 62 -121 30 -118 -10Z" fill="{HAIR_DARK}" {LINE}/>'
    shoulders = (
        f'<path d="M-84 168C-96 122 -58 98 0 98C58 98 96 122 84 168C50 140 -50 140 -84 168Z" fill="{HOOD}" {LINE}/>'
        f'<path d="M-22 84V126H22V84Z" fill="{SHADE}" {LINE}/>'
        f'<path d="M-22 100H22V112H-22Z" fill="{INK}" {LINE}/><circle cy="116" r="6.5" fill="{L}" stroke="{INK}" stroke-width="4"/>'
        f'<path d="M-124 232C-120 166 -72 132 -30 124C-14 142 14 142 30 124C72 132 120 166 124 232Z" fill="{W}" {LINE}/>'
        f'<path d="M-14 140C-18 160 -18 176 -15 194M14 140C18 160 18 176 15 194" fill="none" stroke="{C}" stroke-width="6" stroke-linecap="round"/>'
        f'<circle cx="-15" cy="198" r="6" fill="{C}" stroke="{INK}" stroke-width="4"/><circle cx="15" cy="198" r="6" fill="{C}" stroke="{INK}" stroke-width="4"/>'
    )
    head = (
        # The face.
        f'<path d="M-92 4C-92 62 -44 104 0 106C44 104 92 62 92 4C92 -66 44 -98 0 -98C-44 -98 -92 -66 -92 4Z" fill="{SKIN}" {LINE}/>'
        + cheek(-56)
        + cheek(50)
        + blush
        + eye(-40, 18, smug, look, moves)
        + eye(40, 18, smug, look, moves)
        + mouth
        # The hair in front: a fringe, a lock at each side, and one that will not lie down.
        + f'<path d="M-100 -44C-110 14 -108 58 -96 96L-74 70C-80 44 -76 8 -66 -40Z" fill="{C}" {LINE}/>'
        f'<path d="M100 -44C110 14 108 58 96 96L74 70C80 44 76 8 66 -40Z" fill="{C}" {LINE}/>'
        f'<path d="M-98 10C-104 -70 -50 -112 0 -112C50 -112 104 -70 98 10C92 -6 84 -24 76 -36L64 -4L44 -42L26 -8L4 -46L-18 -8L-38 -42L-58 -4L-74 -36C-84 -24 -92 -6 -98 10Z" fill="{C}" {LINE}/>'
        + drawn(f'd="{brows}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"', brow)
        + f'<g>{wag}<path d="M-4 -110C-12 -150 20 -172 44 -152C22 -152 12 -138 12 -110Z" fill="{C}" {LINE}/></g>'
        + bow(74, -100, 0.4, 16, L)
        + heat
    )
    # Where the picture moves, his head shakes apart from his shoulders: the hair behind them and the face before
    # them turn as one.
    return f"<g>{shake}{behind}</g>{shoulders}<g>{shake}{head}</g>" if moves else behind + shoulders + head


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


def frozen(svg, t):
    """The picture as it stands `t` seconds after it began, with nothing left to move. It knows the movements
    that are drawn here and no others: through values at key times, straight from one to the next or in jumps."""
    number = re.compile(r"-?\d*\.?\d+")
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    root = ET.fromstring(svg)
    for el in list(root.iter()):
        for a in [a for a in el if a.tag.endswith(("}animate", "}animateTransform"))]:
            el.remove(a)
            dur, begin = float(a.get("dur")[:-1]), float(a.get("begin", "0s")[:-1])
            if t < begin:
                continue
            values, jumps = a.get("values", f'{a.get("from")};{a.get("to")}').split(";"), a.get("calcMode") == "discrete"
            times = [float(k) for k in a.get("keyTimes", "").split(";") if k] or [i / (len(values) - (not jumps)) for i in range(len(values))]
            now = (t - begin) % dur / dur
            i = max(i for i, k in enumerate(times) if k <= now)
            v = values[i]
            if not jumps and i + 1 < len(values) and times[i + 1] > times[i]:
                part, to = (now - times[i]) / (times[i + 1] - times[i]), iter(number.findall(values[i + 1]))
                v = number.sub(lambda m: f"{float(m[0]) + (float(next(to)) - float(m[0])) * part:.3f}", v)
            if a.tag.endswith("Transform"):
                el.set("transform", f'{a.get("type")}({v})')
            else:
                el.set(a.get("attributeName"), v)
    return ET.tostring(root, encoding="unicode") + "\n"


def write(name, w, h, label, body, at=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><title>{label}</title>{body}</svg>\n'
    open(f"{out}/{name}", "w").write(s if at is None else frozen(s, at))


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


def note(right, top):
    """The word from senpai: a note that comes down from the top of the scene at NEWS, stays to be read, and
    goes back up. It is of the same make as the box he speaks in."""
    said, ends = text(plain, "senpai noticed your PR", 23, 19, 30)
    heart = round(ends[-1] + 21)
    mark, mark_ends = text(bold, "LGTM", 16, heart + 31, 28, 1)
    wide = round(mark_ends[-1] + 20)
    x = right - wide
    away, here = f"{x} -60", f"{x} {top}"
    slide = after(away, (0, away), (0.28, f"{x} {top + 5}"), (0.42, here), (4.1, here), (4.22, f"{x} {top + 4}"), (4.5, away))
    return (
        f'<g transform="translate({away})"><animateTransform attributeName="transform" type="translate" {slide}/>'
        f'<rect width="{wide}" height="44" rx="12" fill="{INK}" fill-opacity=".93" stroke="{L}" stroke-width="3"/><path d="{said}" fill="{W}"/>'
        f'<g transform="translate({heart} 22)"><g><animateTransform attributeName="transform" type="scale" values="1;1.25;1" dur="{LONG / 40}s" repeatCount="indefinite"/>'
        f'<path d="M0 8C-13 -1 -11 -9 -5.5 -9C-2.5 -9 -0.5 -7 0 -5C0.5 -7 2.5 -9 5.5 -9C11 -9 13 -1 0 8Z" fill="{C}"/></g></g>'
        f'<rect x="{heart + 22}" y="9.5" width="{wide - heart - 33}" height="25" rx="7" fill="{L}"/><path d="{mark}" fill="{INK}"/></g>'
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
# He starts when he sees the note.
start = f'<animateTransform attributeName="transform" type="translate" {after("0 0", (0.35, "0 0"), (0.45, "0 -8"), (0.62, "0 0"))}/>'
says = "SANYECHKA DEVELOPMENT. Sanyechka says: " + " ".join(PAGES[0] + PAGES[1])
scene = (
    f'<clipPath id="frame"><rect width="1280" height="440" rx="28"/></clipPath><g clip-path="url(#frame)">'
    f'<rect width="1280" height="440" fill="{P}"/>{rays(1090, 180, True)}'
    + star(884, 168, 13, 0)
    + star(1236, 96, 10, 0.7)
    + star(778, 62, 8, 1.4)
    + f'<path d="{title}" fill="{W}"/><path d="{under}" fill="{L}"/><path d="{small}" fill="#9DB3AE"/>'
    f'<path d="{huff}" fill="{C}" transform="translate(826 118) rotate(-11)"/>'
    f'<g transform="translate(1090 178)"><g>{bob}<g>{start}{sanyechka(False, True)}</g></g></g>{vein}'
    # What he says, in a box with his name on it, and the sign that he is a boy.
    f'<rect x="40" y="290" width="1200" height="124" rx="18" fill="{INK}" fill-opacity=".93" stroke="{L}" stroke-width="3"/>'
    f'<rect x="76" y="266" width="{round(tag_ends[-1] - 96 + 78)}" height="46" rx="12" fill="{C}" stroke="{INK}" stroke-width="4"/><path d="{tag}" fill="{INK}"/>'
    f'<g transform="translate({round(tag_ends[-1] + 20)} 293)" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"><circle cx="-2" cy="2" r="8.5"/><path d="M4 -4L13 -13M5 -13H13V-5"/></g>'
    + typed(PAGES[0][0], 348, 0.6, 3.6, 13.3, True)
    + typed(PAGES[0][1], 390, 4.3, 7.2, 13.3, True)
    + typed(PAGES[1][0], 348, 14.6, 17.2, 27.3, False)
    + typed(PAGES[1][1], 390, 17.9, 21.3, 27.3, False)
    + waits([(7.5, 13.0), (21.6, 27.0)])
    + note(944, 8)
    + "</g>"
)
write("banner.svg", 1280, 440, says, scene)
for second in sys.argv[4:]:
    write(f"banner-{second}s.svg", 1280, 440, says, scene, float(second))
