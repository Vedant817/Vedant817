"""Build the public map, data and field report. No dependency beyond Python 3.11."""

import json
import os
import shutil
import subprocess
import urllib.request
from base64 import b64encode
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
IST = timezone(timedelta(hours=5, minutes=30))


def graphql(query):
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            json.dumps({"query": query}).encode(),
            {"Authorization": "Bearer " + token, "User-Agent": "route-817"},
        )
        with urllib.request.urlopen(req, timeout=40) as response:
            result = json.load(response)
    else:
        result = json.loads(
            subprocess.check_output(["gh", "api", "graphql", "-f", "query=" + query])
        )
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    return result["data"]


def activity(now):
    today = now.astimezone(UTC).date()
    years = range(2015, today.year + 1)
    totals = " ".join(
        f'y{year}:contributionsCollection(from:"{year}-01-01T00:00:00Z",'
        f'to:"{min(str(today), str(year) + "-12-31")}T23:59:59Z")'
        "{totalCommitContributions totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions}}"
        for year in years
    )
    start = today - timedelta(days=55)
    data = graphql(
        """
    query {
      user(login:"Vedant817") {
        contributions:contributionsCollection { repositoryContributions { totalCount } }
        owned:repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER) {
          nodes {stargazerCount} pageInfo {hasNextPage endCursor}
        }
        repositories(first:10,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER,
          orderBy:{field:PUSHED_AT,direction:DESC}) { nodes {name url isArchived pushedAt} }
        contributionsCollection(from:"STARTT00:00:00Z",to:"ENDT23:59:59Z") {
          contributionCalendar { weeks { contributionDays { date contributionCount } } }
        }
        TOTALS
      }
      active:search(type:ISSUE, first:1,
        query:"author:Vedant817 is:pr is:open is:public sort:updated-desc") {
        nodes { ... on PullRequest { title url updatedAt repository{nameWithOwner isPrivate} } }
      }
      merged:search(type:ISSUE, first:30,
        query:"author:Vedant817 is:pr is:public is:merged sort:updated-desc") {
        issueCount nodes { ... on PullRequest { title url mergedAt repository{nameWithOwner isPrivate} } }
      }
    }""".replace("START", str(start))
        .replace("END", str(today))
        .replace("TOTALS", totals)
    )
    user = data["user"]
    owned = user["owned"]
    stars = 0
    while True:
        stars += sum(repo["stargazerCount"] for repo in owned["nodes"])
        if not owned["pageInfo"]["hasNextPage"]:
            break
        cursor = json.dumps(owned["pageInfo"]["endCursor"])
        owned = graphql(
            'query { user(login:"Vedant817"){ repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,after:'
            + cursor
            + ") { nodes {stargazerCount} pageInfo {hasNextPage endCursor} } } }"
        )["user"]["repositories"]
    totals_by_kind = {
        kind: sum(user[f"y{year}"][f"total{kind}Contributions"] for year in years)
        for kind in ("Commit", "PullRequest", "Issue")
    }
    xp = sum(
        user[f"y{year}"]["contributionCalendar"]["totalContributions"] for year in years
    )
    days = {
        d["date"]: d["contributionCount"]
        for week in user["contributionsCollection"]["contributionCalendar"]["weeks"]
        for d in week["contributionDays"]
    }
    weeks = [
        sum(days[str(start + timedelta(days=i + j))] for j in range(7))
        for i in range(0, 56, 7)
    ]
    latest = next(
        repo
        for repo in user["repositories"]["nodes"]
        if repo["name"] != "Vedant817" and not repo["isArchived"] and repo["pushedAt"]
    )
    prs = sorted(
        [
            {
                "title": p["title"],
                "url": p["url"],
                "repo": p["repository"]["nameWithOwner"],
                "date": p["mergedAt"][:10],
            }
            for p in data["merged"]["nodes"]
            if p.get("mergedAt") and not p["repository"]["isPrivate"]
        ],
        key=lambda p: p["date"],
        reverse=True,
    )
    quest = next(
        (
            {
                "title": pr["title"],
                "url": pr["url"],
                "repo": pr["repository"]["nameWithOwner"],
                "updated": pr["updatedAt"][:10],
            }
            for pr in data["active"]["nodes"]
            if pr and pr.get("repository") and not pr["repository"]["isPrivate"]
        ),
        None,
    )
    return {
        "xp": xp,
        "trainer": {
            **totals_by_kind,
            "stars": stars,
            "repos": user["contributions"]["repositoryContributions"]["totalCount"],
        },
        "level": 1 + xp // 250,
        "remaining": 250 - xp % 250,
        "weeks": weeks,
        "merged": data["merged"]["issueCount"],
        "prs": prs[:8],
        "quest": quest,
        "latest": latest,
        "updated": now.isoformat(timespec="minutes"),
        "through": str(today),
    }


