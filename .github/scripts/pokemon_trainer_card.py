#!/usr/bin/env python3
"""Generate the in-house Pokemon Trainer Card SVGs for the profile README.

Replaces the third-party github-readme-stats embed (Vercel + API rate limits
outside our control). Data comes from the GitHub GraphQL API using the
Actions built-in token; the workflow publishes the SVGs to the `output`
branch, so the README only ever references files in this repository.

Usage:
  GITHUB_TOKEN=... GITHUB_REPOSITORY_OWNER=... python pokemon_trainer_card.py
  python pokemon_trainer_card.py --demo        # snapshot data, no network
  python pokemon_trainer_card.py --stats-json stats.json
"""

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import date, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

API_URL = "https://api.github.com/graphql"

# Snapshot from the profile screenshot (2026-12) - demo/offline use only.
DEMO_STATS = {
    "commits": 3600,
    "prs": 279,
    "issues": 43,
    "contributed": 14,
    "stars": 1,
}

# House rank thresholds on total activity (commits + PRs + issues).
RANK_BANDS = [
    (20000, "S+"), (13000, "S"), (9000, "A+"), (6500, "A"),
    (4500, "A-"), (2500, "B+"), (1500, "B"), (500, "B-"),
]


def load_font_css() -> str:
    fonts_dir = Path(__file__).resolve().parents[2] / "assets" / "fonts"
    faces = []
    for family, fname in [("Press Start 2P", "press-start-2p-subset.woff2"), ("VT323", "vt323-subset.woff2")]:
        path = fonts_dir / fname
        if path.exists():
            faces.append(f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{base64.b64encode(path.read_bytes()).decode()}) format('woff2');}}")
    return "".join(faces)


def fmt(n: int) -> str:
    if n >= 1000:
        text = f"{n / 1000:.1f}".rstrip("0").rstrip(".")
        return f"{text}k"
    return f"{n:,}"


def rank_for(activity: int) -> str:
    for threshold, rank in RANK_BANDS:
        if activity >= threshold:
            return rank
    return "C"


def graphql(token: str, query: str, variables: dict) -> dict:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "vedant817-pokemon-trainer-card",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            body = json.load(response)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}: {detail}") from exc
    if body.get("errors"):
        raise RuntimeError("GitHub GraphQL error: " + json.dumps(body["errors"]))
    return body["data"]


def fetch_stars(token: str, user: str) -> int:
    query = """
    query($login: String!, $cursor: String) {
      user(login: $login) {
        repositories(first: 100, ownerAffiliations: OWNER, after: $cursor) {
          pageInfo { hasNextPage endCursor }
          nodes { stargazerCount }
        }
      }
    }
    """
    total = 0
    cursor = None
    for _ in range(10):  # hard cap: 1000 repos is far beyond this profile
        data = graphql(token, query, {"login": user, "cursor": cursor})
        repos = data["user"]["repositories"]
        total += sum(node.get("stargazerCount", 0) for node in repos["nodes"])
        if not repos["pageInfo"]["hasNextPage"]:
            break
        cursor = repos["pageInfo"]["endCursor"]
    return total


def fetch_stats(token: str, user: str) -> dict:
    # contributionsCollection rejects spans over 1 year, so all-time totals
    # are summed per calendar year (2015..now) in a single aliased query.
    today = date.today()
    fields = []
    for year in range(2015, today.year + 1):
        start = f"{year}-01-01T00:00:00Z"
        end = f"{today.isoformat()}T23:59:59Z" if year == today.year else f"{year}-12-31T23:59:59Z"
        fields.append(
            f"y{year}: contributionsCollection(from: \"{start}\", to: \"{end}\") {{"
            " totalCommitContributions totalPullRequestContributions totalIssueContributions }"
        )
    from_year = (today - timedelta(days=364)).isoformat() + "T00:00:00Z"
    fields.append(
        f'lastYear: contributionsCollection(from: "{from_year}", to: "{today.isoformat()}T23:59:59Z")'
        " { repositoryContributions { totalCount } }"
    )
    query = "query($login: String!) { user(login: $login) { " + " ".join(fields) + " } }"
    data = graphql(token, query, {"login": user})
    user_data = data.get("user")
    if not user_data:
        raise RuntimeError(f"GitHub user {user!r} was not found.")
    totals = {"commits": 0, "prs": 0, "issues": 0}
    for year in range(2015, today.year + 1):
        window = user_data.get(f"y{year}")
        if not window:
            continue
        totals["commits"] += int(window["totalCommitContributions"])
        totals["prs"] += int(window["totalPullRequestContributions"])
        totals["issues"] += int(window["totalIssueContributions"])
    totals["contributed"] = int(user_data["lastYear"]["repositoryContributions"]["totalCount"])
    totals["stars"] = fetch_stars(token, user)
    return totals


