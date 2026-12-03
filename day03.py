import collections
import itertools
import textwrap
from typing import Iterable

import pytest

TESTS = [
    # For example, each of these small maps contains one square:
    (
        """\
        #...#
        .....
        .....
        .....
        #...#
        """,
        1,
    ),
    (
        """\
        .#..#
        .....
        .....
        .#..#
        .....
        """,
        1,
    ),
    (
        """\
        .....
        .....
        .##..
        .##..
        .....
        """,
        1,
    ),
    (
        """\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
        """,
        1,
    ),
    # These maps each contain two squares:
    (
        """\
        #..#
        .##.
        .##.
        #..#
        """,
        2,
    ),
    (
        """\
        #...#
        .....
        ..#.#
        .....
        #.#.#
        """,
        2,
    ),
    (
        """\
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
        """,
        2,
    ),
    (
        """\
        .##..
        .##.#
        .....
        #.##.
        ..##.
        """,
        2,
    ),
    # This map contains 5 squares (four small and one large):
    (
        """\
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
        """,
        5,
    ),
    # This map contains 30 squares:
    (
        """\
        #####
        #####
        #####
        #####
        #####
        """,
        30,
    ),
]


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

    def squares(self) -> Iterable[tuple[Point, Point]]:
        for row, cols in self.rows.items():
            for col1, col2 in itertools.combinations(cols, 2):
                for p in itertools.product([col1, col2], [row, row + col2 - col1]):
                    if p not in self.trees:
                        break
                else:
                    yield (col1, row + col2 - col1)


@pytest.mark.parametrize("text, squares", TESTS)
def test_them(text, squares):
    forest = Forest()
    forest.read_text(text)
    assert len(list(forest.squares())) == squares


if __name__ == "__main__":
    forest = Forest()
    forest.read_text(open("day03_input.txt").read())
    num = len(list(forest.squares()))
    print(f"Part 1: {num} squares")
