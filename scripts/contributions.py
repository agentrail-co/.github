"""Run with python3 scripts/contributions.py and an authenticated GitHub CLI."""

import json
import subprocess
import time
from bisect import bisect_right
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path


def github(path, *options):
    return subprocess.check_output(["gh", "api", path, *options], text=True)


def contributions(start, end):
    repos = github(
        "orgs/agentrail-co/repos?type=public&per_page=100",
        "--paginate", "--jq",
        '.[] | select(.visibility == "public" and .fork == false and .name != ".github") | .full_name',
    ).splitlines()
    counts = Counter()
    active = 0
    for repo in repos:
        # GitHub returns 202 with {} while it computes a new default branch's stats.
        for delay in (0, 3, 8, 20, 40):
            time.sleep(delay)
            raw = github(f"repos/{repo}/stats/commit_activity")
            weeks = json.loads(raw) if raw.strip() else []
            if isinstance(weeks, list):
                break
        else:
            raise RuntimeError(f"Stats unavailable for {repo}")

        has_commits = False
        for week in weeks:
            sunday = datetime.fromtimestamp(week["week"], timezone.utc).date()
            for offset, value in enumerate(week["days"]):
                day = sunday + timedelta(days=offset)
                if start <= day < end:
                    counts[day] += value
                    has_commits |= value > 0
        active += has_commits
    if not repos:
        raise RuntimeError("No public projects found")
    return counts, active


def calendar(start, end, counts, active):
    last = end - timedelta(days=1)
    dates = f"{start:%b %d, %Y} – {last:%b %d, %Y}"
    total = f"{sum(counts.values()):,} commits"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="562" height="176" viewBox="0 0 562 176" role="img">',
        f'<title>{total} across {active} public projects, {dates}</title>',
        '<desc>Daily commits on default branches, excluding merges. Each column starts on Sunday.</desc>',
        '<style>text{font:13px sans-serif;fill:#59636e}.total{font:bold 24px sans-serif;fill:#1f2328}',
        '.l0{fill:#ebedf0}.l1{fill:#9be9a8}.l2{fill:#40c463}.l3{fill:#30a14e}.l4{fill:#216e39}',
        '@media(prefers-color-scheme:dark){text{fill:#a5adb6}.total{fill:#f0f6fc}',
        '.l0{fill:#212830}.l1{fill:#0e4429}.l2{fill:#006d32}.l3{fill:#26a641}.l4{fill:#39d353}}</style>',
        f'<text x="2" y="55" class="total">{total}</text>',
        f'<text x="2" y="80">{active} public repositories</text>',
        f'<text x="2" y="102">{dates}</text>',
        '<text x="2" y="140">Less</text><text x="139" y="140">More</text>',
    ]
    for level in range(5):
        svg.append(f'<rect x="{40 + level * 19}" y="128" width="15" height="15" rx="3" class="l{level}"/>')
    for row, label in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        svg.append(f'<text x="271" y="{39 + row * 21}" text-anchor="end">{label}</text>')
    for i in range((end - start).days):
        day = start + timedelta(days=i)
        col, row = divmod(i, 7)
        x, y = 278 + col * 21, 26 + row * 21
        if row == 0 and (day.day <= 7 or (i == 0 and (day + timedelta(weeks=1)).month == day.month)):
            svg.append(f'<text x="{x}" y="16">{day:%b}</text>')
        count = counts[day]
        level = bisect_right([1, 4, 10, 25], count)
        unit = "commit" if count == 1 else "commits"
        svg.append(f'<rect x="{x}" y="{y}" width="17" height="17" rx="3" class="l{level}">'
                   f'<title>{day}: {count} {unit}</title></rect>')
    return "\n".join([*svg, "</svg>", ""])


if __name__ == "__main__":
    today = datetime.now(timezone.utc).date()
    end = today - timedelta(days=today.isoweekday() % 7)
    start = end - timedelta(weeks=13)
    chart = calendar(start, end, *contributions(start, end))
    Path("profile/contributions.svg").write_text(chart, encoding="utf-8")
