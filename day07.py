import collections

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


def find_item(instructions, item):
    locations = {}
    while True:
        known = len(locations)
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
                case ("beyond", loc, other1, other2):
                    if other1 in locations and other2 in locations:
                        o1x, o1y = locations[other1]
                        o2x, o2y = locations[other2]
                        locations[loc] = (o2x + (o2x - o1x), o2y + (o2y - o1y))
                case ("equal", equiv_class):
                    for loc in equiv_class:
                        if (good := locations.get(loc)) is not None:
                            for loc in equiv_class:
                                locations[loc] = good
                            break

        print(f"Was {known}, now {len(locations)}")
        if len(locations) == known:
            if item in locations:
                return locations[item]
            if 0:
                print(f"Stuck!")
                for loc in sorted(locations):
                    print(f"{loc}:")
                    for inst in instructions:
                        if loc in inst:
                            print(f"   {inst}")
                            for word in inst[1:]:
                                if isinstance(word, str) and word not in locations:
                                    print(f"   *** {word}")
                                    for inst2 in instructions:
                                        if word in inst2 and inst2 != inst:
                                            print(f"      {inst2}")

                print("Equivalences")
                for inst in instructions:
                    if inst[0] == "equal":
                        print(inst[1])

            raise Exception()


def test_run_instructions():
    assert find_item(list(parse(TEST)), "SHOVEL") == (10185, 13797)


if __name__ == "__main__":
    instructions = list(parse(open("day07_input.txt")))
    print(f"Part 1: {find_item(instructions, 'SHOVEL')}")


def inversions(instructions):
    for inst in instructions:
        match inst:
            case ("at", loc, x, y):
                pass
            case ("from", loc, other, dx, dy):
                yield ("from", other, loc, -dx, -dy)
            case ("between", loc, other1, other2):
                yield ("beyond", other1, other2, loc)
                yield ("beyond", other2, other1, loc)


def equivalences(instructions):
    # Find equivalences
    equivs = collections.defaultdict(set)
    for inst in instructions:
        match inst:
            case ("at", loc, x, y):
                pass
            case ("from", loc, other, dx, dy):
                equivs["from", other, dx, dy].add(loc)
            case ("between", loc, other1, other2):
                equivs["between", min(other1, other2), max(other1, other2)].add(loc)
            case ("beyond", loc, other1, other2):
                pass
            case _:
                print(f"Buh? {inst = }")

    for equiv_class in equivs.values():
        yield ("equal", equiv_class)


if __name__ == "__main__":
    print(f"Part 2: {len(instructions) = }")
    instructions = [*instructions, *inversions(instructions)]
    print(f"with inversions: {len(instructions) = }")
    instructions = [*instructions, *equivalences(instructions)]
    print(f"with equivalences: {len(instructions) = }")

    print(f"Part 2: {find_item(instructions, 'X')}")
