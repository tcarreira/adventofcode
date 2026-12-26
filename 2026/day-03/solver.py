#!/usr/bin/env python3

from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
#######
#######
#######
#######
#######
#######
#######
""".strip()


def part1(p_input):
    solution = 0
    L, C = len(p_input), len(p_input[0])
    for l in range(L):
        for c in range(C):
            if p_input[l][c] == '#':
                # current cell could be square. Lets check its 4 corners
                for x in range(1, min(L-l, C-c)):
                    if (
                        True
                        and p_input[l][c] == p_input[l+x][c]
                        and p_input[l][c] == p_input[l][c+x]
                        and p_input[l][c] == p_input[l+x][c+x]
                    ):
                        solution+=1
    return solution


def part2(p_input):
    seen=set()
    L, C = len(p_input), len(p_input[0])
    for l in range(L):
        for c in range(C):
            if p_input[l][c] == '#':
                # current cell could be square.
                for r in range(max(L, C)):
                    for x in range(1, max(L, C)):
                        if (l+x-r)<0 or (c-r)<0 or (c+x-r-r)<0 :
                            continue
                        try:
                            if (
                                True
                                and p_input[l][c] == p_input[l+x-r][c-r]
                                and p_input[l][c] == p_input[l+r][c+x-r]
                                and p_input[l][c] == p_input[l+x][c+x-r-r]
                            ):
                                square=sorted(((l,c), (l+x-r,c-r), (l+r,c+x-r), (l+x,c+x-r-r)))
                                seen.add(tuple(square))
                        except IndexError:
                            pass
    solution=len(seen)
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