def world(now):
    local = now.astimezone(IST)
    season = (
        "winter"
        if local.month in (12, 1, 2)
        else "spring"
        if local.month < 6
        else "monsoon"
        if local.month < 10
        else "autumn"
    )
    hour = local.hour
    phase = (
        "night"
        if hour < 6 or hour >= 20
        else "dawn"
        if hour < 9
        else "day"
        if hour < 17
        else "dusk"
    )
    day = local.date().toordinal()
    friend = "nova" if day % 17 == 0 else ["sprig", "plum", "ember"][day % 3]
    festival = (
        local.month == 12 and local.day >= 20 or local.month == 1 and local.day <= 2
    )
    return {"season": season, "phase": phase, "friend": friend, "festival": festival}


def embed(name):
    return b64encode((SITE / name).read_bytes()).decode()


def picture(name, x, y, w, h, css=""):
    return (
        f'<image class="{css}" x="{x}" y="{y}" width="{w}" height="{h}" '
        f'href="data:image/png;base64,{embed(name + ".png")}"/>'
    )


def svg(w, h, content, style=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<style>
@font-face{{font-family:Pixel;src:url(data:font/woff2;base64,{embed("pixel.woff2")}) format('woff2')}}
text{{font-family:Arial,sans-serif;fill:#fff5ce}}.pixel{{font-family:Pixel,monospace}}
image{{image-rendering:pixelated}}{style}
</style>{content}</svg>"""


def banner(s):
    tint, opacity = {
        "night": ("#131847", 0.58),
        "dusk": ("#db5526", 0.26),
        "dawn": ("#ff9651", 0.18),
        "day": ("#ffffff", 0),
    }[s["phase"]]
    scene = picture(s["season"], 0, 0, 600, 336)
    scene += f'<rect width="600" height="336" fill="{tint}" opacity="{opacity}"/>'
    if s["phase"] == "night":
        scene += "".join(
            f'<rect x="{x}" y="{y}" width="6" height="6" fill="#ffdb70"/>'
            for x, y in [
                (56, 157),
                (87, 157),
                (201, 136),
                (403, 147),
                (530, 157),
                (340, 250),
                (110, 261),
                (500, 262),
            ]
        )
    if s["festival"]:
        scene += "".join(
            f'<circle cx="{x}" cy="{96 + x % 7}" r="2" fill="{c}"/>'
            for x, c in zip(range(5, 600, 10), ["#ff6a58", "#ffdb65", "#7dfff7"] * 20)
        )
    scene += '<g class="train">' + picture("train", 0, 288, 66, 24)
    crates = min(5, s.get("weeks", [0])[-1] // 50)
    if crates:
        scene += '<rect x="65" y="297" width="44" height="15" fill="#26233c"/>'
        scene += '<rect x="67" y="299" width="40" height="10" fill="#e1a345"/>'
        scene += "".join(
            f'<rect x="{68 + i * 8}" y="300" width="6" height="7" fill="#704343"/>'
            for i in range(crates)
        )
    scene += "</g>"
    scene += '<ellipse cx="274" cy="211" rx="19" ry="4" fill="#342642" opacity=".35"/>'
    scene += picture("pip", 259, 177, 30, 34, "pip") + picture(
        s["friend"], 297, 191, 22, 20, "pal"
    )
    scene += """<path fill="#22223b" d="M106 10H494V16H500V82H494V88H106V82H100V16H106Z"/>
    <rect x="106" y="16" width="388" height="66" fill="none" stroke="#ffcb62" stroke-width="2"/>
    <text class="pixel" x="300" y="60" font-size="31" text-anchor="middle">VEDANT817</text>"""
    scene += "".join(
        f'<path fill="#ffc852" d="M{x} 35l3 9 8 3-8 3-3 9-3-9-8-3 8-3Z"/>'
        for x in (135, 465)
    )
    return svg(
        600,
        336,
        scene,
        """
.train{transform:translateX(147px)}
@media (prefers-reduced-motion:no-preference){
.train{animation:ride 22s linear -10s infinite}
.pal{animation:hop 4s steps(3) infinite}
@keyframes ride{from{transform:translateX(610px)}to{transform:translateX(-115px)}}
@keyframes hop{0%,78%,100%{transform:none}88%{transform:translateY(-5px)}}
}""",
    )


def report(s, compact=False):
    width, height = (400, 318) if compact else (800, 178)
    body = f"""<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="#202840" stroke="#465477" stroke-width="2"/>
    <path fill="#d63b4b" d="M1 13Q1 1 13 1H302L281 40H1Z"/>
    <path fill="none" stroke="#ff7971" stroke-width="3" d="M12 4H297L279 38H3"/>
    <circle cx="25" cy="21" r="15" fill="#147bb4" stroke="#fff5ce" stroke-width="3"/>
    <circle cx="24" cy="19" r="10" fill="#49d9ff"/>
    <circle cx="21" cy="16" r="4" fill="white"/>
    <circle cx="246" cy="21" r="4" fill="#ffcd61"/>
    <circle cx="260" cy="21" r="4" fill="#74e3b1"/>
    <path d="M137 56V98M263 56V98M137 112V154M263 112V154" stroke="#41506f" stroke-width="2"/>"""
    gold, mint = "#ffcd61", "#74e3b1"

    def label(x, y, value, size=16, fill="#fff5ce", pixel=False, anchor="middle"):
        face = "pixel" if pixel else ""
        return f'<text class="{face}" x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" style="fill:{fill}">{value}</text>'

    body += label(51, 28, "TRAINER 0817", 14, pixel=True, anchor="start")
    body += label(380, 29, f"LV {s['level']}", 15, gold, True, "end")
    trainer = s["trainer"]
    metrics = [
        ("Commits", trainer["Commit"]),
        ("PRs opened", trainer["PullRequest"]),
        ("Public merges", s["merged"]),
        ("Issues", trainer["Issue"]),
        ("Repos", trainer["repos"]),
        ("Public stars", trainer["stars"]),
    ]
    for i, (name, value) in enumerate(metrics):
        x, y = 74 + (i % 3) * 126, 73 + (i // 3) * 56
        body += label(x, y, f"{value:,}", 15, gold, True)
        body += label(x, y + 21, name)

    if compact:
        body += '<path d="M18 163H382" stroke="#465173" stroke-width="2"/>'
    else:
        body += '<path d="M400 16V162" stroke="#465173" stroke-width="2"/>'
    body += (
        f'<g transform="translate({0 if compact else 400} {164 if compact else 8})">'
    )
    body += label(18, 25, f"{s['xp']:,} XP", 14, mint, True, "start")
    body += label(382, 25, f"{s['remaining']} XP to next level", anchor="end")
    body += '<rect x="18" y="35" width="364" height="9" fill="#464865"/>'
    body += f'<rect x="18" y="35" width="{364 * (s["xp"] % 250) / 250}" height="9" fill="{mint}"/>'
    for x in range(32, 382, 14):
        body += f'<path d="M{x} 35v9" stroke="#202840" stroke-width="2"/>'
    body += label(18, 67, "XP earned", anchor="start")
    body += """<rect x="18" y="73" width="364" height="50" rx="4" fill="#131d33"/>
    <path d="M18 89H382M18 105H382" stroke="#364565" stroke-dasharray="3 4"/>"""
    peak = max(1, max(s["weeks"]))
    for i, value in enumerate(s["weeks"]):
        x = 39 + i * 46
        h = round(46 * value / peak)
        color = gold if i == len(s["weeks"]) - 1 else mint
        body += (
            f'<rect x="{x - 15}" y="{121 - h}" width="30" height="{h}" fill="{color}"/>'
        )
        body += label(x, 142, value, 15, color)
    return svg(width, height, body + "</g>")


def trainer_card(s):
    body = '<rect width="100%" height="100%" fill="#202840" rx="10"/>'
    body += '<path d="M0 48H400" stroke="#f15a4a" stroke-width="5"/>'
    body += '<text class="pixel" x="18" y="32" font-size="15">TRAINER No. 0817</text>'
    rows = [
        ("Commits", "Commit"),
        ("Pull requests", "PullRequest"),
        ("Issues", "Issue"),
        ("Repos contributed to · 1 year", "repos"),
        ("Stars on public repos", "stars"),
    ]
    for i, (label, key) in enumerate(rows):
        y = 82 + i * 36
        body += f'<text x="18" y="{y}" font-size="19">{label}</text>'
        body += f'<text class="pixel" x="382" y="{y}" text-anchor="end" font-size="15" style="fill:#ffd457">{s["trainer"][key]:,}</text>'
    return svg(400, 246, body)


def build():
    now = datetime.now(IST)
    s = {**activity(now), **world(now)}
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for path in SITE.iterdir():
        if path.suffix in (".html", ".css", ".js", ".woff2", ".png", ".txt"):
            shutil.copyfile(path, dist / path.name)
    (dist / "activity.json").write_text(json.dumps(s, indent=2), encoding="utf-8")
    (dist / "activity.js").write_text(
        "window.activity=" + json.dumps(s) + ";", encoding="utf-8"
    )
    for name, content in [
        ("valley", banner(s)),
        ("trainer", trainer_card(s)),
        ("report", report(s)),
        ("compact", report(s, True)),
    ]:
        ElementTree.fromstring(content)
        (dist / f"{name}.svg").write_text(content, encoding="utf-8")
    print(
        s["season"], s["phase"], s["xp"], s["weeks"], s["merged"], s["latest"]["name"]
    )


if __name__ == "__main__":
    build()
