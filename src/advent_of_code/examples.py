"""Hand-editable examples per day, in data/dayXX.examples (gitignored, like the inputs).

If that file exists, the tests use it instead of aocd's guess from the puzzle page.
`uv run examples` creates it from aocd's guess so you only fix what it got wrong.

Format: each example starts with a header line, then its input up to the next header.
Leave an answer empty or out until you know it.

    --- a=35 b=
    roygbv
    roygbv
    --- a=12
    second example input
"""

import argparse
import re
from datetime import datetime
from pathlib import Path

from aocd.models import Example, Puzzle

ROOT = Path(__file__).resolve().parents[2]
HEADER = re.compile(r"^--- ?(.*)$")
TEMPLATE_NOTE = "# Lines up here are comments. Fix inputs and answers below, add or delete --- blocks freely.\n"


def examples_path(year: int, day: int) -> Path:
    return ROOT / str(year) / "data" / f"day{day:02d}.examples"


def parse(text: str) -> list[Example]:
    examples, header, lines = [], None, []

    def flush():
        if header is not None:
            answers = dict(re.findall(r"([ab])=(\S*)", header))
            examples.append(Example("\n".join(lines).rstrip("\n"), answers.get("a") or None, answers.get("b") or None))

    for line in text.splitlines():
        m = HEADER.match(line)
        if m:
            flush()
            header, lines = m.group(1), []
        elif header is not None:
            lines.append(line)
    flush()
    return examples


def render(examples) -> str:
    blocks = [TEMPLATE_NOTE]
    for ex in examples:
        blocks.append(f"--- a={ex.answer_a or ''} b={ex.answer_b or ''}\n{ex.input_data.rstrip(chr(10))}\n")
    return "".join(blocks)


def load_examples(year: int, day: int) -> list[Example]:
    """Your edited examples if the file exists, otherwise aocd's guess. Empty if neither is available."""
    path = examples_path(year, day)
    if path.is_file():
        return parse(path.read_text(encoding="utf-8"))
    try:
        return list(Puzzle(year=year, day=day).examples)
    except Exception as err:  # not unlocked yet, no token, offline, parser gave up
        print(f"aocd: no examples ({err})")
        return []


def examples():
    parser = argparse.ArgumentParser(description="Create or show the editable examples file for a day")
    parser.add_argument("--day", type=int, default=datetime.now().day)
    parser.add_argument("--year", type=int, default=datetime.now().year)
    parser.add_argument("--reset", action="store_true", help="overwrite your edits with aocd's guess again")
    args = parser.parse_args()

    path = examples_path(args.year, args.day)
    if not path.is_file() or args.reset:
        try:
            guessed = list(Puzzle(year=args.year, day=args.day).examples)
        except Exception as err:
            print(f"aocd couldn't parse examples ({err}); starting with an empty block.")
            guessed = []
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(render(guessed or [Example("", None, None)]), encoding="utf-8")
        print(f"Wrote {len(guessed)} example(s) from aocd's guess.")

    found = parse(path.read_text(encoding="utf-8"))
    print(f"{path}\n")
    for i, ex in enumerate(found, 1):
        first = ex.input_data.splitlines()[0] if ex.input_data else "(empty)"
        print(f"  {i}. a={ex.answer_a} b={ex.answer_b}  {len(ex.input_data.splitlines())} lines, starts {first[:40]!r}")
