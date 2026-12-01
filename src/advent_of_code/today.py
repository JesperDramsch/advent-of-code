import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

import pytest

from advent_of_code.new_day import create_dirs

ROOT = Path(__file__).resolve().parents[2]


def today():
    """Run today's tests, setting the day up first if needed. Extra arguments go to pytest."""
    parser = argparse.ArgumentParser(description="Run the tests for one day (default: today)")
    parser.add_argument("--day", type=int, default=datetime.now().day)
    parser.add_argument("--year", type=int, default=datetime.now().year)
    args, pytest_args = parser.parse_known_args()

    test_file = Path("tests", f"test_day{args.day:02d}.py")
    if not (ROOT / str(args.year) / test_file).exists():
        create_dirs(args.day, args.year)

    os.chdir(ROOT / str(args.year))
    sys.exit(pytest.main([str(test_file), "-rs", *pytest_args]))