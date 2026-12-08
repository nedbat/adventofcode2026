import itertools


def step(text, n):
    slice = text[n : 2 * n + 1]
    return text + slice[::-1]


def password(seed, start, length):
    s = seed
    for n in itertools.count():
        s = step(s, n)
        if len(s) > (start + length):
            break

    return s[start - 1 : start - 1 + length]


def test_password():
    assert password("abcde", 60, 8) == "dceacbed"


if __name__ == "__main__":
    print(f"Part 1: password is {password("hwsvcdtg", 1510, 16)}")
