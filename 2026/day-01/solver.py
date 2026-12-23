#!/usr/bin/env python3

from collections import Counter
from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
""".strip()


def part1(p_input):
    c = Counter(p_input)
    top3 = c.most_common(3)
    solution = int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])
    return solution


def part2(p_input):
    c = Counter(p_input)
    bottom3 = c.most_common()[-3:]
    solution = int(bottom3[0][0]) * int(bottom3[1][0]) * int(bottom3[2][0])
    return solution


def main():
    raw_input = open(currdir.joinpath("input.txt")).read()
    # raw_input = test_input  # testing with the example - comment for real input

    # simple treat input
    p_input = [line for line in raw_input.splitlines()]
    # p_input = [int(line) for line in raw_input.splitlines()]

    print("Solution to Part 1:") # 186276
    print(part1(p_input))

    print("Solution to Part 2:") # 193050
    print(part2(p_input))


if __name__ == "__main__":
    main()
