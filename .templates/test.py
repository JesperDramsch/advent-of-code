import sys
from pathlib import Path

import pytest
from aocd.models import Puzzle

sys.path.insert(0, ".")
from day import Day
from day{number:02d} import *

# Examples and answers come from aocd's local cache at test time, so no puzzle text lands in the repo
YEAR = int(Path(__file__).resolve().parents[1].name)
try:
    PUZZLE = Puzzle(year=YEAR, day={number})
    EXAMPLES = PUZZLE.examples
except Exception as err:  # not unlocked yet, no token, offline
    PUZZLE, EXAMPLES = None, []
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
    day = Day({number})
    day.load()
    return day


## Part 1
@pytest.mark.parametrize("ex", EXAMPLES or [None])
def test_example(ex):
    if ex is None or ex.answer_a is None:
        pytest.skip("no example answer for part 1 (yet)")
    assert str(main(Day({number}).load(ex.input_data), part=1)) == ex.answer_a


def test_part1(day):
    assert str(main(day, part=1)) == known_answer("a")


## Part 2
@pytest.mark.parametrize("ex", EXAMPLES or [None])
def test_example_p2(ex):
    if ex is None or ex.answer_b is None:
        pytest.skip("no example answer for part 2 (yet)")
    assert str(main(Day({number}).load(ex.input_data), part=2)) == ex.answer_b


def test_part2(day):
    assert str(main(day, part=2)) == known_answer("b")