#!/usr/bin/env python3
"""Génère les visuels maison du profil : hero, badges, now, gcp-agents.

Changer de poste ou de sujets : modifier ROLE / NOW / SUITE, puis  python3 scripts/art/build.py
Dépendances      : pip install fonttools brotli
Le texte est converti en tracés : le rendu est identique sur toutes les machines.
"""
import pathlib
import random

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROLE = "Principal Applied AI Engineer"
FOCUS = "agentic systems / architecture"
NOW = [
    ("SDLC improvement", "driven by agents"),
    ("Agent harness", "custom, for our team"),
    ("Inference engine", "work in progress"),
]
SUITE = [
    ("build", ["Agent Studio", "ADK", "Agent Garden"]),
    ("scale", ["Agent Runtime", "Memory Bank"]),
    ("govern", ["Agent Gateway", "Agent Registry", "Agent Identity", "Model Armor"]),
    ("cx", ["CX Agent Studio", "Gemini Enterprise for CX"]),
    ("protocols", ["A2A", "AP2", "MCP"]),
]

HERE = pathlib.Path(__file__).parent
ASSETS = HERE.parent.parent / "assets"
MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.p,.m{display:none}}"
# icône Google Cloud : simple-icons (CC0), viewBox 24x24
GCP = "M12.19 2.38a9.344 9.344 0 0 0-9.234 6.893c.053-.02-.055.013 0 0-3.875 2.551-3.922 8.11-.247 10.941l.006-.007-.007.03a6.717 6.717 0 0 0 4.077 1.356h5.173l.03.03h5.192c6.687.053 9.376-8.605 3.835-12.35a9.365 9.365 0 0 0-2.821-4.552l-.043.043.006-.05A9.344 9.344 0 0 0 12.19 2.38zm-.358 4.146c1.244-.04 2.518.368 3.486 1.15a5.186 5.186 0 0 1 1.862 4.078v.518c3.53-.07 3.53 5.262 0 5.193h-5.193l-.008.009v-.04H6.785a2.59 2.59 0 0 1-1.067-.23h.001a2.597 2.597 0 1 1 3.437-3.437l3.013-3.012A6.747 6.747 0 0 0 8.11 8.24c.018-.01.04-.026.054-.023a5.186 5.186 0 0 1 3.67-1.69z"

_fonts = {}


def text(s, font, size, x, y, track=0.0):
    """Renvoie (tracé SVG, abscisse de fin)."""
    f = _fonts.setdefault(font, TTFont(HERE / f"{font}.woff2"))
    gs, cmap, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    d = []
    for ch in s:
        g = gs[cmap[ord(ch)]]
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        d.append(pen.getCommands())
        x += g.width * k + track
    return "".join(d), x - track


def save(name, svg):
    (ASSETS / name).write_text(svg)
    print(f"{name}: {len(svg) // 1024} Ko")


