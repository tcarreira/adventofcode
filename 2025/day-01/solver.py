#!/usr/bin/env python3

from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
""".strip()


def part1(p_input):
    solution = 0
    dial = 50

    for entry in p_input:
        d, n = entry[0], int(entry[1:])

        if d == "L":
            dial -= n
        if d == "R":
            dial += n
        dial = dial % 100

        if dial == 0:
            solution += 1

    return solution


def part2(p_input):
    solution = 0
    dial = 50

    for entry in p_input:
        d, n = entry[0], int(entry[1:])

        solution += (n-1) // 100
        n = n % 100

        started_at_zero = dial == 0
        if d == "L":
            dial -= n
        if d == "R":
            dial += n

        if not started_at_zero and (dial < 0 or dial > 100):
            solution += 1
        dial = dial % 100

        if dial == 0:
            solution += 1

    return solution


def main():
    raw_input = open(currdir.joinpath("input.txt")).read()
    # raw_input = test_input  # testing with the example - comment for real input

    # simple treat input
    p_input = [line for line in raw_input.splitlines()]
    # p_input = [int(line) for line in raw_input.splitlines()]

    print("Solution to Part 1:")
    print(part1(p_input))

    print("Solution to Part 2:")
    print(part2(p_input))


if __name__ == "__main__":
    main()
