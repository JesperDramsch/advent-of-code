from day import Day

# How the input reaches main(): {{}} keeps the raw text, {{"typing": int}} gives one int per line,
# {{"typing": str, "sep": ","}} splits on commas. Tests and `uv run submit` use the same setting.
LOAD = {{}}

def main(day, part=1):
    if part == 1:
        pass
    if part == 2:
        pass

if __name__ == "__main__":
    # Quick look at both answers; `uv run submit` checks the examples and submits
    day = Day({number})
    day.download()

    day.load(**LOAD)
    print("Part 1:", main(day))

    day.load(**LOAD)
    print("Part 2:", main(day, part=2))