def hero():
    w, h = 1200, 420
    name, _ = text("Al-khali", "title", 184, 118, 282)
    role, _ = text(ROLE, "mono", 31, 126, 338)
    focus, _ = text(FOCUS, "mono", 19, 126, 374)
    tag, _ = text("present day, present time", "mono", 12, 126, 34, 0.6)

    # deux poteaux : le petit à gauche, le grand devant le disque à droite
    arms_l = [(18, 66), (34, 66), (74, 66), (90, 66), (26, 100), (82, 100)]
    arms_r = [(954, 78), (988, 78), (1076, 78), (1110, 78), (970, 142), (1094, 142)]
    wires, pulses = [], []
    for i, ((ax, ay), (bx, by)) in enumerate(zip(arms_l, arms_r)):
        sag = 30 + i * 7
        main = f"M{ax} {ay}C{ax+300} {ay+sag} {bx-300} {by+sag} {bx} {by}"
        out = f"M{bx} {by}Q{bx+70} {by+30} 1240 {by+14}"
        wires += [main, out, f"M{ax} {ay}Q{ax-40} {ay+22} -20 {ay+14}"]
        for d, dur in ((main, 2.6 + (i * 0.7) % 2.1), (out, 1.5 + i * 0.2)):
            pulses.append(f'<path class="p" pathLength="100" d="{d}" style="animation-duration:{dur:.1f}s;animation-delay:-{i*0.83:.2f}s"/>')
    wires = "".join(f'<path d="{d}"/>' for d in wires)
    ins_l = "".join(f'<rect x="{x-3}" y="{y-2}" width="6" height="10"/>' for x, y in arms_l)
    ins_r = "".join(f'<rect x="{x-5}" y="{y-3}" width="10" height="17"/>' for x, y in arms_r)

    rnd = random.Random(7)
    motes = "".join(
        f'<rect class="m" x="{rnd.randint(120, 1180)}" y="{rnd.randint(330, 420)}" width="{s}" height="{s}" '
        f'style="animation-duration:{rnd.uniform(6, 12):.1f}s;animation-delay:-{rnd.uniform(0, 12):.1f}s"/>'
        for s in rnd.choices([2, 2, 3, 4], k=30))
    x, roofs = 0, "M0 420"
    while x < w:
        bw, bh = rnd.randint(26, 74), rnd.randint(8, 32)
        roofs += f"V{420-bh}h{bw}"
        x += bw
    roofs += "V420Z"

    cuts = [(150, 28), (200, 18), (240, 40)]
    clips = "".join(f'<clipPath id="s{i}"><rect x="90" y="{y}" width="900" height="{ch}"/></clipPath>' for i, (y, ch) in enumerate(cuts))
    glitch = "".join(f'<g class="g g{i}" clip-path="url(#s{i})"><use href="#n" fill="{c}" x="{dx}"/></g>'
                     for i, (c, dx) in enumerate([("#22d3ee", -18), ("#f0abfc", 24), ("#22d3ee", 14)]))
    save("hero.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Al-khali, {ROLE}">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07030f"/><stop offset=".5" stop-color="#1a0b3d"/><stop offset="1" stop-color="#5b21b6"/></linearGradient>
<radialGradient id="a"><stop offset="0" stop-color="#d946ef" stop-opacity=".7"/><stop offset="1" stop-color="#c026d3" stop-opacity="0"/></radialGradient>
<radialGradient id="b"><stop offset="0" stop-color="#7c3aed" stop-opacity=".9"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf4ff"/><stop offset=".45" stop-color="#f0abfc"/><stop offset="1" stop-color="#a21caf"/></linearGradient>
<linearGradient id="t" gradientUnits="userSpaceOnUse" x1="100" y1="0" x2="1900" y2="0"><stop offset="0" stop-color="#e9d5ff"/><stop offset=".18" stop-color="#c084fc"/><stop offset=".25" stop-color="#fff"/><stop offset=".32" stop-color="#c084fc"/><stop offset=".5" stop-color="#e9d5ff"/><stop offset=".68" stop-color="#c084fc"/><stop offset=".75" stop-color="#fff"/><stop offset=".82" stop-color="#c084fc"/><stop offset="1" stop-color="#e9d5ff"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="-900 0" dur="6s" repeatCount="indefinite"/></linearGradient>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000"/></pattern>
<clipPath id="r"><rect width="{w}" height="{h}" rx="14"/></clipPath>{clips}
<path id="n" d="{name}"/>
</defs>
<style>
.p{{fill:none;stroke:#fae8ff;stroke-width:3;stroke-linecap:round;stroke-dasharray:4 96;animation:p 3s linear infinite}}
@keyframes p{{from{{stroke-dashoffset:4}}to{{stroke-dashoffset:-96}}}}
.m{{fill:#e879f9;animation:m 9s linear infinite}}
@keyframes m{{0%{{transform:translateY(0);opacity:0}}20%{{opacity:.8}}100%{{transform:translateY(-330px);opacity:0}}}}
.d{{animation:d 14s ease-in-out infinite alternate}}
@keyframes d{{to{{transform:translate(190px,-46px)}}}}
.o{{transform-origin:1032px 236px;animation:o 4s ease-in-out infinite alternate}}
@keyframes o{{from{{transform:scale(.9);opacity:.7}}to{{transform:scale(1.12);opacity:1}}}}
.g{{opacity:0;animation:g 7s steps(1) infinite}}.g1{{animation-delay:.08s}}.g2{{animation-delay:.16s}}
@keyframes g{{0%{{opacity:0}}90%{{opacity:.95}}91.5%{{opacity:0}}94%{{opacity:.95}}95%{{opacity:0}}}}
{MOTION}
</style>
<g clip-path="url(#r)">
<rect width="{w}" height="{h}" fill="url(#sky)"/>
<ellipse class="d" cx="330" cy="420" rx="460" ry="200" fill="url(#b)"/>
<circle class="o" cx="1032" cy="236" r="310" fill="url(#a)"/>
<circle cx="1032" cy="236" r="128" fill="url(#sun)"/>
<path d="{roofs}" fill="#07030f"/>
{motes}
<g fill="none" stroke="#07030f" stroke-width="3">{wires}</g>
<g fill="none" stroke="#c084fc" stroke-opacity=".5" stroke-width="1">{wires}</g>
<g fill="#07030f" stroke="#6d28d9" stroke-width="1"><path d="M49 22h10l5 398H44Z"/><path d="M8 72h92v8H8Z"/><path d="M16 106h76v7H16Z"/><rect x="62" y="128" width="20" height="36" rx="4"/>{ins_l}</g>
<g fill="#07030f"><path d="M1023 10h18l9 410h-36Z"/><path d="M930 90h204v13H930Z"/><path d="M948 155h168v12H948Z"/><path d="M1026 166l-58-60h9l56 54ZM1038 166l58-60h-9l-56 54Z"/><rect x="1050" y="196" width="34" height="62" rx="6"/><path d="M1040 206h14v5h-14ZM1040 240h14v5h-14Z"/>{ins_r}</g>
{"".join(pulses)}
<use href="#n" fill="#07030f" x="6" y="7" opacity=".75"/>
<use href="#n" fill="url(#t)"/>
{glitch}
<path d="{role}" fill="#fff"/><path d="{focus}" fill="#d8b4fe"/>
<path d="{tag}" fill="#c4b5fd" opacity=".75"/>
<rect width="{w}" height="{h}" fill="url(#scan)" opacity=".16"/>
</g>
</svg>
''')


def badge(file, label, accent, icon=None):
    h, x = 44, 18
    ic = ""
    if icon:
        ic = f'<path transform="translate({x} 11) scale(.92)" d="{icon}" fill="{accent}"/>'
        x += 34
    d, end = text(label, "mono", 17, x, 28)
    w = round(end + 18)
    save(file, f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<style>.b{{stroke-dasharray:18 82;animation:b 4s linear infinite}}@keyframes b{{to{{stroke-dashoffset:-100}}}}{MOTION}</style>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="9" fill="#0d0620" stroke="#4c1d95" stroke-width="1.5"/>
<rect class="b" pathLength="100" x="1" y="1" width="{w-2}" height="{h-2}" rx="9" fill="none" stroke="{accent}" stroke-width="2" stroke-linecap="round"/>
{ic}<path d="{d}" fill="#f5f3ff"/>
</svg>
''')


def suite():
    w, top, row = 1200, 104, 58
    h = top + row * len(SUITE) + 18
    head, _ = text("Gemini Enterprise Agent Platform", "title", 31, 86, 58)
    body, n = "", 0
    for r, (label, items) in enumerate(SUITE):
        y = top + r * row
        d, _ = text(label, "mono", 20, 40, y + 27)
        body += f'<path d="{d}" fill="#a78bfa"/>'
        x = 196
        for it in items:
            d, end = text(it, "mono", 21, x + 18, y + 28)
            cw = end - x + 18
            body += (f'<rect class="c" style="animation-delay:{n*0.35:.2f}s" x="{x}" y="{y}" width="{cw:.0f}" height="42" rx="8"/>'
                     f'<path d="{d}" fill="#f5f3ff"/>')
            x, n = x + cw + 14, n + 1
    dur = n * 0.35 + 1
    alt = "Google Cloud agents: " + "; ".join(f"{a}: {', '.join(b)}" for a, b in SUITE)
    save("gcp-agents.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#07030f"/><stop offset="1" stop-color="#1e0d45"/></linearGradient></defs>
<style>.c{{fill:#160a33;stroke:#5b21b6;stroke-width:1.5;animation:c {dur:.1f}s ease-out infinite}}@keyframes c{{0%{{stroke:#f0abfc;fill:#581c87}}14%,100%{{stroke:#5b21b6;fill:#160a33}}}}{MOTION}</style>
<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/>
<path transform="translate(38 30) scale(1.45)" d="{GCP}" fill="#e879f9"/>
<path d="{head}" fill="#e9d5ff"/>
{body}
</svg>
''')


def now():
    import math
    w, h, tw, gap = 1200, 330, 360, 20
    head, _ = text("Now", "title", 31, 72, 58)
    # 1. boucle du cycle de dev  2. harness et ses agents  3. flux de tokens
    steps = "".join(f'<circle cx="{58*math.cos(a):.1f}" cy="{58*math.sin(a):.1f}" r="7"/>' for a in (math.pi / 3 * i for i in range(6)))
    loop = (f'<circle r="58" fill="none" stroke="#5b21b6" stroke-width="3"/><g fill="#a855f7">{steps}</g>'
            '<g class="spin"><path d="M0-58A58 58 0 0 1 58 0" fill="none" stroke="#f0abfc" stroke-width="5" stroke-linecap="round"/><circle cx="58" r="9" fill="#fff"/></g>')
    nodes = [(-112, -40), (-112, 40), (112, -40), (112, 40), (0, -60), (0, 60)]
    links = "".join(f'<path d="M0 0L{x} {y}" stroke="#5b21b6" stroke-width="2"/><path class="f" style="animation-delay:-{i*0.37:.2f}s" pathLength="100" d="M0 0L{x} {y}"/>' for i, (x, y) in enumerate(nodes))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#1e0d45" stroke="#c084fc" stroke-width="2.5"/>' for x, y in nodes)
    harness = f'{links}{dots}<rect class="beat" x="-27" y="-27" width="54" height="54" rx="12" fill="#a855f7" stroke="#f0abfc" stroke-width="2.5"/>'
    hs = [34, 62, 90, 48, 104, 72, 40, 96, 58, 80, 30, 66]
    bars = "".join(f'<rect class="bar" style="animation-delay:-{(i*0.29)%1.7:.2f}s" x="{-136+i*23}" y="{-b/2}" width="13" height="{b}" rx="4" fill="{c}"/>'
                   for i, b in enumerate(hs) for c in [["#7c3aed", "#a855f7", "#c084fc", "#e879f9"][i % 4]])
    body = ""
    for i, ((title, sub), art) in enumerate(zip(NOW, (loop, harness, bars))):
        x = 40 + i * (tw + gap)
        t, _ = text(title, "title", 27, x + 24, 262)
        d, _ = text(sub, "mono", 18, x + 24, 290)
        body += (f'<rect x="{x}" y="84" width="{tw}" height="222" rx="12" fill="#120829" stroke="#5b21b6" stroke-width="1.5"/>'
                 f'<g transform="translate({x + tw/2:.0f} 162)">{art}</g><path d="{t}" fill="#f5f3ff"/><path d="{d}" fill="#c4b5fd"/>')
    alt = "Now: " + "; ".join(f"{a}, {b}" for a, b in NOW)
    save("now.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}">
<defs><linearGradient id="bg" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#07030f"/><stop offset="1" stop-color="#1e0d45"/></linearGradient></defs>
<style>.spin{{animation:s 5s linear infinite}}@keyframes s{{to{{transform:rotate(360deg)}}}}
.f{{fill:none;stroke:#fae8ff;stroke-width:3;stroke-linecap:round;stroke-dasharray:14 86;animation:f 1.9s linear infinite}}@keyframes f{{from{{stroke-dashoffset:14}}to{{stroke-dashoffset:-86}}}}
.beat{{animation:b 1.9s ease-in-out infinite}}@keyframes b{{50%{{transform:scale(1.12)}}}}
.bar{{animation:k 1.7s ease-in-out infinite}}@keyframes k{{50%{{transform:scaleY(.35)}}}}
.live{{animation:l 1.6s ease-in-out infinite}}@keyframes l{{50%{{opacity:.25}}}}
{MOTION}</style>
<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/>
<circle class="live" cx="50" cy="47" r="8" fill="#e879f9"/><path d="{head}" fill="#e9d5ff"/>
{body}
</svg>
''')


hero()
now()
badge("badge-google-cloud.svg", "Google Cloud Partner", "#e879f9", GCP)
badge("badge-linkedin.svg", "linkedin", "#a78bfa")
suite()
