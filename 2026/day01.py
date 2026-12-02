from day import Day
from aocd import submit
from collections import Counter
from math import prod

LOAD = {"typing": int}

def main(day, part=1):
    ids = Counter(day.data)
    if part == 1:
        nums = [x[0] for x in ids.most_common(3)]
    if part == 2:
        nums = [x[0] for x in ids.most_common()[-3:]]
    return prod(nums)

if __name__ == "__main__":
    day = Day(1)
    day.download()

    day.load(**LOAD)
    p1 = main(day)
    print(p1)
    submit(p1, part="a", day=1, year=2026)

    # day.load(**LOAD)
    p2 = main(day, part=2)
    print(p2)
    submit(p2, part="b", day=1, year=2026)
