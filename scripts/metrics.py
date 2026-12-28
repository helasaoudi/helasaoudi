"""Draw the header and GitHub activity cards for the profile README."""
import datetime as dt
import json
import os
import urllib.request
from collections import Counter
from html import escape
from pathlib import Path

QUERY = """query($login: String!, $after: String) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
    repositories(first: 100, after: $after, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes { stargazerCount primaryLanguage { name } }
    }
  }
}"""

MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    "dark": dict(ink="#f0f6fc", mut="#9198a1",
                 heat=["#1b2129", "#5c3d1f", "#96602c", "#cf883f", "#f2a65a"],
                 lang=["#f2a65a", "#e5647d", "#6cb6d9", "#8fbf7f", "#b79be0", "#57606a"]),
    "light": dict(ink="#1f2328", mut="#59636e",
                  heat=["#ebeef1", "#f8dcbc", "#efb678", "#d9822b", "#99540f"],
                  lang=["#d9822b", "#c43d5a", "#2b7fa8", "#4f8a3f", "#7d5bb5", "#a5adb6"]),
}
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]

# GitHub does not share these with the workflow. Counted by hand for the year to 2026-12-28.
PRIVATE_COMMITS = 587
PRIVATE_PULL_REQUESTS = 243


def fetch(login, token):
    user, repos, after = None, [], None
    while True:
        body = json.dumps({"query": QUERY, "variables": {"login": login, "after": after}}).encode()
        req = urllib.request.Request("https://api.github.com/graphql", body, {
            "Authorization": f"bearer {token}", "Content-Type": "application/json",
            "User-Agent": "profile-metrics"})
        with urllib.request.urlopen(req, timeout=30) as res:
            data = json.load(res)
        if data.get("errors"):
            raise SystemExit(f"GitHub API error: {data['errors']}")
        user = data["data"]["user"]
        page = user["repositories"]
        repos += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            user["repositories"]["nodes"] = repos
            return user
        after = page["pageInfo"]["endCursor"]


def streaks(counts):
    longest = run = 0
    for n in counts:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # A day with nothing yet does not break the streak until it is over.
    tail = counts[:-1] if counts and not counts[-1] else counts
    current = 0
    for n in reversed(tail):
        if not n:
            break
        current += 1
    return current, longest


def render(user, theme):
    t = THEMES[theme]
    col = user["contributionsCollection"]
    cal = col["contributionCalendar"]
    weeks = cal["weeks"][-53:]
    repos = user["repositories"]["nodes"]
    current, longest = streaks([d["contributionCount"] for w in cal["weeks"] for d in w["contributionDays"]])
    out = []

    def text(x, y, s, size, fill, font=SANS, extra=""):
        out.append(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>')

    stats = [
        (cal["totalContributions"], "contributions"), (col["totalCommitContributions"] + PRIVATE_COMMITS, "commits"),
        (col["totalPullRequestContributions"] + PRIVATE_PULL_REQUESTS, "pull requests"), (longest, "day best streak"),
        (current, "day streak now"), (sum(r["stargazerCount"] for r in repos), "stars earned"),
    ]
    for i, (n, label) in enumerate(stats):
        x, y = (i % 3) * 220, 32 + (i // 3) * 68
        text(x, y, f"{n:,}", 32, t["ink"], extra='font-weight="700" letter-spacing="-.5"')
        text(x, y + 22, label, 15, t["mut"])

    top, last_month, last_x = 188, None, -99
    for i, w in enumerate(weeks):
        x = i * 12.1
        month = dt.date.fromisoformat(w["contributionDays"][0]["date"]).strftime("%b")
        if month != last_month:
            if x - last_x > 36 and x < 612:
                text(f"{x:.1f}", top - 9, month, 13, t["mut"], MONO)
                last_x = x
            last_month = month
        for d in w["contributionDays"]:
            fill = t["heat"][LEVELS.index(d["contributionLevel"])]
            out.append(f'<rect x="{x:.1f}" y="{top + d["weekday"] * 12.1:.1f}" width="10" height="10" rx="2" fill="{fill}"/>')

    langs = Counter(r["primaryLanguage"]["name"] for r in repos if r["primaryLanguage"])
    ranked = langs.most_common(5)
    rest = sum(langs.values()) - sum(n for _, n in ranked)
    if rest:
        ranked.append(("Other", rest))
    text(0, 311, "Main language of my public repos", 15, t["ink"])
    total, x = sum(n for _, n in ranked) or 1, 0
    width = 640 - 4 * max(len(ranked) - 1, 0)
    for i, (name, n) in enumerate(ranked):
        w = width * n / total
        out.append(f'<rect x="{x:.1f}" y="324" width="{w:.1f}" height="20" rx="4" fill="{t["lang"][i]}"/>')
        x += w + 4
        lx, ly = (i % 3) * 220, 370 + (i // 3) * 26
        out.append(f'<rect x="{lx}" y="{ly - 10}" width="11" height="11" rx="2" fill="{t["lang"][i]}"/>')
        text(lx + 19, ly, f"{name} {n}", 14, t["mut"], MONO)

    label = f"{cal['totalContributions']} contributions in the past year, longest streak {longest} days"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 406" width="640" height="406" '
            f'role="img" aria-label="{escape(label)}">\n' + "\n".join(out) + "\n</svg>\n")


def header(theme):
    t = THEMES[theme]
    parts = [("Weights", 7, 0), ("KV cache", 8, 160), ("Workspace", 1, 330), ("Other", 2, 505)]
    colors = t["lang"][:3] + t["lang"][-1:]
    out, x = [], 0
    for i, (name, gb, lx) in enumerate(parts):
        w = 628 * gb / 18
        out.append(f'<rect class="b" style="animation-delay:{.15 + i * .22:.2f}s" x="{x:.1f}" y="130" '
                   f'width="{w:.1f}" height="30" rx="4" fill="{colors[i]}"/>')
        out.append(f'<rect x="{lx}" y="176" width="11" height="11" rx="2" fill="{colors[i]}"/>')
        out.append(f'<text x="{lx + 19}" y="186" font-family="{MONO}" font-size="14" fill="{t["mut"]}">'
                   f'{name} <tspan fill="{t["ink"]}">{gb} GB</tspan></text>')
        x += w + 4
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 200" width="640" height="200" role="img" aria-label="Hela Saoudi, AI engineer and full-stack developer in Tunisia">
<style>.b{{transform-box:fill-box;transform-origin:left;animation:g .5s ease-out both}}@keyframes g{{from{{transform:scaleX(0)}}}}@media(prefers-reduced-motion:reduce){{.b{{animation:none}}}}</style>
<text x="-3" y="42" font-family="{SANS}" font-size="46" font-weight="700" letter-spacing="-1.2" fill="{t['ink']}">Hela Saoudi</text>
<text x="0" y="74" font-family="{SANS}" font-size="19" fill="{t['mut']}">AI engineer and full-stack developer in Tunisia</text>
<text x="0" y="118" font-family="{MONO}" font-size="14" fill="{t['ink']}">Where do 18 GB of GPU memory go?</text>
{chr(10).join(out)}
</svg>
"""


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent.parent / "assets"
    folder.mkdir(exist_ok=True)
    data = fetch(os.environ["LOGIN"], os.environ["GITHUB_TOKEN"])
    for name in THEMES:
        (folder / f"header-{name}.svg").write_text(header(name), encoding="utf-8")
        (folder / f"metrics-{name}.svg").write_text(render(data, name), encoding="utf-8")
