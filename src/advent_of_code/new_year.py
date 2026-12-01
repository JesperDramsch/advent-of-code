import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[1]


def new_year():
    year = datetime.now().year
    year_dir = ROOT / str(year)
    (year_dir / "tests").mkdir(parents=True, exist_ok=True)
    (year_dir / "data").mkdir(parents=True, exist_ok=True)

    link = year_dir / "utils"
    if not link.exists() and not link.is_symlink():
        if sys.platform == "win32":
            subprocess.check_call(f'mklink /J "{link}" "{PKG}"', shell=True)
        else:
            link.symlink_to(PKG, target_is_directory=True)

    shutil.copy(PKG / "day.py", year_dir)
    shutil.copy(ROOT / ".templates" / "conftest.py", year_dir / "tests")

    # Only on first run, so re-running never wipes the year's error log
    year_readme = year_dir / "README.md"
    if not year_readme.exists():
        now = datetime.now()
        year_readme.write_text(
            f"# 🎄 Advent of Code {year} 🎄\n\n ## Runtime Error Log\n\n### {year}-{now.month:02d}-{now.day:02d}\n\n",
            encoding="utf-8",
        )

    readme = ROOT / "README.md"
    old_readme = readme.read_text(encoding="utf-8")
    if str(year) in old_readme:
        print("Already updated!")
        return

    splitter = "## 🌟 Completion Status 🌟"
    # Newest year with a goals entry; years can be skipped, so not always year - 1
    last = max(map(int, re.findall(r"^### (\d{4})\s*$", old_readme, re.M)))
    goal_splitter = f"### {last}"

    intro, completion_status = old_readme.split(splitter)
    intro, goals = intro.split(goal_splitter, 1)

    comment = " <!--{y}.{d:02d}.{p}--> |"
    new_table = [
        "\n\n|        | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th | 11th | 12th | 13th |",
        "\n| ------ |" + " --- |" * 13,
        "\n| Part 1 |" + "".join(comment.format(y=year, d=day, p=1) for day in range(1, 14)),
        "\n| Part 2 |" + "".join(comment.format(y=year, d=day, p=2) for day in range(1, 14)),
        "\n\n|        | 14th | 15th | 16th | 17th | 18th | 19th | 20th | 21st | 22nd | 23rd | 24th | 25th |",
        "\n| ------ |" + " --- |" * 12,
        "\n| Part 1 |" + "".join(comment.format(y=year, d=day, p=1) for day in range(14, 26)),
        "\n| Part 2 |" + "".join(comment.format(y=year, d=day, p=2) for day in range(14, 26)),
        "",
    ]
    new_text = [intro, f"\n### {year}\n\n\n", goal_splitter, goals, splitter, f"\n### [{year}](./{year}/)"]
    readme.write_text("".join(new_text + new_table + [completion_status]), encoding="utf-8")
    print(f"Set up {year}.")


if __name__ == "__main__":
    new_year()
