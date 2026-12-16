"""Typeset the native README headings with local OFL fonts. Run after changing heading alt text."""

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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="390" height="52" viewBox="0 0 390 52">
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
        r'^## <img src="assets/labels/(\w+).svg" width="390" alt="(.*?)"',
        (root / "README.md").read_text(encoding="utf-8"),
        re.MULTILINE,
    )
):
    (folder / (name + ".svg")).write_text(heading(text, index), encoding="utf-8")
