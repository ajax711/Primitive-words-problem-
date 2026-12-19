"""Generator chords, the two freely translating directions both odd."""
from itertools import combinations


def check(p, q, r):
    # Three layers realize all weak orders of the fractional parts.
    n = 3*p*q*r
    def fits(a, x, b, y):
        i, j = (b-a) % n, (b+n//y-a) % n
        k = n//x
        return (i not in (0, k) and j not in (0, k)
                and (i < k) == (j < k))
    for b in range(n//p):
        pairs = [(i, j) for i in range(0, n, n//q)
                 for j in range(b, n, n//p) if fits(i, p, j, q)]
        for c in range(n):
            if not any(fits(i, p, c, r) and fits(j, q, c, r)
                       for i, j in pairs):
                raise AssertionError((p, q, r, b, c))
    return n*n//p


print(sum(check(p, q, r) for p, q in combinations((3, 5, 7, 11), 2)
          for r in (2, 3, 5, 7, 11) if r not in (p, q)), "placements")
