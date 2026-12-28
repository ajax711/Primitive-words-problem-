"""Finite sanity checks for mixed-tests.md. Standard library only."""
from itertools import combinations, product


def primitive(w):
    return all(w != w[i:] + w[:i] for i in range(1, len(w)))


def slices():
    count = 0
    for p, t in [(2, 4), (3, 3), (5, 2), (7, 1)]:
        for x in product((1, 2), repeat=p*t):
            sections = ['a' + ''.join('a'+'b'*j for j in x[i:i+t])
                        for i in range(0, p*t, t)]
            assert primitive(''.join(sections)) == (len(set(sections)) > 1)
            assert all(primitive(s) for s in sections)
            count += 1
    return count


def shifts():
    count = 0
    for d in range(4, 16):
        for size in range(1, 12):
            n = d*size
            for r in range(1, n):
                j = next(j for j in range(1, size+1)
                         if size <= r*j % n <= n-size)
                for offset in range(size):
                    pairs = [(i, ((i*size+offset+j*r) % n)//size)
                             for i in range(d)]
                    used = set()
                    for a, b in pairs:
                        assert a != b
                        if not {a, b} & used:
                            used.update([a, b])
                    assert len(used)*3 >= 2*d
                    count += 1
    return count


def matchings(p, t):
    # One equal-column chord chosen per deficient component.
    chords = [(i*t+c, j*t+c) for i, j in combinations(range(p), 2)
              for c in range(t)]

    def visit(selected, rest):
        assert len(selected) <= p-1
        yield len(selected)
        for i, (a, b) in enumerate(rest):
            allowed = [(c, d) for c, d in rest[i+1:]
                       if b < c or d < a or a < c < d < b or c < a < b < d]
            yield from visit(selected+[(a, b)], allowed)

    return max(visit([], chords))


def differences():
    # The finite difference annihilates each summand, never the point mass.
    vectors = [(1, 2, 0), (0, 1, 1), (2, -1, 1), (1, 0, 0)]
    points = [(tuple(sum(b*v[i] for b, v in zip(bits, vectors))
                     for i in range(3)), (-1)**sum(bits))
              for bits in product((0, 1), repeat=len(vectors))]
    assert sum(s for u, s in points if not any(u)) == 1
    for a, b, c in vectors:
        assert sum(s for (x, y, z), s in points
                   if a*y == b*x and b*z >= c*y) == 0
    return len(points)


if __name__ == '__main__':
    print("slices", slices(), "shift comparisons", shifts(),
          "difference terms", differences())
    print("maximal chord counts", [matchings(p, 3) for p in range(2, 9)])
