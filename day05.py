import itertools

import pytest

INPUT = "[/2] [*8] [3] [oct] [1->9] [4] [bksp] [0->9] [*6]"
TEST = "[9] [*9] [/2] [1->9] [oct] [bksp]"


def parse(buttons: text):
    actions = []
    for button in buttons.split():
        match list(button.strip("[]")):
            case [a]:
                actions.append(
                    lambda display, a=a: a if display == "0" else display + a
                )
            case ["*", a]:
                actions.append(lambda display, a=int(a): str(int(display) * a))
            case ["/", a]:
                actions.append(lambda display, a=int(a): str(int(display) // a))
            case [a, "-", ">", b]:
                actions.append(lambda display, a=a, b=b: display.replace(a, b))
            case ["o", "c", "t"]:
                actions.append(lambda display: oct(int(display))[2:])
            case ["b", "k", "s", "p"]:
                actions.append(lambda display: display[:-1] or "0")
            case _:
                raise Exception(f"Buh? {button}")
    return actions


def press_buttons(actions):
    display = "0"
    for act in actions:
        display = act(display)
    return display


@pytest.mark.parametrize(
    "result, buttons",
    [
        ("0", ""),
        ("1", "[9] [oct] [bksp]"),
        ("2", "[9] [/2] [/2]"),
        ("4", "[9] [/2]"),
        ("5", "[9] [oct] [/2]"),
        ("8", "[9] [*9] [bksp]"),
        ("9", "[9]"),
        ("11", "[9] [oct]"),
        ("13", "[9] [oct] [oct]"),
        ("36", "[9] [/2] [*9]"),
        ("40", "[9] [*9] [/2]"),
        ("49", "[9] [9] [/2]"),
        ("81", "[9] [*9]"),
        ("89", "[9] [*9] [1->9]"),
        ("99", "[9] [9]"),
        ("119", "[9] [oct] [9]"),
        ("121", "[9] [*9] [oct]"),
        ("143", "[9] [9] [oct]"),
        ("729", "[9] [*9] [*9]"),
        ("819", "[9] [*9] [9]"),
        ("891", "[9] [9] [*9]"),
        ("999", "[9] [9] [9]"),
    ],
)
def test_pressing(buttons, result):
    assert press_buttons(parse(buttons)) == result


def combos(actions, upto):
    for n in range(upto + 1):
        for to_press in itertools.product(actions, repeat=n):
            yield press_buttons(to_press)


def part1(buttons):
    return sum(set(map(int, combos(parse(buttons), 3))))


def test_part1():
    assert part1(TEST) == 4268


if __name__ == "__main__":
    print(f"Part 1: {part1(INPUT)}")


def part2(buttons):
    actions = parse(buttons)
    displays = set()
    to_try = ["0"]
    while to_try:
        disp = to_try.pop()
        for act in actions:
            new_disp = act(disp)
            if len(new_disp) > 4:
                continue
            if new_disp in displays:
                continue
            displays.add(new_disp)
            to_try.append(new_disp)
    return sum(map(int, displays))


def test_part2():
    assert part2(TEST) == 35332647


if __name__ == "__main__":
    print(f"Part 2: {part2(INPUT)}")
