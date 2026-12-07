TEST = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".splitlines()


def xy(coords: str) -> tuple[int, int]:
    return tuple(map(int, coords.split(",")))


def parse(text):
    for line in text:
        match line.split():
            case [loc, "is", "at", coords]:
                yield ("at", loc, *xy(coords))
            case [loc, "is", delta, "from", other]:
                yield ("from", loc, other, *xy(delta))
            case [loc, "is", "between", other1, "and", other2]:
                yield ("between", loc, other1, other2)


def test_parse():
    assert list(parse(TEST)) == [
        ("at", "A", 10606, 13707),
        ("from", "B", "A", 17, -161),
        ("from", "C", "D", -91, 60),
        ("at", "E", 10379, 13888),
        ("from", "G", "H", 0, 0),
        ("between", "SHOVEL", "F", "C"),
        ("at", "F", 9960, 13817),
        ("between", "D", "E", "B"),
    ]


def run_instructions(instructions):
    locations = {}
    while "SHOVEL" not in locations:
        for inst in instructions:
            match inst:
                case ("at", loc, x, y):
                    locations[loc] = (x, y)
                case ("from", loc, other, dx, dy):
                    if other in locations:
                        ox, oy = locations[other]
                        locations[loc] = (ox + dx, oy + dy)
                case ("between", loc, other1, other2):
                    if other1 in locations and other2 in locations:
                        o1x, o1y = locations[other1]
                        o2x, o2y = locations[other2]
                        locations[loc] = ((o1x + o2x) // 2, (o1y + o2y) // 2)
    return locations["SHOVEL"]


def test_run_instructions():
    assert run_instructions(list(parse(TEST))) == (10185, 13797)


if __name__ == "__main__":
    parsed_input = list(parse(open("day07_input.txt")))
    print(f"Part 1: {run_instructions(parsed_input)}")
