#!/usr/bin/env python3

from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124
""".strip()


def is_valid_id_part1(nid: int):
    s = str(nid)
    if len(s) % 2:
        return True

    mid = len(s) // 2
    return not s[:mid] == s[mid:]


def part1(p_input):
    solution = 0
    i = 0
    for entry in p_input:
        i += 1
        a, b = entry.split("-")
        # print(f"{i:02d}/{len(p_input)}: {a} - {b} ({int(b)-int(a)})")

        if len(a) == len(b) and len(a) % 2:
            continue

        for j in range(int(a), int(b) + 1):
            if not is_valid_id_part1(j):
                # print(f"     + invalid: {j}")
                solution += j

    return solution


def is_valid_id_part2(nid: int):
    s = str(nid)
    for i in range(1, len(s)):
        if len(s) % i != 0:
            continue

        for j in range(i, len(s), i):
            if s[j - i : j] != s[j : j + i]:
                break
        else:
            return False
    return True


def part2(p_input):
    solution = 0
    i = 0
    for entry in p_input:
        i += 1
        a, b = entry.split("-")
        print(f"{i:02d}/{len(p_input)}: {a} - {b} ({int(b)-int(a)})")

        for j in range(int(a), int(b) + 1):
            if not is_valid_id_part2(j):
                # print(f"     + invalid: {j}")
                solution += j

    return solution


def main():
    raw_input = open(currdir.joinpath("input.txt")).read()
    # raw_input = test_input  # testing with the example - comment for real input

    # simple treat input
    p_input = raw_input.split(",")
    # p_input = [int(line) for line in raw_input.splitlines()]

    print("Solution to Part 1:")
    print(part1(p_input))

    print("Solution to Part 2:")
    print(part2(p_input))


if __name__ == "__main__":
    main()
