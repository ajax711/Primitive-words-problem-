"""Finite checks for prime-packets.md. Standard library only."""
from itertools import product
from math import prod
from collections import Counter

primes = (2, 3, 5, 7)
R = prod(primes)
L = 2
h = 2
N = D = 2


def block(j=0):
    return (D * (N**5 + (N**j if j else 0)), D)


def slot(j, changed):
    T = block() * L
    W = block(j) + block() * (L - 1)
    U, V = T + T + W + T, T + W + T + T
    return U + V + (V if changed else U) + U + V


def gaps(omit=None):
    return [x for i in range(R) for j, p in enumerate(primes, 1)
            for x in slot(j, j != omit and i % p == 0)]


def check_powers():
    x = gaps()
    assert len(x) == R * h * 20 * L * len(primes)
    used = set()
    for j, p in enumerate(primes, 1):
        y = gaps(j)
        d = len(x) // p
        assert y == y[:d] * p and x != x[:d] * p
        assert Counter(x) == Counter(y)
        diff = {i for i, (a, b) in enumerate(zip(x, y)) if a != b}
        assert diff and diff.isdisjoint(used)
        assert all(abs(x[i] - y[i]) == D * N**j for i in diff)
        used.update(diff)
    print(len(x), "gaps,", len(primes), "power replacements,", len(used), "changed sites")


# Simultaneously track all deterministic two-state machines from both starts.
machines = list(product(range(2), repeat=4))


def states(word):
    q = [0, 1] * len(machines)
    for letter in word:
        yield tuple(q)
        q = [machines[i // 2][2 * letter + state] for i, state in enumerate(q)]
    yield tuple(q)


def observations(word):
    forward = list(states(word))
    backward = list(states(reversed(word)))
    labels = list(zip(word, forward[:-1], reversed(backward[:-1])))
    return forward[-1], backward[-1], labels


def binary(seq):
    return [letter for x in seq for letter in [0] + [1] * x]


def check_hulls():
    checked = 0
    for j in range(1, 5):
        a, b = [binary(slot(j, bit)) for bit in (False, True)]
        sa, ra, la = observations(a)
        sb, rb, lb = observations(b)
        assert sa == sb and ra == rb and Counter(la) == Counter(lb)
        step = len(a) // 5
        T = len(binary(block() * L))
        for labels, other, left, right in ((la, lb, 2, 1), (lb, la, 1, 2)):
            start, end = 2 * step + T, 3 * step - T
            assert labels[:start] == other[:start] and labels[end:] == other[end:]
            assert Counter(labels[:end]) == Counter(other[:end])
            # Compare the two flanking copies of the correct type.
            for i in range(start, end):
                assert labels[i] == other[i - left*step] == other[i + right*step]
                if i == start:
                    assert Counter(other[i - left*step:i] * right) == Counter(other[i:i + right*step] * left)
                # All three prefixes advance by the same joint label.
                checked += 1
    print(checked, "prefix interpolations")


if __name__ == "__main__":
    check_powers()
    check_hulls()
