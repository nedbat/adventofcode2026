import collections


def parse(text):
    connections = collections.defaultdict(set)
    for line in text.splitlines():
        first, others = line.split("-")
        for other in others.split(","):
            connections[first].add(other)
            connections[other].add(first)
    return connections


TEST = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def center_light(grid):
    peeled = set()
    while len(grid) - len(peeled) > 1:
        ring = set()
        for light, connected in grid.items():
            if len(connected - peeled) < 4:
                ring.add(light)
        peeled.update(ring)
    return (set(grid) - peeled).pop()


def test_center_light():
    assert center_light(parse(TEST)) == "6"


if __name__ == "__main__":
    the_input = open("day06_input.txt").read()
    print(f"Part 1: {center_light(parse(the_input))}")
