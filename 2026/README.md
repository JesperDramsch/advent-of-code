# 🎄 Advent of Code 2026 🎄

Basically, I want to get back into writing code for the carpentry of it, as nowadays it's a lot of just prompting Claude.

So let's see what we can do without having an agent solve everything.

## Runtime Error Log

### 2026-12-01
- `AttributeError: 'Counter' object has no attribute 'least_common'. Did you mean: 'most_common'?` Had to try, right?

### 2026-12-02

-   `ValueError: invalid literal for int() with base 10: 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...'` Messed up the loader...
-   `KeyError: ('v', '.')` And the example from aocd isn't good.
-   `Wrong answer for part 1: 3792 (too low)` Genuine off-by-one error. What would aoc be without. "starting on 'r' that isn't in the input yet.
-   `AssertionError: assert '5' == '35'` Counting is hard...
-   `AssertionError: assert '25' == '30'` Counting is hard...
-   `AssertionError: assert '30' == '35'` Counting is hard...
-   `AssertionError: Failure for 'roygbv' with 5, expecting '11'` Wrote better errors!
-   `SyntaxError: invalid syntax` genuinely forgot how format() works over f-strings...
-   `AssertionError: Failure for 'rybryb' with 36, expecting '32'` Counting is still hard...
-   `AssertionError: Failure for 'rybryb' with 31, expecting '32'` Double the off-by-ones?! `dist = -1` was stupid if I just add it after anyways.
-   `AssertionError: Failure for 'vrvbvg' with 32, expecting '33'`
