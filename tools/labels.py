"""Build the profile headings, links and dialogue panels using the bundled OFL fonts."""

import re
from base64 import b64encode
from pathlib import Path
from xml.sax.saxutils import escape

root = Path(__file__).resolve().parents[1]
folder = root / "assets" / "labels"
folder.mkdir(exist_ok=True)


def face(name):
    data = b64encode(
        (root / "assets" / "fonts" / (name + "-subset.woff2")).read_bytes()
    ).decode()
    return f"""<style>@font-face{{font-family:Cartridge;src:url(data:font/woff2;base64,{data}) format('woff2')}}text{{font-family:Cartridge,monospace}}</style>"""


def heading(text, index):
    # Short, fixed-width labels keep the command legible on narrow profiles.
    size = min(31, int(322 / (len(text) * 0.4)))
    color = ["#ef5047", "#41bfc3", "#edaa36", "#9371ce"][index % 4]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="390" height="68" viewBox="0 -16 390 68">
{face("vt323")}
<path d="M7 2H374L388 16V43L381 50H7L2 45V7Z" fill="#202840"/>
<path d="M7 4H373L386 17" fill="none" stroke="{color}" stroke-width="4"/>
<g transform="translate(27 26)" stroke="#12172a" stroke-width="3">
<circle r="16" fill="#fff8dc"/><path d="M-16 0a16 16 0 0 1 32 0Z" fill="{color}"/>
<circle r="6" fill="white"/><circle r="3" fill="#e2dfdb" stroke="none"/></g>
<text x="55" y="35" font-size="{size}" fill="#fff8dc">{escape(text)}</text>
</svg>"""


def title():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="620" height="94" viewBox="0 0 620 94">
{face("press-start-2p")}
<defs><path id="arc" d="M12 73Q310 25 608 73"/></defs>
<g font-size="39" text-anchor="middle" stroke-linejoin="round" paint-order="stroke fill">
<text stroke="#172751" stroke-width="13" transform="translate(0 6)"><textPath href="#arc" startOffset="50%">Vedant Mahajan</textPath></text>
<text fill="#ffda38" stroke="#2856ac" stroke-width="9"><textPath href="#arc" startOffset="50%">Vedant Mahajan</textPath></text>
</g></svg>"""


(folder / "name.svg").write_text(title(), encoding="utf-8")
for index, (name, text) in enumerate(
    re.findall(
        r'^## <img src="assets/labels/(\w+).svg" width="\d+" alt="(.*?)"',
        (root / "README.md").read_text(encoding="utf-8"),
        re.MULTILINE,
    )
):
    (folder / (name + ".svg")).write_text(heading(text, index), encoding="utf-8")

# Static profile controls. Each link stays a native anchor in the README.
ink = "#202840"
cream = "#fff8dc"
gold = "#ffcf47"
red = "#ef5047"
mint = "#69e7c6"
blue = "#67bafa"
violet = "#b899f8"


def write_tile(key, width, height, body):
    markup = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
{face("vt323")}
{body}
</svg>"""
    (folder / f"{key}.svg").write_text(markup, encoding="utf-8")


def lettering(x, y, words, size, color=cream, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{escape(words)}</text>'


def panel(w, h, accent, fill=ink):
    return f"""<path d="M8 2H{w - 8}V7H{w - 2}V{h - 7}H{w - 8}V{h - 2}H8V{h - 7}H2V7H8Z" fill="{fill}" stroke="{accent}" stroke-width="3"/>
<path d="M10 {h - 6}H{w - 10}" stroke="#0a1226" opacity=".35" stroke-width="4"/>"""


def ball(x, y, color):
    return f"""<g transform="translate({x} {y})" stroke="#12172a" stroke-width="2.5">
