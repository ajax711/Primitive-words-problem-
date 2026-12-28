"""Finite tests of marker motions and symbolic collinearity in affine-spines.md."""
from collections import Counter
from itertools import product, permutations


def period(w):
    # shortest power root by prefix function
    f = [0]*len(w)
    for i in range(1, len(w)):
        j = f[i-1]
        while j and w[i] != w[j]:
            j = f[j-1]
        f[i] = j + (w[i] == w[j])
    p = len(w)-f[-1]
    return p if len(w) % p == 0 else len(w)


def check_word(primes, marks, n, d):
    r = 1
    for p in primes:
        r *= p
    for omitted in range(-1, len(primes)):
        w = ['a']*(n*r)
        for j in range(r):
            for i, p in enumerate(primes):
                w[j*n+marks[i]+d*(i != omitted and j % p == 0)] = 'b'
        got = period(w)
        assert got == (len(w) if omitted < 0 else len(w)//primes[omitted])


def quadratic(x, y):
    coeff = Counter()
    for i, j, k in permutations(range(3)):
        coeff[tuple(sorted((x[i], y[j])))] += 1 if (i+1) % 3 == j else -1
    return any(coeff.values())


if __name__ == '__main__':
    count = 0
    for labels in product(range(6), repeat=6):
        x, y = labels[:3], labels[3:]
        if len(set(labels)) < 3 or quadratic(x, y):
            continue
        count += 1
        assert (len(set(zip(x, y))) < 3 or len(set(x)) == 1
                or len(set(y)) == 1 or x == y)
    print("degenerate triples", count)
    for d in range(1, 7):
        check_word([2, 3, 5, 7], [10, 52, 140, 280], 480, d)
    print("word checks", 30)
