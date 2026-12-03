import collections
import itertools
import textwrap
from typing import Iterable

import pytest

from day03_tests import TESTS_1

type Point = tuple[int, int]


class Forest:
    def __init__(self):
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

    def squares_part1(self) -> Iterable[tuple[Point, Point]]:
        for row, cols in self.rows.items():
            for col1, col2 in itertools.combinations(cols, 2):
                for p in itertools.product([col1, col2], [row, row + col2 - col1]):
                    if p not in self.trees:
                        break
                else:
                    yield (col1, row + col2 - col1)


def part1(text: str) -> int:
    forest = Forest()
    forest.read_text(text)
    return sum(1 for _ in forest.squares_part1())


@pytest.mark.parametrize("text, squares", TESTS_1)
def test_them(text, squares):
    assert part1(text) == squares


if __name__ == "__main__":
    my_input = open("day03_input.txt").read()
    print(f"Part 1: {part1(my_input)} squares")
