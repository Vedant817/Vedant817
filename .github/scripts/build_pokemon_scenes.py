#!/usr/bin/env python3
"""Build the composed Pokemon scene SVGs used by the profile README.

Design rationale (the "no scattered imgs" rule): instead of sprinkling
sprite <img> tags through the Markdown, each section is ONE crafted SVG
scene in which typography, landscape, sprites and motion are composed
together. Fonts (Press Start 2P / VT323, OFL, subsetted to ~7-10KB) and
animated GIF sprites are embedded as data URIs, because SVG-as-<img>
on GitHub cannot load external subresources. Verified in Chrome:
data-URI @font-face renders, and GIFs inside SVG-as-<img> animate.

Inputs are vendored under assets/fonts and assets/sprites; outputs are
committed under assets/. Re-run after changing inputs:
  python .github/scripts/build_pokemon_scenes.py
"""

import base64
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
_cache: dict[str, str] = {}


def b64(rel: str) -> str:
    if rel not in _cache:
        _cache[rel] = base64.b64encode((ASSETS / rel).read_bytes()).decode()
    return _cache[rel]


def font_css() -> str:
    pix = b64("fonts/press-start-2p-subset.woff2")
    vt = b64("fonts/vt323-subset.woff2")
    return (
        "<style>"
        f"@font-face{{font-family:'Press Start 2P';src:url(data:font/woff2;base64,{pix}) format('woff2');}}"
        f"@font-face{{font-family:'VT323';src:url(data:font/woff2;base64,{vt}) format('woff2');}}"
        ".pix{font-family:'Press Start 2P',monospace;}"
        ".vt{font-family:'VT323',monospace;}"
        ".outl{paint-order:stroke;stroke:#10233f;stroke-width:7px;stroke-linejoin:round;}"
        "</style>"
    )


def gif_image(sprite: str, x: float, y: float, w: float, h: float, extra: str = "") -> str:
    return (
        f'<image href="data:image/gif;base64,{b64(f"sprites/{sprite}.gif")}" '
        f'x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" {extra}/>'
    )


def pokeball(cx: float, cy: float, r: float, band: str = "#14102e", face: str = "#ffffff") -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{face}" stroke="{band}" stroke-width="3"/>'
        f'<path d="M {cx - r} {cy} A {r} {r} 0 0 1 {cx + r} {cy} Z" fill="#e3352b"/>'
        f'<rect x="{cx - r}" y="{cy - r * 0.09:.1f}" width="{2 * r}" height="{r * 0.18:.1f}" fill="{band}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.34:.1f}" fill="{face}" stroke="{band}" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.16:.1f}" fill="{band}"/>'
    )


def sparkle(x: float, y: float, s: float, delay: str, colour: str = "#ffcb05") -> str:
    return (
        f'<path d="M {x} {y - s} L {x + s * 0.32:.1f} {y - s * 0.32:.1f} L {x + s} {y} '
        f'L {x + s * 0.32:.1f} {y + s * 0.32:.1f} L {x} {y + s} L {x - s * 0.32:.1f} {y + s * 0.32:.1f} '
        f'L {x - s} {y} L {x - s * 0.32:.1f} {y - s * 0.32:.1f} Z" fill="{colour}">'
        f'<animate attributeName="opacity" values="0.1;1;0.1" dur="2.2s" begin="{delay}" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="rotate" values="0 {x} {y};90 {x} {y}" dur="2.2s" begin="{delay}" repeatCount="indefinite"/></path>'
    )


def cloud(x: float, y: float, dur: str, scale: float = 1.0) -> str:
    return (
        f'<g opacity="0.92"><animateTransform attributeName="transform" type="translate" '
        f'values="-60 0;60 0;-60 0" keyTimes="0;0.5;1" dur="{dur}" repeatCount="indefinite"/>'
        f'<g transform="translate({x} {y}) scale({scale})">'
        '<ellipse cx="0" cy="0" rx="46" ry="17" fill="#ffffff"/>'
        '<ellipse cx="-30" cy="5" rx="30" ry="13" fill="#ffffff"/>'
        '<ellipse cx="32" cy="5" rx="34" ry="14" fill="#ffffff"/>'
        '<ellipse cx="2" cy="-12" rx="28" ry="16" fill="#ffffff"/></g></g>'
    )


