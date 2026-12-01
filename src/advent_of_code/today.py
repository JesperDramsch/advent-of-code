import argparse
import os
import shutil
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
    parser.add_argument("--watch", action="store_true", help="re-run the tests every time a .py file is saved")
    args, pytest_args = parser.parse_known_args()

    test_file = Path("tests", f"test_day{args.day:02d}.py")
    if not (ROOT / str(args.year) / test_file).exists():
        create_dirs(args.day, args.year)

    os.chdir(ROOT / str(args.year))
    pytest_args = [str(test_file), "-rs", *pytest_args]

    if args.watch:
        ptw = shutil.which("ptw")
        if ptw is None:
            sys.exit("Watch mode needs pytest-watcher: uv add --dev pytest-watcher")
        # Watches the year folder; README and input files aren't .py, so logging never re-triggers a run
        os.execv(ptw, [ptw, "--now", "--clear", ".", *pytest_args])

    sys.exit(pytest.main(pytest_args))