<circle r="12" fill="{cream}"/><path d="M-12 0a12 12 0 0 1 24 0Z" fill="{color}"/>
<circle r="4.5" fill="white"/><path d="M-7 -5l3 -2" stroke="white"/></g>"""


for key, words, color in [
    ("portfolio", "Portfolio", red),
    ("linkedin", "LinkedIn", blue),
    ("email", "Email", mint),
    ("leetcode", "LeetCode", gold),
    ("backend", "Backend", red),
    ("data", "Data + Messaging", mint),
    ("infra", "Infra + Cloud", gold),
    ("field", "Dex field", red),
    ("entry", "Entry", mint),
]:
    width = 48 + len(words) * 10
    body = panel(width, 42, color) + ball(21, 21, color) + lettering(39, 29, words, 24)
    # Keep gutters even when the social links wrap onto two rows on phones.
    if key in {"portfolio", "linkedin", "email", "leetcode"}:
        write_tile(key, width + 18, 54, f'<g transform="translate(9 6)">{body}</g>')
    else:
        write_tile(key, width, 42, body)

write_tile(
    "play",
    182,
    39,
    panel(182, 39, "#3762a8", gold)
    + ball(20, 19, red)
    + lettering(39, 26, "PLAY ROUTE 817", 21, ink)
    + '<path fill="#233864" d="M161 12v15l10-8z"/>',
)

# Match the horizontal Spotify embed so both pieces shrink together on mobile.
write_tile(
    "radio",
    460,
    40,
    panel(460, 40, "#95283e", "#cf3548")
    + ball(24, 20, red)
    + lettering(47, 27, "POKEGEAR RADIO", 24)
    + f'<path fill="{cream}" d="M79 11V9H81V7H85V9H83V11Z"/>'
    + '<path fill="#202840" d="M201 8H285L277 32H193Z"/>'
    + lettering(211, 26, "FM 817", 22, mint)
    + "".join(
        f'<path stroke="#88243b" stroke-width="4" d="M{x} 12l-5 16"/>'
        for x in range(301, 340, 8)
    )
    + lettering(353, 26, "SPOTIFY", 22)
    + f'<path fill="{gold}" d="M433 13v14l10-7z"/>',
)

for compact in (False, True):
    w, h = (360, 141) if compact else (800, 92)
    titles, lines = (
        (
            [
                "Backend Systems · Distributed Systems",
                "Cloud Infrastructure · AI Agents",
            ],
            [
                "I turn messy product ideas into APIs,",
                "workers, and queues that the next",
                "engineer can debug.",
            ],
        )
        if compact
        else (
            [
                "Backend Systems · Distributed Systems · Cloud Infrastructure · AI Agents"
            ],
            [
                "I turn messy product ideas into APIs, workers, and queues that the next engineer can debug."
            ],
        )
    )
    body = panel(w, h, "#4a6190")
    for i, line in enumerate(titles):
        body += lettering(
            w // 2,
            (28 + i * 23) if compact else 36,
            line,
            22 if compact else 26,
            gold,
            "middle",
        )
    for i, line in enumerate(lines):
        body += lettering(
            w // 2,
            (76 + i * 23) if compact else 69,
            line,
            19 if compact else 20,
            cream,
            "middle",
        )
    write_tile("intro-small" if compact else "intro", w, h, body)

# Use drawn arrowheads to avoid unsupported Unicode glyphs in the font subset.
for key, parts, color in [
    (
        "model",
        [
            "mental model: product flow",
            "API contract",
            "data model",
            "failure modes",
            "observability",
            "deploy",
        ],
        gold,
    ),
    (
        "path",
        [
            "request",
            "auth",
            "validate",
            "queue/cache",
            "db",
            "emit event",
            "trace/log/metric",
        ],
        mint,
    ),
    ("cycle", ["build", "observe", "break", "debug", "improve", "automate"], blue),
    (
        "reliability",
        ["reliability = good defaults", "observability", "graceful failure"],
        violet,
    ),
]:
    size = 24
    gap = 25
    width = round(28 + sum(map(len, parts)) * size * 0.4 + gap * (len(parts) - 1))
    body = panel(width, 46, color)
    x = 14
    for i, word in enumerate(parts):
        if i:
            if key == "reliability":
                body += lettering(x + 7, 30, "+", 25, color)
            else:
                body += f'<path d="M{x + 9} 16v14l9-7Z" fill="{color}"/>'
            x += gap
        body += lettering(x, 30, word, size, color if i == 0 else cream)
        x += len(word) * size * 0.4
    write_tile(key, width, 46, body)

for key, words, color in [
    ("species", "Species", red),
    ("category", "Category", gold),
    ("habitat", "Habitat", mint),
    ("abilities", "Abilities", blue),
    ("hidden", "Hidden ability", violet),
]:
    body = f'<path d="M2 6H146L154 17L146 28H2Z" fill="{ink}"/><path d="M2 6H7V28H2Z" fill="{color}"/>'
    write_tile(key, 156, 34, body + lettering(13, 23, words, 22, color))
