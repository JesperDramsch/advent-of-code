import argparse
from pathlib import Path
from functools import partial
import os


class Day:
    def __init__(self, day: int):

        self.day = day
        self.data = []

        self.debug = False

    def load(self, data: str = None, typing: type = None, sep: str = "\n", path: str = None):
        """Load the puzzle input into `self.data`, as the raw text by default.

        Args:
            data (str, optional): Use this text instead of the input file, e.g. an example.
            typing (type, optional): Split on `sep` and convert each piece, e.g. `int` or `str`.
                Leave out to get the text untouched and parse it in `main`.
            sep (str, optional): Separator used with `typing`. Defaults to "\n".
            path (str, optional): Input file. Defaults to data/dayXX.txt.

        Returns:
            Day: self, so `Day(1).load().data` works.
        """
        if data is None:
            path = path or f"data/day{self.day:02d}.txt"
            with open(path) as f:
                data = f.read()
        self.data = data

        if typing is not None:
            self.data = list(map(typing, self.data.strip().split(sep)))

        return self

    def apply(self, func, *args, **kwargs) -> list:
        """Apply a function to every element.
        Changes the original data.

        Args:
            func (function): Function to apply to every element in input

        Returns:
            list: Function applied to every element in input
        """

        mapfunc = partial(func, *args, **kwargs)
        self.data = list(map(mapfunc, self.data))
        return self

    def download(self):
        from aocd import get_data

        loc = Path("data", f"day{self.day:02d}.txt")
        with open(loc, "w") as fp:
            fp.write(get_data(day=self.day))