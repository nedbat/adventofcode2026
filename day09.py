import textwrap
import pytest


def read_board(text):
    traces = [list(line.strip()) for line in text.splitlines()]
    top = ["#"] * (len(traces[0]) + 2)
    return [top] + [["#"] + line + ["#"] for line in traces] + [top]


def print_board(board):
    for line in board[1:-1]:
        print("".join(line[1:-1]))


def deduce(board):
    while True:
        changed = False
        for c in range(1, len(board[0])):
            for r in range(1, len(board)):
                trace = board[r][c]
                if trace != ".":
                    continue
                new = None

                nn = board[r - 1][c] in "#-LJ"
                en = board[r][c + 1] in "#|FL"
                sn = board[r + 1][c] in "#-F7"
                wn = board[r][c - 1] in "#|J7"

                ny = board[r - 1][c] in "|F7"
                ey = board[r][c + 1] in "-7J"
                sy = board[r + 1][c] in "|LJ"
                wy = board[r][c - 1] in "-FL"

                if ny and sy:
                    new = "|"
                elif ey and wy:
                    new = "-"
                elif ny and ey:
                    new = "L"
                elif ey and sy:
                    new = "F"
                elif sy and wy:
                    new = "7"
                elif wy and ny:
                    new = "J"
                elif nn and sn:
                    new = "-"
                elif en and wn:
                    new = "|"
                elif nn and en:
                    new = "7"
                elif en and sn:
                    new = "J"
                elif sn and wn:
                    new = "L"
                elif wn and nn:
                    new = "F"
                elif (ny or sy) and wn and en:
                    new = "|"
                elif (wy or ey) and nn and sn:
                    new = "-"
                elif (ey or sy) and nn and wn:
                    new = "F"
                elif (wy or sy) and nn and en:
                    new = "7"
                elif (ny or ey) and wn and sn:
                    new = "L"
                elif (ny or wy) and en and sn:
                    new = "J"
                if new is not None:
                    board[r][c] = new
                    changed = True
        if not changed:
            break


def print_time(board):
    times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    total = 0
    for r in range(len(board)):
        for c in range(len(board[0])):
            time = times.get(board[r][c])
            if time is not None:
                pos_factor = 1 + (r - 1) + 1000 * (c - 1)
                total += time * pos_factor

    return total


TESTS = [
    (
        """\
            ...#..
            ......
            F...F.
            L..7..
            ......
            ...#..
            """,
        290521,
    ),
    (
        """\
            F-7
            |#|
            L-J
            """,
        50104,
    ),
    (
        """\
            ..........
            .|.F..|...
            ..|....-..
            ...L.F-..J
            L...#...-.
            .....-...|
            ..7#L..|..
            |.........
            ..||..-.-.
            ..........
            """,
        1853455,
    ),
]


@pytest.mark.parametrize("text, total_time", TESTS)
def test_time(text, total_time):
    board = read_board(textwrap.dedent(text))
    deduce(board)
    assert print_time(board) == total_time


if 0:
    board = read_board(textwrap.dedent(TESTS[-1][0]))
    deduce(board)
    print_board(board)

if __name__ == "__main__":
    board = read_board(open("day09_input.txt").read())
    deduce(board)
    print(f"Part 1: time = {print_time(board)}")
