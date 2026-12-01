from day import Day

def main(day, part=1):
    if part == 1:
        pass
    if part == 2:
        pass

if __name__ == "__main__":
    # Quick look at both answers; `uv run submit` checks the examples and submits
    day = Day({number})
    day.download()

    day.load()
    print("Part 1:", main(day))

    day.load()
    print("Part 2:", main(day, part=2))