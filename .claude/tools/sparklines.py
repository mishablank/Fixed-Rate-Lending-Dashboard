#!/usr/bin/env python3
"""Regenerate the chart paths in index.html from DefiLlama's daily series.

The page has no build step and no JavaScript, so its line charts are inline SVG
paths. This script is the only tooling behind them: it downloads each
protocol's series, simplifies it, and rewrites the `d` attributes of every
`<svg data-series="...">` in index.html. Standard library only.

    python3 .claude/tools/sparklines.py --as-of 2026-12-18 --write index.html

Without --write it only prints the summary table (first value, last value,
peak), which is what the captions and the cover chart are written from. The
numbers in the prose are NOT rewritten: update those by hand from the table.

--cache DIR keeps the downloaded JSON (DIR/<slug>.json) so a second run is
offline and reproducible.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

API = "https://api.llama.fi/protocol/{slug}"

# key in the page -> (DefiLlama slug, series). "tvl" is TVL net of borrowed
# funds; "borrowed" is active loans. Wildcat is drawn as credit outstanding
# because its lenders' money is lent out, so TVL alone understates it.
SERIES = {
    "midnight": ("morpho-midnight", "tvl"),
    "wildcat": ("wildcat-protocol", "borrowed"),
    "liquity": ("liquity-v2", "tvl"),
    "fira": ("fira", "tvl"),
    "firm": ("inverse-finance-firm", "tvl"),
    "exactly": ("exactly", "tvl"),
    "term": ("termfinance", "tvl"),
    "secured": ("secured-finance", "tvl"),
    "termmax": ("termmax", "tvl"),
}

# Small multiples: a 300 x 60 box, each panel scaled to its own peak.
W, H, PAD = 300.0, 60.0, 3.0
# Midnight chart: a 300 x 120 box on a fixed $0-$240M axis, from launch day.
BIG_W, BIG_H, BIG_YMAX = 300.0, 120.0, 240e6
BIG_START = dt.date(2026, 7, 21)


def load(slug: str, cache: Path | None) -> dict:
    if cache:
        for path in (cache / f"{slug}.json", cache / slug / "data.json"):
            if path.exists():
                return json.loads(path.read_text(encoding="utf-8"))
    request = urllib.request.Request(API.format(slug=slug), headers={"User-Agent": "sparklines"})
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()
    if cache:
        cache.mkdir(parents=True, exist_ok=True)
        (cache / f"{slug}.json").write_bytes(raw)
    return json.loads(raw)


def series(doc: dict, key: str, start: dt.date, end: dt.date) -> list[tuple[dt.date, float]]:
    points = doc["tvl"] if key == "tvl" else doc["chainTvls"][key]["tvl"]
    by_day = {}
    for point in points:
        day = dt.datetime.fromtimestamp(int(point["date"]), dt.timezone.utc).date()
        if start <= day <= end:
            by_day[day] = float(point["totalLiquidityUSD"])
    return sorted(by_day.items())


def simplify(points: list[tuple[float, float]], tolerance: float) -> list[tuple[float, float]]:
    """Ramer-Douglas-Peucker: drop points that move the line by less than `tolerance`."""
    if len(points) < 3:
        return points
    (x1, y1), (x2, y2) = points[0], points[-1]
    dx, dy = x2 - x1, y2 - y1
    norm = (dx * dx + dy * dy) ** 0.5 or 1e-9
    worst, index = 0.0, 0
    for i in range(1, len(points) - 1):
        x0, y0 = points[i]
        distance = abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / norm
        if distance > worst:
            worst, index = distance, i
    if worst > tolerance:
        return simplify(points[: index + 1], tolerance)[:-1] + simplify(points[index:], tolerance)
    return [points[0], points[-1]]


def num(value: float) -> str:
    text = f"{value:.1f}"
    return text[:-2] if text.endswith(".0") else text


def line(points: list[tuple[float, float]]) -> str:
    return "M" + " L".join(f"{num(x)} {num(y)}" for x, y in points)


def area(points: list[tuple[float, float]], floor: float) -> str:
    return line(points) + f" L{num(points[-1][0])} {num(floor)} L{num(points[0][0])} {num(floor)} Z"


def build(as_of: dt.date, cache: Path | None) -> tuple[dict, list[str]]:
    start = dt.date(as_of.year, 1, 1)
    span = (as_of - start).days
    paths: dict[str, dict[str, str]] = {}
    table = [f"{'series':10s} {'first':>22s} {'last':>22s} {'peak':>22s}"]
    docs = {}
    for key, (slug, kind) in SERIES.items():
        docs[key] = load(slug, cache)
        data = series(docs[key], kind, start, as_of)
        peak_day, peak = max(data, key=lambda p: p[1])
        xy = [((d - start).days / span * W, H - PAD - v / peak * (H - 2 * PAD)) for d, v in data]
        simple = simplify(xy, 0.8)
        paths[key] = {"s-area": area(simple, H), "s-line": line(simple)}
        table.append(
            f"{key:10s} {data[0][0]} {data[0][1] / 1e6:9.2f}M {data[-1][0]} {data[-1][1] / 1e6:9.2f}M"
            f" {peak_day} {peak / 1e6:9.2f}M"
        )

    big_span = (as_of - BIG_START).days
    big = {}
    for name, kind in (("tvl", "tvl"), ("loans", "borrowed")):
        data = [p for p in series(docs["midnight"], kind, BIG_START, as_of)]
        xy = [((d - BIG_START).days / big_span * BIG_W, BIG_H - v / BIG_YMAX * BIG_H) for d, v in data]
        big[name] = simplify(xy, 0.3)
        table.append(f"{'midnight-' + name:10s} {'':22s} {data[-1][0]} {data[-1][1] / 1e6:9.2f}M")
    paths["midnight-big"] = {
        "c-area": area(big["tvl"], BIG_H),
        "c-tvl": line(big["tvl"]),
        "c-loans": line(big["loans"]),
    }
    return paths, table


def rewrite(html: str, paths: dict[str, dict[str, str]]) -> tuple[str, int]:
    changed = 0

    def per_svg(match: re.Match) -> str:
        nonlocal changed
        key, inner = match.group(2), match.group(3)
        for css_class, d in paths[key].items():
            inner, n = re.subn(
                rf'(<path class="{css_class}"[^>]*? d=")[^"]*(")',
                lambda m: m.group(1) + d + m.group(2),
                inner,
            )
            if n != 1:
                raise SystemExit(f'{key}: expected one <path class="{css_class}">, found {n}')
            changed += 1
        return match.group(1) + inner + "</svg>"

    keys = "|".join(re.escape(k) for k in paths)
    html = re.sub(rf'(<svg[^>]* data-series="({keys})"[^>]*>)(.*?)</svg>', per_svg, html, flags=re.S)
    return html, changed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--as-of", required=True, help="last day to draw, YYYY-MM-DD")
    parser.add_argument("--cache", type=Path, help="directory for downloaded JSON")
    parser.add_argument("--write", type=Path, help="index.html to update in place")
    args = parser.parse_args()

    paths, table = build(dt.date.fromisoformat(args.as_of), args.cache)
    print("\n".join(table))
    if args.write:
        original = args.write.read_text(encoding="utf-8")
        updated, changed = rewrite(original, paths)
        args.write.write_text(updated, encoding="utf-8")
        state = "unchanged" if updated == original else "updated"
        print(f"{args.write}: {changed} paths written ({state})", file=sys.stderr)


if __name__ == "__main__":
    main()
