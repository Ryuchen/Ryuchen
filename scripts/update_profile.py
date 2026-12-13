"""Regenerate the two GitHub-backed parts of the profile using authenticated gh."""

import json
import subprocess
from collections import Counter
from datetime import date, datetime, timedelta
from html import escape
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
WEEKS = 13
QUERY = """
query($from: DateTime!, $to: DateTime!) {
  user(login: "Ryuchen") {
    pinnedItems(first: 6, types: [REPOSITORY]) {
      nodes {
        ... on Repository {
          nameWithOwner url visibility description isFork
          defaultBranchRef { name }
          latestRelease { tagName url }
        }
      }
    }
    contributionsCollection(from: $from, to: $to) {
      totalRepositoriesWithContributedCommits
      commitContributionsByRepository(maxRepositories: 100) {
        repository { visibility }
        contributions(first: 100) {
          pageInfo { hasNextPage }
          nodes { occurredAt commitCount }
        }
      }
    }
  }
}
"""

# Icons, display names, short captions and deep links for the featured projects.
PROJECTS = {
    "Ryuchen/Nexus-OPC": (
        "book",
        "Nexus-OPC",
        "《一人公司，27 位 AI 同事》",
        "阅读中文图文书",
        "blob/{branch}/README.zh-CN.md",
    ),
    "Ryuchen/BasaltBar": (
        "meter",
        "BasaltBar",
        "在 Mac 菜单栏看推理速度和显存",
        "使用指南",
        "blob/{branch}/README.zh-CN.md",
    ),
    "Ryuchen/omlx": (
        "chip",
        "oMLX",
        "用 C++ 在 M1 Max 上跑本地模型",
        "原生版",
        "blob/{branch}/local/m1max/README.md",
    ),
    "Ryuchen/FireWatch": (
        "chart",
        "FireWatch",
        "翻出当时的研报，复盘模拟交易",
        "吹哨人 · 研究流程",
        "#研究流程",
    ),
    "Ryuchen/CicadaX": (
        "cicada",
        "CicadaX",
        "点一下 AI 回答里的引文，跳回论文",
        "禅知 · 课程目录",
        "blob/{branch}/docs/learn/README.md",
    ),
    "Ryuchen/Sounds.Pilot": (
        "pad",
        "Sounds.Pilot",
        "电竞陪玩订单，从预约接单到对账",
        "领航 · 订单示例",
        "#order",
    ),
}


def project_cell(repo):
    key, url = repo["nameWithOwner"], escape(repo["url"])
    fallback = ("folder", key.split("/")[-1], repo["description"] or "", "", "")
    icon, name, caption, label, target = PROJECTS.get(key, fallback)
    links = []
    if target:
        branch = quote(repo["defaultBranchRef"]["name"])
        path = target.format(branch=branch)
        link = url + ("" if path.startswith("#") else "/") + path
        links.append(f'<a href="{link}">{label}</a>')
    if release := repo["latestRelease"]:
        links.append(f'<a href="{escape(release["url"])}">{escape(release["tagName"])}</a>')
    if repo["isFork"]:
        links.append("Fork")
    extra = f"<br />\n  <sub>{' · '.join(links)}</sub>" if links else ""
    return (
        '<td width="450" align="center" valign="top">\n'
        f'  <a href="{url}"><img src="assets/pins/{icon}.svg" width="48" alt="" /><br />'
        f"<strong>{escape(name)}</strong></a><br />\n"
        f"  {escape(' '.join(caption.split()))}{extra}\n</td>"
    )


def render_pins(repos):
    cells = [project_cell(r) for r in repos if r["visibility"] == "PUBLIC"]
    if not cells:
        return '<a href="https://github.com/Ryuchen?tab=repositories">浏览全部仓库 →</a>'
    rows = ["<tr>\n" + "\n".join(cells[i : i + 2]) + "\n</tr>" for i in range(0, len(cells), 2)]
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def public_commits(collection):
    groups = collection["commitContributionsByRepository"]
    if collection["totalRepositoriesWithContributedCommits"] > len(groups):
        raise ValueError("Incomplete repository list")
    days = Counter()
    for group in groups:
        if group["repository"]["visibility"] != "PUBLIC":
            continue
        contributions = group["contributions"]
        if contributions["pageInfo"]["hasNextPage"]:
            raise ValueError("Incomplete daily commit list")
        for node in contributions["nodes"]:
            days[date.fromisoformat(node["occurredAt"][:10])] += node["commitCount"]
    return days