def pokeball(cx: float, cy: float, r: float, dark: bool) -> str:
    band = "#14102e" if dark else "#0d1117"
    face = "#f8f0d8" if dark else "#ffffff"
    return (
        f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="{face}" stroke="{band}" stroke-width="3"/>'
        f'<path d="M {cx - r} {cy} A {r} {r} 0 0 1 {cx + r} {cy} Z" fill="#e3352b"/>'
        f'<rect x="{cx - r}" y="{cy - 2}" width="{2 * r}" height="4" fill="{band}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.34}" fill="{face}" stroke="{band}" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r * 0.16}" fill="{band}"/></g>'
    )


def render_svg(stats: dict, dark: bool = False, font_css: str = "") -> str:
    width, height = 1100, 430
    if dark:
        bg, panel, main_bg = "#14102e", "#1d2f7a", "#16255e"
        text, muted, border = "#f8f0d8", "#b9c4ff", "#f8f0d8"
        accent, track = "#ffcb05", "#0d0a1f"
    else:
        bg, panel, main_bg = "#ffffff", "#f8f0d8", "#ffffff"
        text, muted, border = "#0d1117", "#57606a", "#0d1117"
        accent, track = "#e3352b", "#eaeef2"
    # (label, value, cap for bar, bar colour, tooltip suffix)
    rows = [
        ("TOTAL COMMITS (EXP)", stats["commits"], 5000, "#3fb950" if dark else "#1f883d", "all-time commits"),
        ("PULL REQUESTS", stats["prs"], 400, "#4da3ff" if dark else "#0969da", "all-time PRs opened"),
        ("ISSUES RESOLVED", stats["issues"], 100, "#ff8a3d" if dark else "#bc4c00", "all-time issues opened"),
        ("CONTRIBUTED TO", stats["contributed"], 25, "#c792ff" if dark else "#8250df", "repos contributed to, last year"),
        ("STARS EARNED", stats["stars"], 10, "#ffcb05" if dark else "#bf8700",
         "shiny - just the one" if stats["stars"] == 1 else "stars across own repos"),
    ]
    activity = stats["commits"] + stats["prs"] + stats["issues"]
    rank = rank_for(activity)
    bar_x, bar_w, row_y, row_h = 380, 640, 112, 58

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        "<title id=\"title\">Vedant Mahajan - Trainer Card (in-house GitHub stats)</title>",
        f'<desc id="desc">Commits {fmt(stats["commits"])}, pull requests {stats["prs"]}, '
        f'issues {stats["issues"]}, contributed to {stats["contributed"]} repositories, '
        f'stars {stats["stars"]}. Generated in-house; refreshed every 12 hours.</desc>',
        "<style>" + font_css +
        "text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;}"
        ".row .tip{opacity:0;transition:opacity .15s ease-in-out;}"
        ".pix{font-family:'Press Start 2P',monospace;}.vt{font-family:'VT323',monospace;}.row:hover .tip,.row:focus .tip{opacity:1;}"
        ".row .tip{pointer-events:none;}"
        ".row{outline:none;}"
        "</style>",
        f'<clipPath id="cardClip"><rect width="{width}" height="{height}" rx="18"/></clipPath>',
        f'<rect width="{width}" height="{height}" rx="18" fill="{bg}"/>',
        f'<g clip-path="url(#cardClip)"><rect x="0" y="0" width="340" height="{height}" fill="{panel}"/>'
        f'<rect x="340" y="0" width="4" height="{height}" fill="{border}"/></g>',
        f'<rect x="2" y="2" width="{width - 4}" height="{height - 4}" rx="16" fill="none" stroke="{border}" stroke-width="4"/>',
    ]

    # Rank badge with a slowly rotating dashed ring (SMIL).
    parts.append(
        f'<circle cx="170" cy="112" r="66" fill="none" stroke="{accent}" stroke-width="3" stroke-dasharray="10 8" opacity="0.85">'
        '<animateTransform attributeName="transform" type="rotate" from="0 170 112" to="360 170 112" dur="24s" repeatCount="indefinite"/>'
        "</circle>"
        f'<circle cx="170" cy="112" r="54" fill="{main_bg}" stroke="{border}" stroke-width="3"/>'
        f'<text x="170" y="104" font-size="13" letter-spacing="3" fill="{muted}" text-anchor="middle">RANK</text>'
        f'<text x="170" y="138" class="pix" font-size="29" fill="{text}" text-anchor="middle">{xml_escape(rank)}</text>'
    )
    # Left panel identity block.
    parts.append(
        f'<text x="170" y="222" font-size="21" font-weight="800" fill="{text}" text-anchor="middle">VEDANT MAHAJAN</text>'
        f'<text x="170" y="250" font-size="13" fill="{muted}" text-anchor="middle">backend engineer · ID No. 0817</text>'
        f'<text x="170" y="272" font-size="12" fill="{muted}" text-anchor="middle">curious systems gremlin</text>'
        f'<text x="170" y="294" font-size="12" fill="{muted}" text-anchor="middle">habitat: logs · queues · deploys</text>'
    )
    # Bobbing Pokeball (SMIL translate loop).
    parts.append(
        f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -8;0 0" keyTimes="0;0.5;1" dur="1.8s" repeatCount="indefinite"/>'
        + pokeball(170, 352, 34, dark)
        + "</g>"
    )
    # Twinkling sparkles.
    for sx, sy, delay in [(76, 200, "0s"), (272, 176, "0.6s"), (252, 318, "1.1s")]:
        parts.append(
            f'<path d="M {sx} {sy - 9} L {sx + 3} {sy - 3} L {sx + 9} {sy} L {sx + 3} {sy + 3} L {sx} {sy + 9} L {sx - 3} {sy + 3} L {sx - 9} {sy} L {sx - 3} {sy - 3} Z" fill="{accent}">'
            f'<animate attributeName="opacity" values="0.15;1;0.15" dur="2.4s" begin="{delay}" repeatCount="indefinite"/></path>'
        )

    # Stat rows with fill-on-load bars and hover tips.
    parts.append(
        f'<text x="{bar_x}" y="52" class="pix" font-size="14" fill="{accent}">BASE STATS - TRAINER CARD</text>'
        f'<text x="{width - 44}" y="52" font-size="12" fill="{muted}" text-anchor="end">in-house · actions cron</text>'
    )
    for i, (label, value, cap, colour, tip) in enumerate(rows):
        y = row_y + i * row_h
        fill_w = round(min(100.0, value / cap * 100) * bar_w / 100, 1)
        display = fmt(value) + (" ★" if label.startswith("STARS") else "")
        parts.append(
            f'<g class="row" tabindex="0" aria-label="{xml_escape(label)}: {value} - {xml_escape(tip)}">'
            f"<title>{xml_escape(label)}: {xml_escape(display)} ({xml_escape(tip)})</title>"
            f'<text x="{bar_x}" y="{y}" font-size="14" fill="{text}">{xml_escape(label)}</text>'
            f'<text x="{bar_x + bar_w}" y="{y}" class="vt" font-size="23" fill="{accent}" text-anchor="end">{xml_escape(display)}</text>'
            f'<rect x="{bar_x}" y="{y + 10}" width="{bar_w}" height="16" rx="8" fill="{track}" stroke="{border}" stroke-width="2"/>'
            f'<rect x="{bar_x + 2}" y="{y + 12}" width="{fill_w}" height="12" rx="6" fill="{colour}">'
            f'<animate attributeName="width" from="0" to="{fill_w}" dur="1.4s" begin="{0.25 + i * 0.25:.2f}s" fill="freeze"/>'
            "</rect>"
            f'<rect x="{bar_x}" y="{y - 16}" width="{bar_w}" height="46" fill="transparent"/>'
            f'<g class="tip"><rect x="{bar_x + bar_w - 280}" y="{y - 62}" width="280" height="46" rx="8" fill="{bg}" stroke="{border}" stroke-width="2"/>'
            f'<text x="{bar_x + bar_w - 140}" y="{y - 42}" font-size="12" font-weight="700" fill="{text}" text-anchor="middle">{xml_escape(display)} · {xml_escape(tip)}</text></g>'
            "</g>"
        )
    parts.append(
        f'<text x="{bar_x + bar_w}" y="{height - 18}" font-size="12" fill="{muted}" text-anchor="end">'
        "generated in-house · refreshed every 12 hours · no third-party stats API</text>"
        "</svg>"
    )
    return "".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="use built-in snapshot stats (no network)")
    parser.add_argument("--stats-json", help="read stats from a JSON file (commits/prs/issues/contributed/stars)")
    parser.add_argument("--out-dir", default="dist")
    args = parser.parse_args()

    if args.stats_json:
        stats = json.loads(Path(args.stats_json).read_text(encoding="utf-8"))
    elif args.demo:
        stats = dict(DEMO_STATS)
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        user = os.environ.get("GITHUB_REPOSITORY_OWNER") or os.environ.get("GITHUB_USER")
        if not token:
            print("GITHUB_TOKEN is required (or use --demo)", file=sys.stderr)
            return 2
        if not user:
            print("GITHUB_REPOSITORY_OWNER or GITHUB_USER is required", file=sys.stderr)
            return 2
        print(f"Fetching GitHub stats for {user}…")
        stats = fetch_stats(token, user)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "trainer-card.svg").write_text(render_svg(stats, dark=False, font_css=load_font_css()), encoding="utf-8")
    (out / "trainer-card-dark.svg").write_text(render_svg(stats, dark=True, font_css=load_font_css()), encoding="utf-8")
    print("stats:", stats)
    print(f"rank: {rank_for(stats['commits'] + stats['prs'] + stats['issues'])}")
    print(f"Wrote trainer-card SVGs to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
