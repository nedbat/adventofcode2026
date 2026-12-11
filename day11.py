import math
import re

TEST = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

def parse(text):
    for line in text.splitlines():
        match line.split():
            case ["acc", "=", "acc", "+", num, "if", "acc", comp, limit]:
                yield ("add", int(num), comp, int(limit))
            case ["acc", "=", "acc", "+", num]:
                yield ("add", int(num), "<", math.inf)
            case ["acc", "=", num, "-", "acc", "if", "acc", comp, limit]:
                yield ("subfrom", int(num), comp, int(limit))
            case ["acc", "=", num, "-", "acc"]:
                yield ("subfrom", int(num), "<", math.inf)

def run(prog, init):
    acc = init
    for op, num, comp, limit in prog:
        if comp == "<":
            test = acc < limit
        else:
            test = acc > limit
        if not test:
            continue
        if op == "add":
            acc += num
        else:
            acc = num - acc
    return acc

def test_run():
    assert run(parse(TEST), 2026) == 3545


if __name__ == "__main__":
    prog = parse(open("day11_input.txt").read())
    print(f"Part 1: {run(prog, 2026)}")
