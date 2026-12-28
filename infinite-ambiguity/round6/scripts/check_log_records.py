"""Small independent checks for lex selection with multiple bases."""
from itertools import product, combinations


def check(columns, bases, cap, box):
    winner = {}
    patterns = {}
    total = 0
    for i, b in enumerate(bases):
        for x in product(range(box+1), repeat=len(columns)):
            z = tuple(t+sum(v[j]*n for v, n in zip(columns, x))
                      for j, t in enumerate(b))
            if max(z) > box:
                continue
            best = winner.setdefault(z, (i, x))
            wins = best == (i, x)
            pattern = (i, tuple(min(a, cap) for a in x))
            assert patterns.setdefault(pattern, wins) == wins
            if wins:
                active = [v for v, n in zip(columns, x) if n >= cap]
                assert len(active) <= 2
                for u, v in combinations(active, 2):
                    assert u[0]*v[1] != u[1]*v[0]
            total += 1
    return total


if __name__ == '__main__':
    pool = [(1, 0), (0, 1), (2, 1), (1, 2), (1, 1)]
    # Threshold 10 here is a small trial value, below the general bound.
    print("representations", sum(check(cols, [(2, 2), (0, 1), (0, 0)], 10, 23)
                                  for cols in combinations(pool, 3)))
