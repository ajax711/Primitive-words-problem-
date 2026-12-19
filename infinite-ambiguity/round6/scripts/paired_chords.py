"""Finite case split in reports/paired-chords.md. No third-party dependencies."""
from itertools import permutations

N = 210


def family(i, p, q):
    """The p-witness starts at either endpoint of a pair, translated along q."""
    return [tuple(sorted(((i + j*(N//q) + d) % N,
                          (i + j*(N//q) + d + N//p) % N)))
            for j in range(q) for d in (0, 1)]


def compatible(x, y):
    a, b = x
    c, d = y
    return len({a, b, c, d}) == 4 and not (a < c < b < d or c < a < d < b)


def check(p, q, r):
    z = (0, N//r)
    total, smallest = 0, N*N
    for a in range(0, N//q, 2):
        for b in range(1, N//p, 2):
            A = [x for x in family(a, p, q) if compatible(x, z)]
            B = [y for y in family(b, q, p) if compatible(y, z)]
            count = sum(compatible(x, y) for x in A for y in B)
            if not count:
                raise ValueError((p, q, r, a, b))
            smallest = min(smallest, count)
            total += 1
    print(p, q, r, total, smallest)
    return total


if __name__ == '__main__':
    print("p q r cases minimum_choices")
    print("total", sum(check(*order) for order in permutations((3, 5, 7))))