def cycling_phrases(x: float, y: float, phrases: list[str], size: int = 29, fill: str = "#16324f") -> str:
    out = []
    for i, phrase in enumerate(phrases):
        out.append(
            f'<text x="{x}" y="{y}" class="vt" font-size="{size}" fill="{fill}" opacity="0">{xml_escape(phrase)}'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.06;0.19;0.25;1" '
            f'calcMode="linear" dur="16s" begin="{i * 4}s" repeatCount="indefinite"/></text>'
        )
    return "".join(out)


# ---------------------------------------------------------------- hero scene
def hero_scene() -> str:
    party = [("1", "BULBASAUR"), ("4", "CHARMANDER"), ("7", "SQUIRTLE"),
             ("25", "PIKACHU"), ("94", "GENGAR"), ("133", "EEVEE")]
    walkers = []
    for i, (sprite, name) in enumerate(party):
        x = i * 96
        walkers.append(
            f'<ellipse cx="{x + 42}" cy="4" rx="32" ry="7" fill="#2c5f1e" opacity="0.35"/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" '
            f'keyTimes="0;0.5;1" dur="0.9s" begin="{i * 0.16:.2f}s" repeatCount="indefinite"/>'
            + gif_image(sprite, x, -88, 84, 84)
            + f'<text x="{x + 42}" y="22" class="vt" font-size="17" fill="#ffffff" '
              f'style="paint-order:stroke;stroke:#2c5f1e;stroke-width:4px" text-anchor="middle">{name}</text></g>'
        )
    rays = []
    for angle in range(0, 360, 45):
        rays.append(
            f'<line x1="952" y1="60" x2="952" y2="30" stroke="#ffd84d" stroke-width="6" stroke-linecap="round" '
            f'transform="rotate({angle} 952 92)"/>'
        )
    tufts = []
    for i, tx in enumerate(range(60, 1080, 130)):
        tufts.append(
            f'<g><animateTransform attributeName="transform" type="rotate" values="-4 {tx} 545;4 {tx} 545;-4 {tx} 545" '
            f'dur="{2.4 + (i % 3) * 0.5:.1f}s" begin="{i * 0.3:.1f}s" repeatCount="indefinite"/>'
            f'<path d="M {tx} 545 C {tx - 6} 528 {tx - 10} 522 {tx - 12} 514 M {tx} 545 C {tx} 526 {tx + 2} 518 {tx + 3} 510 '
            f'M {tx} 545 C {tx + 7} 529 {tx + 12} 524 {tx + 15} 517" fill="none" stroke="#2c5f1e" stroke-width="3" stroke-linecap="round"/></g>'
        )
    birds = []
    for i, (by, dur, begin) in enumerate([(150, "30s", "0s"), (208, "38s", "-12s")]):
        birds.append(
            f'<g opacity="0.75"><animateMotion dur="{dur}" begin="{begin}" repeatCount="indefinite" '
            f'path="M 540 {by} C 720 {by - 24} 940 {by + 18} 1180 {by - 10}"/>'
            f'<path d="M -13 0 Q -6 -7 0 0 Q 6 -7 13 0" fill="none" stroke="#16324f" stroke-width="2.5" stroke-linecap="round"/>'
            f'<animate attributeName="opacity" values="0.75;0.4;0.75" dur="1.6s" begin="{i * 0.4}s" repeatCount="indefinite"/></g>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="560" viewBox="0 0 1100 560" role="img" aria-labelledby="t d">
<title id="t">Vedant Mahajan — trainer on Route 817 with his party</title>
<desc id="d">A living landscape: the party walks Route 817 under a moving sky. Bulbasaur is data, Charmander deploy, Squirtle queues, Pikachu cache, Gengar observability, Eevee AI agents.</desc>
{font_css()}
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6db9f2"/><stop offset="0.62" stop-color="#c4ecff"/><stop offset="1" stop-color="#fff0ae"/></linearGradient>
<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#67b04c"/><stop offset="1" stop-color="#3e7d2a"/></linearGradient>
<clipPath id="round"><rect width="1100" height="560" rx="18"/></clipPath>
</defs>
<g clip-path="url(#round)">
<rect width="1100" height="400" fill="url(#sky)"/>
<g><animateTransform attributeName="transform" type="rotate" from="0 952 92" to="360 952 92" dur="90s" repeatCount="indefinite"/>{''.join(rays)}</g>
<circle cx="952" cy="92" r="36" fill="#ffd84d" stroke="#e8a93d" stroke-width="4"/>
{cloud(660, 150, "26s", 0.75)}{cloud(560, 52, "38s", 0.8)}{cloud(850, 200, "32s", 0.6)}
{''.join(birds)}
<polygon points="0,400 180,268 360,400" fill="#5d84ad" opacity="0.75"/>
<polygon points="250,400 470,238 690,400" fill="#4a739e" opacity="0.8"/>
<polygon points="640,400 840,282 1040,400" fill="#5d84ad" opacity="0.7"/>
<rect y="392" width="1100" height="168" fill="url(#grass)"/>
<path d="M -20 478 C 250 436 430 512 660 472 C 830 443 980 452 1140 482" fill="none" stroke="#e8d8a8" stroke-width="38" stroke-linecap="round"/>
<path d="M -20 478 C 250 436 430 512 660 472 C 830 443 980 452 1140 482" fill="none" stroke="#10233f" stroke-width="3" stroke-dasharray="16 14" stroke-linecap="round" opacity="0.55">
<animate attributeName="stroke-dashoffset" from="0" to="-60" dur="1.4s" repeatCount="indefinite"/></path>
{''.join(tufts)}
<g><animateMotion dur="26s" repeatCount="indefinite" rotate="0" path="M -640 442 C 250 400 430 476 660 436 C 830 407 980 416 1140 446"/>
<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.06;0.94;1" calcMode="linear" dur="26s" repeatCount="indefinite"/>
{''.join(walkers)}</g>
<g><animateMotion dur="26s" begin="-2.2s" repeatCount="indefinite" rotate="0" path="M -640 428 C 250 386 430 462 660 422 C 830 393 980 402 1140 432"/>
<g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="0.9s" repeatCount="indefinite"/>{pokeball(0, 0, 14)}</g></g>
</g>
<rect x="2" y="2" width="1096" height="556" rx="16" fill="none" stroke="#10233f" stroke-width="4"/>
<text x="44" y="84" class="pix outl" font-size="42" fill="#ffffff">VEDANT817</text>
<text x="47" y="122" class="pix" font-size="13" fill="#16324f">TRAINER CARD · ID No. 0817 · ROUTE 817</text>
{cycling_phrases(47, 166, ["backend systems · distributed systems", "queues · caches · logs · deploys", "cloud infrastructure · docker · kubernetes", "ai agents · retrieval · developer tools"])}
<rect x="47" y="184" width="420" height="13" rx="6" fill="#ffffff" stroke="#16324f" stroke-width="3" opacity="0.95"/>
<rect x="50" y="187" width="414" height="7" rx="3" fill="#e3352b"><animate attributeName="width" from="0" to="414" dur="3.2s" repeatCount="indefinite"/></rect>
<text x="47" y="222" class="vt" font-size="23" fill="#16324f">LV.27 · RANK B+ · BACKEND SYSTEMS</text>
{sparkle(430, 66, 11, "0s")}{sparkle(1010, 210, 9, "1.2s")}
</svg>'''


# ---------------------------------------------------------------- dex screen
def dex_screen() -> str:
    notes = ["compiles messy product ideas into", "apis, workers, queues & deployable", "systems — boring reliability,"]
    note_w = [392, 408, 340]
    note_parts, delay = [], 0.7
    for i, (line, w) in enumerate(zip(notes, note_w)):
        y = 360 + i * 33
        note_parts.append(
            f'<clipPath id="type{i}"><rect x="438" y="{y - 27}" width="0" height="34">'
            f'<animate attributeName="width" from="0" to="{w + 8}" dur="{len(line) * 0.045:.2f}s" begin="{delay:.2f}s" fill="freeze"/></rect></clipPath>'
            f'<text x="438" y="{y}" class="vt" font-size="27" fill="#243b58" clip-path="url(#type{i})">{xml_escape(line)}</text>'
        )
        delay += len(line) * 0.045 + 0.25
    rows = [("HABITAT", "production logs, queues & deploys · 2:00am"),
            ("ABILITIES", "idempotency · retry-with-budget · graceful degradation"),
            ("HIDDEN", "observability — sees the invisible failure")]
    row_parts = []
    for i, (label, value) in enumerate(rows):
        y = 208 + i * 50
        row_parts.append(
            f'<g opacity="0"><animate attributeName="opacity" values="0;1" keyTimes="0;1" dur="0.5s" begin="{0.25 + i * 0.35:.2f}s" fill="freeze"/>'
            f'<text x="438" y="{y}" class="pix" font-size="11" fill="#5b7050">{label}</text>'
            f'<text x="438" y="{y + 25}" class="vt" font-size="24" fill="#1d3317">{xml_escape(value)}</text></g>'
        )
    blink_lights = []
    for i, (cx, colour) in enumerate([(120, "#4da3ff"), (152, "#3fb950"), (184, "#ffcb05"), (216, "#ffd9d4")]):
        blink_lights.append(
            f'<circle cx="{cx}" cy="46" r="11" fill="{colour}" stroke="#7d1212" stroke-width="2">'
            f'<animate attributeName="opacity" values="1;0.35;1" dur="2.4s" begin="{i * 0.45}s" repeatCount="indefinite"/></circle>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="540" viewBox="0 0 1100 540" role="img" aria-labelledby="t d">
<title id="t">Pokedex entry 0817 — Vedant Mahajan, backend engineer</title>
<desc id="d">Dex screen: species backend engineer, habitat production logs, abilities idempotency, retry-with-budget and graceful degradation, hidden ability observability.</desc>
{font_css()}
<defs><clipPath id="screenRound"><rect x="70" y="86" width="960" height="368" rx="16"/></clipPath></defs>
<rect width="1100" height="540" rx="28" fill="#d62828" stroke="#7d1212" stroke-width="4"/>
{''.join(blink_lights)}
<text x="252" y="51" class="vt" font-size="21" fill="#ffd9d4">VEDANTDEX · MODEL VM-0817</text>
<rect x="70" y="86" width="960" height="368" rx="16" fill="#eef3d8" stroke="#10233f" stroke-width="4"/>
<g clip-path="url(#screenRound)">
<rect x="70" y="86" width="320" height="368" fill="#dcebc0"/>
<circle cx="230" cy="262" r="118" fill="#eef3d8" stroke="#16324f" stroke-width="4"/>
<circle cx="230" cy="262" r="96" fill="none" stroke="#b9c49a" stroke-width="3" stroke-dasharray="4 9">
<animateTransform attributeName="transform" type="rotate" from="0 230 262" to="360 230 262" dur="40s" repeatCount="indefinite"/></circle>
<ellipse cx="230" cy="368" rx="62" ry="10" fill="#9db98a" opacity="0.8"/>
{gif_image("25", 132, 168, 196, 196)}
<text x="230" y="414" class="pix" font-size="14" fill="#16324f" text-anchor="middle">No. 0817</text>
<text x="230" y="438" class="vt" font-size="21" fill="#5b7050" text-anchor="middle">electric / backend</text>
</g>
<text x="438" y="142" class="pix" font-size="24" fill="#1d3317">VEDANT MAHAJAN</text>
<text x="438" y="174" class="vt" font-size="26" fill="#5b7050">species: backend engineer — systems sub-type</text>
{''.join(row_parts)}
{''.join(note_parts)}
<rect x="786" y="400" width="13" height="26" fill="#1d3317"><animate attributeName="opacity" values="1;0;1" keyTimes="0;0.5;1" dur="1s" repeatCount="indefinite"/></rect>
<g transform="translate(88 492)">
<path d="M -26 -9 H -9 V -26 H 9 V -9 H 26 V 9 H 9 V 26 H -9 V 9 H -26 Z" fill="#10233f"/>
</g>
<circle cx="980" cy="486" r="17" fill="#ffcb05" stroke="#10233f" stroke-width="3"/>
<circle cx="932" cy="486" r="17" fill="#4da3ff" stroke="#10233f" stroke-width="3"/>
<g stroke="#7d1212" stroke-width="5" stroke-linecap="round"><line x1="560" y1="500" x2="620" y2="500"/><line x1="640" y1="500" x2="700" y2="500"/><line x1="720" y1="500" x2="780" y2="500"/></g>
{sparkle(1008, 118, 9, "0.3s", "#e3352b")}
</svg>'''


# ------------------------------------------------------------ evolution scene
def evolution_scene() -> str:
    stages = [
        ("172", "PICHU", "THE IDEA", ["messy idea, a doc,", "a 2am note"]),
        ("25", "PIKACHU", "API CONTRACT", ["auth → validate.", "idempotency key."]),
        ("26", "RAICHU", "DISTRIBUTED SYSTEM", ["queue → db → event.", "observe every hop."]),
    ]
    parts = []
    for i, (sprite, name, stage, desc) in enumerate(stages):
        cx = 195 + i * 355
        parts.append(
            f'<ellipse cx="{cx}" cy="252" rx="56" ry="10" fill="#d8c9a3">'
            f'<animate attributeName="rx" values="52;62;52" dur="1.3s" begin="{i * 0.35}s" repeatCount="indefinite"/></ellipse>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -9;0 0" keyTimes="0;0.5;1" dur="1.3s" begin="{i * 0.35}s" repeatCount="indefinite"/>'
            + gif_image(sprite, cx - 82, 76, 164, 164)
            + "</g>"
            + sparkle(cx - 62, 92, 8, f"{i * 0.4}s", "#e3352b")
            + f'<text x="{cx}" y="292" class="pix" font-size="15" fill="#10233f" text-anchor="middle">{name}</text>'
            + f'<text x="{cx}" y="318" class="vt" font-size="23" font-weight="700" fill="#e3352b" text-anchor="middle">{stage}</text>'
            + f'<text x="{cx}" y="344" class="vt" font-size="21" fill="#5b6b82" text-anchor="middle">{xml_escape(desc[0])}</text>'
            + f'<text x="{cx}" y="368" class="vt" font-size="21" fill="#5b6b82" text-anchor="middle">{xml_escape(desc[1])}</text>'
        )
        if i < 2:
            ax = cx + 118
            parts.append(
                f'<g><animateTransform attributeName="transform" type="translate" values="0 0;14 0;0 0" keyTimes="0;0.5;1" dur="1.15s" begin="{i * 0.3}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0.55;1;0.55" dur="1.15s" begin="{i * 0.3}s" repeatCount="indefinite"/>'
                f'<rect x="{ax}" y="158" width="58" height="16" rx="8" fill="#e3352b"/>'
                f'<path d="M {ax + 52} 144 L {ax + 84} 166 L {ax + 52} 188 Z" fill="#e3352b"/></g>'
            )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="430" viewBox="0 0 1100 430" role="img" aria-labelledby="t d">
<title id="t">Evolution of a request</title>
<desc id="d">Pichu the idea evolves into Pikachu the API contract, then Raichu the distributed system: request, auth, validate, queue and cache, database, event, trace and log.</desc>
{font_css()}
<rect width="1100" height="430" rx="18" fill="#fff8e6" stroke="#10233f" stroke-width="4"/>
<text x="42" y="52" class="pix" font-size="19" fill="#10233f">EVOLUTION OF A REQUEST</text>
<text x="42" y="82" class="vt" font-size="24" fill="#5b6b82">your request path, drawn as an evolution chain</text>
{''.join(parts)}
<rect x="42" y="386" width="1016" height="0" fill="none"/>
<text x="550" y="412" class="vt" font-size="23" fill="#16324f" text-anchor="middle">request → auth → validate → queue/cache → db → emit event → trace/log/metric</text>
</svg>'''


# ---------------------------------------------------------------- route map
def route_map() -> str:
    stops = [
        (185, 318, "1", "SERVICES", True), (445, 228, "2", "DISTRIBUTED", False),
        (675, 178, "3", "RUNTIME", False), (935, 152, "4", "AGENTS", False),
    ]
    parts = []
    for x, y, num, title, active in stops:
        fill = "#e3352b" if active else "#f8f0d8"
        tc = "#ffffff" if active else "#10233f"
        pulse = (
            f'<circle cx="{x}" cy="{y}" r="36" fill="none" stroke="#e3352b" stroke-width="3">'
            '<animate attributeName="r" values="34;54" dur="1.8s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="0.85;0" dur="1.8s" repeatCount="indefinite"/></circle>'
            if active else ""
        )
        parts.append(
            pulse
            + f'<circle cx="{x}" cy="{y}" r="27" fill="{fill}" stroke="#10233f" stroke-width="4"/>'
            + f'<text x="{x}" y="{y + 8}" class="pix" font-size="19" fill="{tc}" text-anchor="middle">{num}</text>'
            + f'<g transform="translate({x} {y - 78})"><rect x="-92" y="-21" width="184" height="42" rx="10" fill="#f8f0d8" stroke="#10233f" stroke-width="3"/>'
            + f'<text x="0" y="7" class="vt" font-size="24" font-weight="700" fill="#10233f" text-anchor="middle">{title}</text></g>'
            + f'<line x1="{x}" y1="{y - 27}" x2="{x}" y2="{y - 56}" stroke="#10233f" stroke-width="5"/>'
        )
    trees = []
    for i, (tx, ty) in enumerate([(90, 120), (1060, 300), (70, 360), (520, 330), (1010, 90)]):
        trees.append(
            f'<g><animateTransform attributeName="transform" type="rotate" values="-2 {tx} {ty + 26};2 {tx} {ty + 26};-2 {tx} {ty + 26}" dur="{2.8 + i * 0.4:.1f}s" begin="{i * 0.5}s" repeatCount="indefinite"/>'
            f'<rect x="{tx - 5}" y="{ty + 14}" width="10" height="18" fill="#7a4a21"/>'
            f'<circle cx="{tx}" cy="{ty}" r="24" fill="#2e7d46"/><circle cx="{tx - 18}" cy="{ty + 10}" r="16" fill="#359355"/><circle cx="{tx + 18}" cy="{ty + 10}" r="16" fill="#359355"/></g>'
        )
    walkers = []
    for i, sprite in enumerate(["25", "1", "7", "133"]):
        x = i * 62
        walkers.append(
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" keyTimes="0;0.5;1" dur="0.95s" begin="{i * 0.18}s" repeatCount="indefinite"/>'
            + gif_image(sprite, x, -56, 56, 56) + "</g>"
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="440" viewBox="0 0 1100 440" role="img" aria-labelledby="t d">
<title id="t">Route 817 — how Vedant works</title>
<desc id="d">An overworld route with four stops: services, distributed, runtime and agents. The party walks the route.</desc>
{font_css()}
<defs>
<pattern id="tiles" width="55" height="55" patternUnits="userSpaceOnUse"><rect width="55" height="55" fill="#5dbb63"/><rect width="27" height="27" fill="#57b35e"/><rect x="27" y="27" width="27" height="27" fill="#57b35e"/></pattern>
<clipPath id="round2"><rect width="1100" height="440" rx="18"/></clipPath>
</defs>
<g clip-path="url(#round2)">
<rect width="1100" height="440" fill="url(#tiles)"/>
<ellipse cx="300" cy="70" rx="180" ry="26" fill="#1d5c2e" opacity="0.14"><animateMotion dur="26s" repeatCount="indefinite" path="M -260 0 H 560"/></ellipse>
<path d="M -20 330 C 180 318 300 250 445 228 C 560 211 620 182 675 178 C 800 169 880 156 1140 168" fill="none" stroke="#e8d8a8" stroke-width="42" stroke-linecap="round"/>
<path d="M -20 330 C 180 318 300 250 445 228 C 560 211 620 182 675 178 C 800 169 880 156 1140 168" fill="none" stroke="#10233f" stroke-width="3" stroke-dasharray="15 13" stroke-linecap="round" opacity="0.5">
<animate attributeName="stroke-dashoffset" from="0" to="-56" dur="1.3s" repeatCount="indefinite"/></path>
{''.join(trees)}
<g><animateMotion dur="22s" repeatCount="indefinite" rotate="0" path="M -260 322 C 180 310 300 242 445 220 C 560 203 620 174 675 170 C 800 161 880 148 1140 160"/>
<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.06;0.94;1" calcMode="linear" dur="22s" repeatCount="indefinite"/>
{''.join(walkers)}</g>
{''.join(parts)}
</g>
<rect x="2" y="2" width="1096" height="436" rx="16" fill="none" stroke="#10233f" stroke-width="4"/>
<g transform="translate(36 30)"><rect x="0" y="0" width="300" height="64" rx="12" fill="#7a4a21" stroke="#10233f" stroke-width="3"/>
<text x="150" y="33" class="pix" font-size="17" fill="#f8f0d8" text-anchor="middle">ROUTE 817</text>
<text x="150" y="55" class="vt" font-size="20" fill="#e8d8a8" text-anchor="middle">pallet town → production</text></g>
</svg>'''


# --------------------------------------------------------------- badges scene
def badges_scene() -> str:
    def bolt(cx: float, cy: float) -> str:
        return f'<polygon points="{cx + 8},{cy - 30} {cx + -16},{cy + 6} {cx - 2},{cy + 6} {cx - 8},{cy + 30} {cx + 17},{cy - 5} {cx + 3},{cy - 5}" fill="#10233f"/>'

    def drop(cx: float, cy: float) -> str:
        return (f'<path d="M {cx} {cy - 30} C {cx + 17} {cy - 6} {cx + 24} {cy + 6} {cx + 24} {cy + 16} '
                f'A 24 24 0 1 1 {cx - 24} {cy + 16} C {cx - 24} {cy + 6} {cx - 17} {cy - 6} {cx} {cy - 30} Z" fill="#10233f"/>')

    def gear(cx: float, cy: float) -> str:
        teeth = "".join(
            f'<rect x="{cx - 5}" y="{cy - 30}" width="10" height="14" fill="#10233f" transform="rotate({a} {cx} {cy})"/>'
            for a in range(0, 360, 45)
        )
        return teeth + f'<circle cx="{cx}" cy="{cy}" r="19" fill="#10233f"/><circle cx="{cx}" cy="{cy}" r="8" fill="#f8f0d8"/>'

    badges = [
        (190, "#ffcb05", bolt, "BACKEND BADGE", ["Java · Spring Boot · Node/TS", "Python · FastAPI · REST APIs"]),
        (550, "#4da3ff", drop, "DATA BADGE", ["Postgres · Redis · Kafka", "MySQL · MongoDB · RabbitMQ"]),
        (910, "#c0c8d4", gear, "INFRA BADGE", ["Docker · Kubernetes · Linux", "AWS · Nginx · GitHub Actions"]),
    ]
    parts = []
    for i, (cx, colour, icon, title, lines) in enumerate(badges):
        parts.append(
            f'<clipPath id="badgeClip{i}"><circle cx="{cx}" cy="108" r="62"/></clipPath>'
            f'<circle cx="{cx}" cy="108" r="62" fill="{colour}" stroke="#f8f0d8" stroke-width="4"/>'
            f'<circle cx="{cx}" cy="108" r="50" fill="none" stroke="#10233f" stroke-width="2" stroke-dasharray="5 6" opacity="0.55"/>'
            + icon(cx, 108)
            + f'<g clip-path="url(#badgeClip{i})"><g transform="rotate(-18 {cx} 108)">'
              f'<rect x="{cx - 190}" y="36" width="46" height="150" fill="#ffffff" opacity="0.28">'
              f'<animate attributeName="x" from="{cx - 190}" to="{cx + 170}" dur="4.6s" begin="{i * 1.4}s" repeatCount="indefinite"/></rect></g></g>'
            + f'<text x="{cx}" y="206" class="pix" font-size="14" fill="#f8f0d8" text-anchor="middle">{title}</text>'
            + f'<text x="{cx}" y="238" class="vt" font-size="24" fill="#9fb4d8" text-anchor="middle">{xml_escape(lines[0])}</text>'
            + f'<text x="{cx}" y="266" class="vt" font-size="24" fill="#9fb4d8" text-anchor="middle">{xml_escape(lines[1])}</text>'
            + sparkle(cx + 52, 52, 8, f"{i * 0.6}s")
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="300" viewBox="0 0 1100 300" role="img" aria-labelledby="t d">
<title id="t">Gym badges — toolchain</title>
<desc id="d">Three gym badges: backend (Java, Spring Boot, Node, TypeScript, Python), data (Postgres, Redis, Kafka), infra (Docker, Kubernetes, AWS).</desc>
{font_css()}
<rect width="1100" height="300" rx="18" fill="#10233f" stroke="#10233f" stroke-width="4"/>
<rect x="3" y="3" width="1094" height="294" rx="15" fill="none" stroke="#33507a" stroke-width="2"/>
{''.join(parts)}
</svg>'''


def main() -> int:
    scenes = {
        "hero-scene.svg": hero_scene(),
        "dex-screen.svg": dex_screen(),
        "evolution-scene.svg": evolution_scene(),
        "route-map.svg": route_map(),
        "badges-scene.svg": badges_scene(),
    }
    for name, svg in scenes.items():
        path = ASSETS / name
        path.write_text(svg, encoding="utf-8")
        print(f"{name}: {len(svg.encode())} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
