"""Finite check of the cyclic blocking-kernel intersections in tied-windows.md."""
from itertools import combinations

N = 210
MOD = 1009


def columns(p, phase, length):
    """Emit the two indicator rays per actual p-block, including wraparound."""
    for start in range(phase, phase + N, p):
        for offset in (0, (p - 1) // 2):
            yield {(start + offset + i) % N: 1 for i in range(length)}


def flat(p, phase):
    for start in range(phase, phase + N, p):
        yield {(start + i) % N: 1 for i in range(p)}


def independent(vectors):
    basis = {}
    for col in vectors:
        while col:
            k = min(col)
            if k not in basis:
                inv = pow(col[k], -1, MOD)
                basis[k] = {i: x * inv % MOD for i, x in col.items()}
                break
            c = col[k]
            for i, x in basis[k].items():
                val = (col.get(i, 0) - c * x) % MOD
                if val:
                    col[i] = val
                else:
                    col.pop(i, None)
        else:
            return False
    return True


def check(p, placements, test_flat=False):
    pairs = list(combinations(placements, 2))
    for a, b in pairs:
        assert independent([*columns(p, *a), *columns(p, *b)]), (p, a, b)
    print(p, placements, len(pairs), "pairwise trivial intersections")
    if test_flat:
        for a in placements:
            for phase in range(p):
                assert independent([*columns(p, *a), *flat(p, phase)]), (a, phase)
        print(p * len(placements), "trivial intersections with block constants")


if __name__ == "__main__":
    check(7, [(0, 2), (0, 3), (-1, 3), (0, 4)])
    check(7, [(0, 3), (0, 4), (-1, 4)])
    check(5, [(0, 2), (0, 3), (-1, 3)], test_flat=True)