def heatmap(days, start, today):
    scale = [
        (0, "#25334f"),
        (1, "#235866"),
        (5, "#248d88"),
        (20, "#44ccb1"),
        (50, "#9ef5cd"),
        (100, "#ffc37a"),
    ]
    total = sum(days.values())
    active = len(days)
    number_size = min(78, 450 // len(f"{total:,}"))
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="852" height="280" viewBox="0 0 852 280" role="img" aria-labelledby="title info">',
        f'<title id="title">{total:,} public commits on {active} active days</title>',
        f'<desc id="info">{start} to {today}. One column per week, Monday to Sunday. Public GitHub commit contributions only.</desc>',
        "<style>@media(max-width:600px){.axis{font-size:21px}.legend{font-size:18px}.heading{font-size:21px;letter-spacing:1px}.days{font-size:25px}.compact{display:inline}.full{display:none}}</style>",
        '<rect width="852" height="280" rx="14" fill="#11192f"/>',
        '<g font-family="ui-monospace, Menlo, Consolas, monospace" fill="#b3c2de" font-size="15">',
        '<path d="M30 35h7l4-9 7 19 5-10h8" stroke="#61ecd2" stroke-width="3" fill="none"/>',
        '<text class="heading" x="74" y="41" fill="#78efd5" font-weight="bold" letter-spacing="2">PUBLIC COMMITS</text>',
        f'<text x="26" y="124" fill="#fff1d2" font-size="{number_size}" font-weight="bold">{total:,}</text>',
        f'<text class="days" x="31" y="162" font-size="19" fill="#e1e9fa">{active} active days</text>',
        f'<text class="full" x="31" y="192">{start:%Y.%m.%d} – {today:%Y.%m.%d}</text>',
        f'<text class="compact" x="31" y="198" font-size="24" display="none">{start:%m.%d} – {today:%m.%d}</text>',
        '<g class="legend" text-anchor="middle" font-size="13">',
    ]
    for i, (limit, color) in enumerate(scale):
        x = 43 + 45 * i
        svg.append(f'<rect x="{x - 13}" y="218" width="26" height="12" rx="2" fill="{color}"/>')
        svg.append(f'<text x="{x}" y="251">{limit}{"+" if limit else ""}</text>')
    svg.append('</g><path d="M317 27v226" stroke="#32405d"/><g class="axis">')
    for row, name in enumerate(("Mon", "Wed", "Fri", "Sun")):
        svg.append(f'<text x="339" y="{70 + 60 * row}">{name}</text>')
    for col in range(WEEKS):
        monday = start + timedelta(weeks=col)
        x = 386 + col * 34
        sunday = min(monday + timedelta(days=6), today)
        starts_month = (monday - timedelta(days=1)).month != sunday.month
        if starts_month or (col == 0 and (sunday + timedelta(days=7)).month == sunday.month):
            svg.append(f'<text x="{x}" y="34" font-weight="bold">{sunday:%b}</text>')
        for row in range(7):
            day = monday + timedelta(days=row)
            if day > today:
                break
            count = days[day]
            color = next(c for n, c in reversed(scale) if count >= n)
            svg.append(
                f'<rect x="{x}" y="{52 + row * 30}" width="29" height="25" rx="4" fill="{color}"><title>{day} · {count}</title></rect>'
            )
    return "\n".join(svg + ["</g></g>", "</svg>", ""])


def main():
    today = datetime.now(ZoneInfo("Asia/Shanghai")).date()
    start = today - timedelta(weeks=WEEKS - 1, days=today.weekday())
    data = subprocess.check_output(
        [
            "gh",
            "api",
            "graphql",
            "-f",
            f"query={QUERY}",
            "-f",
            f"from={start}T00:00:00Z",
            "-f",
            f"to={today}T23:59:59Z",
        ]
    )
    user = json.loads(data)["data"]["user"]
    pins = render_pins(user["pinnedItems"]["nodes"])
    chart = heatmap(public_commits(user["contributionsCollection"]), start, today)
    readme = ROOT / "README.md"
    before, rest = readme.read_text(encoding="utf-8").split("<!-- pins:start -->")
    _, after = rest.split("<!-- pins:end -->")
    readme.write_text(
        f"{before}<!-- pins:start -->\n{pins}\n<!-- pins:end -->{after}", encoding="utf-8"
    )
    (ROOT / "assets/commits.svg").write_text(chart, encoding="utf-8")


if __name__ == "__main__":
    main()
