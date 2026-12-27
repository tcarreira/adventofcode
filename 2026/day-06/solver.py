#!/usr/bin/env python3

from pathlib import Path
from collections import defaultdict

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
""".strip()


def part1(p_input):
    conns=defaultdict(set)
    for conn in p_input:
        l, conn_tos=conn.split("-")
        for c in conn_tos.split(","):
            conns[l].add(c)
            conns[c].add(l)

    L=3 # example
    if len(conns)==1681:
        L=41 # my input
    else:
        raise RuntimeError(f"I dont know the square size for {len(conns)} elements")


    matrix=[["" for _ in range(L)] for _ in range(L)]
    corners={k:v for k,v in conns.items() if len(v)==2}
    edges={k:v for k,v in conns.items() if len(v)==3}

    corner1=list(corners.keys())[0] # pick one random
    matrix[0][0]=corner1
    seen = {corner1}

    # print(corner1, conns[corner1])

    # edge only
    _i=-1
    for c in range(1, L):
        _i+=1
        next = ""
        for x in conns[matrix[0][c-1]]:
            if x not in seen and (x in edges) or (c==L-1 and x in corners):
                next=x
        if next == "":
            raise RuntimeError("oops, col not found")
        # print(_i, next, conns[next])
        seen.add(next)
        matrix[0][c]=next
    _i=100
    for l in range(1, L//2+1):
        _i+=1
        next = ""
        for x in conns[matrix[l-1][0]]:
            if x not in seen and x in edges:
                next=x
        if next == "":
            raise RuntimeError("oops, line not found")
        # print(_i, next, conns[next])
        seen.add(next)
        matrix[l][0]=next

    # middle now
    _i=200
    for l in range(1,L):
        _i+=1
        for c in range(1, L):
            next = ""
            for x in conns[matrix[l][c-1]]:
                for y in conns[matrix[l-1][c]]:
                    if x == y and x not in seen:
                        next=x
            if next == "":
                raise RuntimeError("oops, mid not found")
            # print(_i, next, conns[next])
            seen.add(next)
            matrix[l][c]=next

            if c == L//2 and l == L//2:
                return next

    return ""


def part2(p_input):
    solution = p_input
    return solution


def main():
    raw_input = open(currdir.joinpath("input.txt")).read()
    # raw_input = test_input  # testing with the example - comment for real input

    # simple treat input
    p_input = [line for line in raw_input.splitlines()]
    # p_input = [int(line) for line in raw_input.splitlines()]

    print("Solution to Part 1:")
    print(part1(p_input))

    # print("Solution to Part 2:")
    # print(part2(p_input))


if __name__ == "__main__":
    main()
