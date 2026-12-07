"""Builds the stats and languages cards for the profile README.

Runs in GitHub Actions with the repository's GITHUB_TOKEN, so the cards never
depend on an external service. Usage: python profile_cards.py <username> <out_dir>
"""

import json
import os
import sys
import urllib.request
from html import escape

QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    name
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar { totalContributions }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100, after: $cursor) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

# Markup and tooling files that say little about the languages someone writes.
IGNORED = {"HTML", "CSS", "SCSS", "Dockerfile", "Shell", "Batchfile", "Makefile", "Procfile"}

FONT = "'Segoe UI',Ubuntu,'Helvetica Neue',Arial,sans-serif"
BG = """
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0b1622"/><stop offset="1" stop-color="#1d4a5c"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{w}" height="{h}" rx="14" fill="url(#bg)" stroke="#38bdf8" stroke-opacity="0.25"/>
"""
STYLE = f"""
  <style>
    .t{{font:700 20px {FONT};fill:#e2e8f0}}
    .l{{font:500 15px {FONT};fill:#94a3b8}}
    .v{{font:700 22px {FONT};fill:#ffffff}}
    .s{{font:600 13px {FONT};fill:#cbd5e1}}
    .row{{animation:in .6s ease-out both}}
    @keyframes in{{from{{opacity:0;transform:translateX(-8px)}}to{{opacity:1;transform:none}}}}
  </style>
"""


def gql(token, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]


def collect(token, login):
    cursor, repos, user = None, [], None
    while True:
        user = gql(token, {"login": login, "cursor": cursor})
        page = user["repositories"]
        repos.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    # Every repository counts equally: its language mix is split into shares
    # that add up to 1, so one very large repository cannot dominate the card.
    langs = {}
    for repo in repos:
        edges = [e for e in repo["languages"]["edges"] if e["node"]["name"] not in IGNORED]
        repo_total = sum(e["size"] for e in edges)
        for e in edges:
            name = e["node"]["name"]
            share, color = langs.get(name, (0.0, e["node"]["color"] or "#888888"))
            langs[name] = (share + e["size"] / repo_total, color)
    cc = user["contributionsCollection"]
    return {
        "stars": sum(r["stargazerCount"] for r in repos),
        "repos": user["repositories"]["totalCount"],
        "followers": user["followers"]["totalCount"],
        "contributions": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "langs": sorted(langs.items(), key=lambda kv: -kv[1][0]),
    }


def stats_svg(s):
    w, h = 420, 200
    rows = [
        ("⭐", "Total stars", s["stars"]),
        ("📦", "Public repositories", s["repos"]),
        ("🔥", "Contributions (last year)", s["contributions"]),
        ("💾", "Commits (last year)", s["commits"]),
        ("🔀", "Pull requests (last year)", s["prs"]),
    ]
    body = []
    for i, (icon, label, value) in enumerate(rows):
        y = 70 + i * 26
        body.append(
            f'<g class="row" style="animation-delay:{i * 0.12:.2f}s">'
            f'<text x="24" y="{y}" class="l">{icon}  {escape(label)}</text>'
            f'<text x="{w - 24}" y="{y}" class="v" text-anchor="end" style="font-size:17px">{value:,}</text></g>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 1}" height="{h + 1}" viewBox="0 0 {w + 1} {h + 1}">'
        + STYLE
        + BG.format(w=w, h=h)
        + '<text x="24" y="38" class="t">GitHub stats</text>'
        + "".join(body)
        + "</svg>"
    )


def langs_svg(s, top=8):
    w, h = 420, 200
    langs = s["langs"][:top]
    total = sum(v[0] for _, v in langs) or 1
    bar, x = [], 24
    width = w - 48
    for name, (size, color) in langs:
        seg = width * size / total
        bar.append(f'<rect x="{x:.2f}" y="56" width="{max(seg, 0.5):.2f}" height="10" fill="{color}"/>')
        x += seg
    items = []
    for i, (name, (size, color)) in enumerate(langs):
        col, row = i % 2, i // 2
        cx, cy = 30 + col * 190, 100 + row * 26
        items.append(
            f'<g class="row" style="animation-delay:{i * 0.08:.2f}s">'
            f'<circle cx="{cx}" cy="{cy - 5}" r="6" fill="{color}"/>'
            f'<text x="{cx + 14}" y="{cy}" class="s">{escape(name)} '
            f'<tspan fill="#94a3b8">{100 * size / total:.1f}%</tspan></text></g>'
        )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w + 1}" height="{h + 1}" viewBox="0 0 {w + 1} {h + 1}">'
        + STYLE
        + BG.format(w=w, h=h)
        + '<text x="24" y="38" class="t">Most used languages</text>'
        + '<clipPath id="r"><rect x="24" y="56" width="372" height="10" rx="5"/></clipPath>'
        + f'<g clip-path="url(#r)">{"".join(bar)}</g>'
        + "".join(items)
        + "</svg>"
    )


def main():
    login, out = sys.argv[1], sys.argv[2]
    token = os.environ["GITHUB_TOKEN"]
    s = collect(token, login)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "stats.svg"), "w", encoding="utf-8") as f:
        f.write(stats_svg(s))
    with open(os.path.join(out, "languages.svg"), "w", encoding="utf-8") as f:
        f.write(langs_svg(s))
    print(json.dumps({k: v for k, v in s.items() if k != "langs"}), [n for n, _ in s["langs"][:8]])


if __name__ == "__main__":
    main()
