#!/usr/bin/env python3

from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
""".strip()
test_input = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
""".strip()

def min_print(barcode):
    L=len(barcode)
    for inst_size in range(1,L+1):
        matcher=['?']*inst_size
        for i, c in enumerate(barcode):
            if c=='?':
                continue
            if matcher[i%inst_size]=='?':
                matcher[i%inst_size]=c
            if matcher[i%inst_size]!=c:
                break
        else:
            return inst_size
    raise RuntimeError("not expected.")

def part1(p_input):
    solution=0
    for barcode in p_input:
        # print(barcode, min_print(barcode))
        solution += min_print(barcode)
    return solution


def part2(p_input):
    barcode=''.join(p_input)
    return min_print(barcode)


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
