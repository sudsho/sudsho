"""Render a GitHub-style contribution calendar (with the yearly total) as SVG.

Reads the public calendar at github.com/users/<user>/contributions, the same
data the profile page shows, and writes contributions-light.svg and
contributions-dark.svg into the output folder.

Usage: python3 contributions_svg.py <github-user> <output-dir>
"""

import datetime as dt
import html
import os
import re
import sys
import urllib.request

CELL, GAP = 10, 3
STEP = CELL + GAP
PAD = 16          # inner padding of the bordered box
LABEL_W = 32      # room for Mon / Wed / Fri
TITLE_H = 30      # space above the box for the "N contributions" heading
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

THEMES = {
    "light": {
        "text": "#1f2328", "muted": "#59636e", "border": "#d1d9e0",
        "cell_stroke": "#1f2328",
        "levels": ["#eff2f5", "#aceebb", "#4ac26b", "#2da44e", "#116329"],
    },
    "dark": {
        "text": "#f0f6fc", "muted": "#9198a1", "border": "#3d444d",
        "cell_stroke": "#ffffff",
        "levels": ["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"],
    },
}


def fetch(user):
    req = urllib.request.Request(
        f"https://github.com/users/{user}/contributions",
        headers={"User-Agent": "contribution-graph-renderer"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


def parse(page):
    m = re.search(r'id="js-contribution-activity-description"[^>]*>(.*?)</h2>', page, re.S)
    if not m:
        sys.exit("Could not find the contribution total on the page.")
    title = " ".join(re.sub(r"<[^>]+>", " ", m.group(1)).split())

    tips = {}
    for tip in re.finditer(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)</tool-tip>', page):
        tips[tip.group(1)] = html.unescape(tip.group(2)).strip()

    days = []
    for tag in re.findall(r"<td\b[^>]*ContributionCalendar-day[^>]*>", page):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        if "data-date" not in attrs:
            continue
        days.append((
            dt.date.fromisoformat(attrs["data-date"]),
            int(attrs.get("data-level", "0")),
            tips.get(attrs.get("id", ""), ""),
        ))
    if len(days) < 300:
        sys.exit(f"Only found {len(days)} days; the page layout may have changed.")
    days.sort()
    return title, days


def render(title, days, theme, updated):
    t = THEMES[theme]
    first = days[0][0]
    start = first - dt.timedelta(days=(first.weekday() + 1) % 7)  # back to Sunday
    cells = []
    for day, level, tip in days:
        offset = (day - start).days
        cells.append((offset // 7, offset % 7, level, tip))
    ncols = max(c for c, *_ in cells) + 1

    width = PAD + LABEL_W + ncols * STEP + PAD
    box_y = TITLE_H
    months_y = box_y + PAD + 10
    grid_y = months_y + 8
    legend_y = grid_y + 7 * STEP + 18
    height = legend_y + PAD
    grid_x = PAD + LABEL_W

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}">',
        f'<style>text{{font-family:{FONT};}}</style>',
        f'<text x="1" y="19" font-size="16" fill="{t["text"]}">{html.escape(title)}</text>',
        f'<rect x="0.5" y="{box_y + 0.5}" width="{width - 1}" height="{height - box_y - 1}" '
        f'rx="6" fill="none" stroke="{t["border"]}"/>',
    ]

    # Month labels: one where the month changes, skipped if the next is too close.
    labels, prev = [], None
    for col in range(ncols):
        month = (start + dt.timedelta(weeks=col)).month
        if month != prev:
            labels.append((col, month))
            prev = month
    for i, (col, month) in enumerate(labels):
        if i + 1 < len(labels) and labels[i + 1][0] - col < 2:
            continue
        name = dt.date(2000, month, 1).strftime("%b")
        out.append(f'<text x="{grid_x + col * STEP}" y="{months_y}" font-size="12" '
                   f'fill="{t["text"]}">{name}</text>')

    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(f'<text x="{PAD}" y="{grid_y + row * STEP + 9}" font-size="12" '
                   f'fill="{t["text"]}">{name}</text>')

    for col, row, level, tip in cells:
        rect = (f'<rect x="{grid_x + col * STEP}" y="{grid_y + row * STEP}" width="{CELL}" '
                f'height="{CELL}" rx="2" fill="{t["levels"][level]}" '
                f'stroke="{t["cell_stroke"]}" stroke-opacity="0.06">')
        out.append(rect + (f"<title>{html.escape(tip)}</title></rect>" if tip else "</rect>"))

    # Footer: last-updated note on the left, Less/More legend on the right.
    out.append(f'<text x="{PAD}" y="{legend_y}" font-size="12" fill="{t["muted"]}">'
               f'Updated {updated}</text>')
    more_x = width - PAD - 28
    x = more_x - 6 - 5 * STEP + GAP
    out.append(f'<text x="{x - 6}" y="{legend_y}" font-size="12" text-anchor="end" '
               f'fill="{t["muted"]}">Less</text>')
    for level in range(5):
        out.append(f'<rect x="{x + level * STEP}" y="{legend_y - 9}" width="{CELL}" '
                   f'height="{CELL}" rx="2" fill="{t["levels"][level]}" '
                   f'stroke="{t["cell_stroke"]}" stroke-opacity="0.06"/>')
    out.append(f'<text x="{more_x}" y="{legend_y}" font-size="12" '
               f'fill="{t["muted"]}">More</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    user, out_dir = sys.argv[1], sys.argv[2]
    title, days = parse(fetch(user))
    updated = dt.datetime.now(dt.timezone.utc).strftime("%b %d, %Y").replace(" 0", " ")
    os.makedirs(out_dir, exist_ok=True)
    for theme in THEMES:
        path = os.path.join(out_dir, f"contributions-{theme}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(title, days, theme, updated))
    print(f"{title}: {len(days)} days written to {out_dir}")


if __name__ == "__main__":
    main()
