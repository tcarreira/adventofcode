#!/usr/bin/env python3

from collections import Counter
from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
obbvb
roygbv
vbgyor
vvvvvv
groovyyoyo
""".strip()


def part1(p_input):
    pattern="roygbv" # repeats
    L=len(pattern)
    solution=0

    for instr in p_input:
        current=0
        walked=0
        for next in instr:
            w1 = pattern[(current+1)%L:].find(next)+1
            w2 = 0
            if w1 == 0:
                w1 = L-current
                w2 = pattern.find(next)

            # print("debug", walked, current, w1, w2)
            walked += (w1+w2)
            current = walked%L

        solution=walked
        # print("solution1:", solution)
    return solution


def part2(p_input):
    pattern="roygbv" # repeats
    L=len(pattern)

    instr = p_input[-1]
    counts = Counter(instr)

    solution = L*counts[pattern[0]]
    for c in pattern[:0:-1]:
        if counts[c] > 0:
            solution += (L-1)
            solution += L*(counts[c]-1)
        else:
            solution -= 1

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
