"""Finite check of the relabeling bound. Run with Python 3."""
from itertools import product, combinations
from math import prod


def primitive(word):
    return all(word != word[:i] * (len(word)//i)
               for i in range(1, len(word)) if len(word) % i == 0)


def partitions(n, seen=0):
    if not n:
        yield ()
        return
    for v in range(seen+1):
        for suffix in partitions(n-1, max(seen, v+1)):
            yield (v,) + suffix


def check():
    for n in range(1, 10):
        total = 0
        for word in partitions(n):
            if not primitive(word):
                continue
            total += 1
            assert any(primitive(tuple(c[i] for i in word))
                       for c in product(range(min(n, 2)), repeat=max(word)+1))
        print(n, total, min(n, 2))
    for t, primes, h in [(3,[2,3,5],3), (4,[2,3,5,7,11,13],6)]:
        edges = list(combinations(range(t), 2))
        n = h * prod(primes)
        # Coordinate of an index in a residue coset is its quotient modulo p.
        word = tuple(edges[j%h][int((j//h)%primes[j%h] != 0)] for j in range(n))
        def differences(p):
            return {tuple(sorted((word[j], word[j-n//p]))) for j in range(n)
                    if word[j] != word[j-n//p]}
        for p, pair in zip(primes, edges):
            assert differences(p) == {pair}
        assert set(primes) >= {p for p in (2,3) if h%p == 0}
        print(n, "forced colors", t)


if __name__ == "__main__":
    check()
