import itertools

import pytest


def min_instructions(barcode: str) -> int:
    for n in range(1, len(barcode)):
        chunks = list(itertools.batched(barcode, n))
        col_sets = [set(chars) - {"?"} for chars in itertools.zip_longest(*chunks, fillvalue="?")]
        if all(len(cs) <= 1 for cs in col_sets):
            return n
    return len(barcode)


@pytest.mark.parametrize(
    "barcode, n",
    [
        ("rgbrgbrgbr", 3),
        ("?rv", 2),
        ("o??v???y", 5),
        ("??bg?v??", 4),
        ("??b?????", 1),
        ("???", 1),
    ],
)
def test_min_instructions(barcode, n):
    assert min_instructions(barcode) == n


if __name__ == "__main__":
    the_input = [line.strip() for line in open("day04_input.txt")]
    total = sum(min_instructions(line) for line in the_input)
    print(f"Part 1: {total}")

    total = min_instructions("".join(the_input))
    print(f"Part 2: {total}")
