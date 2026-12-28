"""Finite tests of the unequal-section isolation argument."""
from itertools import product


def primitive(w):
    return not any(w == w[i:]+w[:i] for i in range(1, len(w)))


def check(lengths, r):
    starts = []
    n = 0
    for length in lengths*r:
        starts.append(n)
        n += length
    total = 0
    for i, size in enumerate(lengths):
        for bits in product(range(2), repeat=size):
            if not any(bits):
                continue
            changed = {starts[i]+k for k, bit in enumerate(bits) if bit}
            c = min(changed)+starts[i]+size
            hit = [(c-j) % n in changed for j in starts]
            assert sum(hit) == 1
            base = [k % 2 for k in range(len(lengths))]*r
            assert primitive([x ^ y for x, y in zip(base, hit)])
            total += 1
    return total


if __name__ == '__main__':
    print("isolations", sum(check(lengths, r) for width in range(1, 5)
                            for lengths in product(range(1, 5), repeat=width)
                            for r in (2, 3, 5)))
