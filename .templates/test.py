import sys
from pathlib import Path

import pytest
from aocd.models import Puzzle

from advent_of_code.examples import load_examples

sys.path.insert(0, ".")
from day import Day
import day{number:02d} as solution
from day{number:02d} import *

# Load settings for this day; set LOAD = {{"typing": int}} etc. in day{number:02d}.py
LOAD = getattr(solution, "LOAD", {{}})

# Examples come from data/day{number:02d}.examples if you made one (`uv run examples`), else aocd's guess.
# Both live outside git, so no puzzle text lands in the repo.
YEAR = int(Path(__file__).resolve().parents[1].name)
EXAMPLES = load_examples(YEAR, {number})
try:
    PUZZLE = Puzzle(year=YEAR, day={number})
except Exception as err:  # no token
    PUZZLE = None
    print(f"aocd: no puzzle data ({{err}})")


def known_answer(part):
    """Your accepted answer once aocd has it, so solved days become regression tests."""
    try:
        return getattr(PUZZLE, "answer_" + part)
    except AttributeError:
        pytest.skip(f"part {{part}} not solved yet")
    except Exception as err:  # offline or server error
        pytest.skip(f"aocd could not check part {{part}}: {{err}}")


@pytest.fixture(scope="function")
def day():
    data = Path("data", "day{number:02d}.txt")
    if not data.is_file() or not data.read_text().strip():
        try:
            data.write_text(PUZZLE.input_data)
        except Exception as err:  # not unlocked yet, no token, offline
            pytest.skip(f"no puzzle input yet: {{err}}")
    return Day({number}).load(**LOAD)


## Part 1
@pytest.mark.parametrize("ex", EXAMPLES or [None], ids=lambda ex: "none" if ex is None else None)
def test_example(ex):
    if ex is None or ex.answer_a is None:
        pytest.skip("no example answer for part 1 (yet)")
    result = str(main(Day({number}).load(ex.input_data, **LOAD), part=1))
    print(ex.input_data)  # pytest shows this only when the test fails
    assert result == ex.answer_a, f"got {{result!r}}, expected {{ex.answer_a!r}}"


def test_part1(day):
    assert str(main(day, part=1)) == known_answer("a")


## Part 2
@pytest.mark.parametrize("ex", EXAMPLES or [None], ids=lambda ex: "none" if ex is None else None)
def test_example_p2(ex):
    if ex is None or ex.answer_b is None:
        pytest.skip("no example answer for part 2 (yet)")
    result = str(main(Day({number}).load(ex.input_data, **LOAD), part=2))
    print(ex.input_data)  # pytest shows this only when the test fails
    assert result == ex.answer_b, f"got {{result!r}}, expected {{ex.answer_b!r}}"


def test_part2(day):
    assert str(main(day, part=2)) == known_answer("b")