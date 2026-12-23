"""Exhaust all rotations and compatible same-phase edges on small polygons."""
from itertools import product


def maximum_equal_edges(n, shifts):
    # Edges may share endpoints. Every noncrossing set extends to a triangulation.
    phases = [(i + s) % n for s in shifts for i in range(n)]
    size = len(phases)
    values = [[0] * size for _ in range(size)]
    for width in range(1, size):
        for i in range(size - width):
            j = i + width
            values[i][j] = int(phases[i] == phases[j]) + max(
                (values[i][k] + values[k][j] for k in range(i + 1, j)), default=0
            )
    return values[0][-1]


if __name__ == '__main__':
    for m in range(2, 6):
        for n in range(2, 7):
            # A common cyclic change of phase labels leaves all equalities intact.
            best = max(maximum_equal_edges(n, (0,) + shifts)
                       for shifts in product(range(n), repeat=m - 1))
            assert best <= 3 * m - 4
            if n >= m:
                assert best == 3 * m - 4
            print(m, n, best)
