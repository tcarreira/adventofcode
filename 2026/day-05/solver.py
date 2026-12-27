#!/usr/bin/env python3

from pathlib import Path

currdir = Path(__file__).parent.absolute()
# paste the example from the problem here ↓
test_input = """
[9] [*9] [/2] [1->9] [oct] [bksp]
""".strip()

def parse_buttons(p_input):
    buttons=[]
    buttons_dict={}
    for button in p_input[0].split(" "):
        if button == "[bksp]":
            buttons.append(lambda x: x//10)
        elif button == "[oct]":
            buttons.append(lambda x: int(f"{x:o}"))
        elif len(button) == 3:
            buttons.append(lambda x, y=int(button[1]): x*10+y)
        elif button[:2] == "[*":
            buttons.append(lambda x, y=int(button[2]): x*y)
        elif button[:2] == "[/":
            buttons.append(lambda x, y=int(button[2]): x//y)
        else:
            y0,z0=str(button[1]), str(button[4])
            buttons.append(lambda x,y=y0,z=z0: int(str(x).replace(y, z)))

        buttons_dict[button] = buttons[-1]
    return buttons, buttons_dict

def part1(p_input):
    _, buttons_dict = parse_buttons(p_input)
    solutions = {0,}
    def press_button(b, display=0, iter=0):
        if iter>=3:
            return
        d=buttons_dict[b](display)
        solutions.add(d)
        for new_b in buttons_dict:
            press_button(new_b, d, iter+1)

    for new_b in buttons_dict:
        press_button(new_b)

    # print(sorted(solutions))

    solution=0
    for s in solutions:
        solution+=s
    return solution


def part2(p_input):
    import sys
    sys.setrecursionlimit(10000) # LOL
    # print(sys.getrecursionlimit())

    buttons, _ = parse_buttons(p_input)

    solutions = {0}
    def press_button(display):
        if display in solutions:
            return
        if display > 9999:
            return
        solutions.add(display)
        for button in buttons:
            press_button(button(display))

    for button in buttons:
        press_button(button(0))


    solution=0
    for s in solutions:
        solution+=s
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
