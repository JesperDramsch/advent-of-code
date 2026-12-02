"""`uv run submit`: check the examples, run on your input, confirm, submit, and log wrong answers."""

import argparse
import importlib
import os
import sys
from datetime import datetime
from pathlib import Path

import pytest
from aocd.models import Puzzle
from aocd.post import submit as aocd_submit

from advent_of_code.errorlog import log_error

ROOT = Path(__file__).resolve().parents[2]
RIGHT = "That's the right answer"


def pick_part(puzzle, wanted):
    if wanted:
        return "ab"[wanted - 1]
    if not puzzle.answered_a:
        return "a"
    if not puzzle.answered_b:
        return "b"
    return None


def run_tests(test_file, selector):
    """pytest's exit code for the selected tests; 5 means none were selected, which is fine."""
    return pytest.main([str(test_file), "-q", "-rs", "-k", selector, "-p", "no:cacheprovider"])


def submit():
    parser = argparse.ArgumentParser(description="Submit today's answer (default: the next unsolved part)")
    parser.add_argument("--day", type=int, default=datetime.now().day)
    parser.add_argument("--year", type=int, default=datetime.now().year)
    parser.add_argument("--part", type=int, choices=(1, 2))
    parser.add_argument("--force", action="store_true", help="submit even if the examples fail")
    parser.add_argument("-y", "--yes", action="store_true", help="skip the confirmation prompt")
    args = parser.parse_args()

    year_dir = ROOT / str(args.year)
    os.chdir(year_dir)
    sys.path.insert(0, str(year_dir))
    puzzle = Puzzle(year=args.year, day=args.day)

    part = pick_part(puzzle, args.part)
    if part is None:
        sys.exit(f"Day {args.day} is already done: ⭐⭐")
    n = "ab".index(part) + 1
    test_file = Path("tests", f"test_day{args.day:02d}.py")

    # 1. Examples first: a failing example usually means a wrong answer and a lockout
    examples = "test_example and not p2" if part == "a" else "test_example_p2"
    if run_tests(test_file, examples) not in (0, 5) and not args.force:
        sys.exit(f"Part {n} examples fail, not submitting. Use --force to submit anyway.")

    # 2. Same input loading as the test fixture
    data = Path("data", f"day{args.day:02d}.txt")
    if not data.is_file() or not data.read_text().strip():
        data.write_text(puzzle.input_data)
    from day import Day

    solution = importlib.import_module(f"day{args.day:02d}")
    answer = solution.main(Day(args.day).load(**getattr(solution, "LOAD", {})), part=n)
    if answer is None:
        sys.exit(f"main() returned None for part {n}; nothing to submit.")

    # 3. Confirm and submit; aocd refuses known-wrong and repeated answers on its own
    if not args.yes and input(f"\nSubmit {answer!r} for {args.year} day {args.day} part {n}? [y/N] ").strip().lower() != "y":
        sys.exit("Not submitted.")
    before = len(puzzle.submit_results)
    aocd_submit(answer, part=part, day=args.day, year=args.year, reopen=False)

    results = puzzle.submit_results
    if len(results) == before:
        return  # aocd blocked it locally and printed why
    message = results[-1]["message"]
    if message.startswith(RIGHT):
        run_tests(test_file, f"test_part{n}")  # sets the README star
    elif "not the right answer" in message:
        hint = " (too high)" if "too high" in message else " (too low)" if "too low" in message else ""
        log_error(year_dir, f"Wrong answer for part {n}: {answer}{hint}")
