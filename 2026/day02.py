from day import Day
import numpy as np
from itertools import permutations
from collections import Counter

def get_positions(data):
    positions = {colour: set() for colour in set(data)}

    for idx, colour in enumerate(data):
        positions[colour].add(idx)
    
    return {c: np.array(sorted(idx)) for c, idx in positions.items()}


def rolling_distance(positions, position, instruct):
    current = positions[position]
    upcoming = positions[instruct]

    if upcoming > current:
        dist = upcoming - current
    else:
        dist = len(positions) - current + upcoming
    return dist

def calc_distances(positions):
    distances = dict()
    for a, b in permutations(positions.keys(), 2):
        distances[(a,b)] = rolling_distance(positions, a, b)
        distances[(a,a)] = len(positions)
    return distances


def prep_day(day):
    day.seq = "roygbv"
    day.positions = {col: int(pos[0]) for col, pos in get_positions(day.seq).items()}
    day.distances = calc_distances(day.positions)

def main(day, part=1):
    prep_day(day)
    travel = 0
    start = "r"
    if part == 1:        
        for instruct in day.data:
            travel += day.distances[start, instruct]
            start = instruct
        
    if part == 2:
        # Count how many times each colour exists
        counts = Counter(day.data)

        # Account for the "step to the first colour"
        travel += day.distances[(start, start)]

        while counts:

            # Calc how many times we can step in a cycle
            num = counts.pop(start)
            travel += (num - 1) * day.distances[(start, start)]

            # Find the next furthest colour
            dist = 0
            for candidate in counts.keys():
                if (cand_dist := day.distances[(start, candidate)]) > dist:
                    dist = cand_dist
                    next_start = candidate
            else:
                # Remember to add that distance and set the next start
                travel += dist
                start = next_start

    return travel

if __name__ == "__main__":
    # Quick look at both answers; `uv run submit` checks the examples and submits
    day = Day(2)
    day.download()

    day.load()
        
    print("Part 1:", main(day))

    #day.load()
    print("Part 2:", main(day, part=2))