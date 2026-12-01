import argparse
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def create_dirs(number, year):
    filename = f"day{number:02d}"
    files = (filename + ".py", filename + ".txt", "test_" + filename + ".py")
    dirs = (".", "data", "tests")
    templates = ROOT / ".templates"
    template_day = (templates / "day.py").read_text()
    template_test = (templates / "test.py").read_text()

    for d, f in zip(dirs, files):
        there = ROOT / str(year) / d / f
        if there.exists():
            continue
        there.parent.mkdir(parents=True, exist_ok=True)
        if d == "tests":
            there.write_text(template_test.format(number=number))
        elif d == ".":
            there.write_text(template_day.format(number=number, year=year))
        else:
            there.touch()
    print(f"Set up {year} day {number}.")


def new_day():
    parser = argparse.ArgumentParser(description="Create Files")
    parser.add_argument("--day", help="Number of day", type=int, default=datetime.now().day)
    parser.add_argument("--year", help="Number of year", type=int, default=datetime.now().year)
    args = parser.parse_args()
    create_dirs(args.day, args.year)


if __name__ == "__main__":
    new_day()
