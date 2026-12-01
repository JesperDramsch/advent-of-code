"""`uv run stars`: the year's stars per day, next to how many lines each day added to the error log."""

import argparse
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def year_block(readme: str, year: int) -> str:
    """The completion-status table for one year in the main README."""
    start = readme.find(f"### [{year}]")
    if start == -1:
        return ""
    end = readme.find("\n### [", start + 1)
    return readme[start : end if end != -1 else len(readme)]


def error_counts(year_dir: Path) -> dict[int, int]:
    """Error-log bullets per December date, read from the year's README."""
    readme = year_dir / "README.md"
    if not readme.exists():
        return {}
    counts, current = {}, None
    for line in readme.read_text(encoding="utf-8").splitlines():
        m = re.match(r"### \d{4}-12-(\d{2})\s*$", line)
        if m:
            current = int(m.group(1))
        elif current and line.startswith("-"):
            counts[current] = counts.get(current, 0) + 1
    return counts


def stars():
    parser = argparse.ArgumentParser(description="Stars and error-log lines per day")
    parser.add_argument("--year", type=int, default=datetime.now().year)
    year = parser.parse_args().year

    block = year_block((ROOT / "README.md").read_text(encoding="utf-8"), year)
    if not block:
        raise SystemExit(f"No {year} table in README.md; run `uv run new-year` first.")
    errors = error_counts(ROOT / str(year))
    started = {int(p.stem[3:]) for p in (ROOT / str(year)).glob("day[0-9][0-9].py")}

    def star(day, part):
        # A placeholder disappears once the test hook swaps it for a star
        return f"<!--{year}.{day:02d}.{part}-->" not in block

    days = sorted(started | set(errors) | {d for d in range(1, 26) for p in (1, 2) if star(d, p)})
    total = sum(star(d, p) for d in days for p in (1, 2))
    print(f"Advent of Code {year}: {total} ⭐\n")
    for d in days:
        parts = "".join("⭐" if star(d, p) else "· " for p in (1, 2))
        n = errors.get(d, 0)
        bar = "▪" * n
        print(f"  Day {d:2d}  {parts}  {bar} {n} logged" if n else f"  Day {d:2d}  {parts}")
