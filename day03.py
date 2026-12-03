import collections
import itertools
import textwrap
from typing import Iterable

import pytest

from day03_tests import TESTS_1, TESTS_2

type Point = tuple[int, int]


class Forest:
    def __init__(self) -> None:
        self.trees: set[Point] = set()
        self.rows: dict[int, list[int]] = collections.defaultdict(list)

    def read_text(self, text: str) -> None:
        trees = set()
        text = textwrap.dedent(text)
        for row, line in enumerate(text.splitlines()):
            for col, ch in enumerate(line):
                if ch == "#":
                    self.trees.add((col, row))
                    self.rows[row].append(col)

    def squares_part1(self) -> Iterable[tuple[int, int]]:
        for row, cols in self.rows.items():
            for col1, col2 in itertools.combinations(cols, 2):
                for t in itertools.product([col1, col2], [row, row + col2 - col1]):
                    if t not in self.trees:
                        break
                else:
                    yield (col1, row + col2 - col1)

    # After doing part 2, I see that squares_part1 can be simplified, but meh.

    def squares_part2(self) -> Iterable[tuple[Point, Point]]:
        trees = sorted(self.trees)
        for t1, t2 in itertools.combinations(trees, 2):
            dx = t2[0] - t1[0]
            dy = t2[1] - t1[1]
            t3 = (t1[0] - dy, t1[1] + dx)
            t4 = (t2[0] - dy, t2[1] + dx)
            if t3 < t1 or t4 < t1:
                continue
            if t3 in self.trees and t4 in self.trees:
                yield (t1, t2)


def part1(text: str) -> int:
    forest = Forest()
    forest.read_text(text)
    return sum(1 for _ in forest.squares_part1())


@pytest.mark.parametrize("text, squares", TESTS_1)
def test_part1(text, squares):
    assert part1(text) == squares


if __name__ == "__main__":
    my_input = open("day03_input.txt").read()
    print(f"Part 1: {part1(my_input)} squares")


def part2(text: str) -> int:
    forest = Forest()
    forest.read_text(text)
    return sum(1 for _ in forest.squares_part2())


@pytest.mark.parametrize("text, squares", TESTS_2)
def test_part2(text, squares):
    assert part2(text) == squares


if __name__ == "__main__":
    print(f"Part 1: {part2(my_input)} squares")
