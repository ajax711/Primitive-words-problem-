"""Finite tests for reports/two-primes.md. No imports from previous campaigns."""
import itertools
from random import Random


def first(x, y):
    return next((i for i, a in enumerate(x) if i >= len(y) or a != y[i]), len(x))


def certificate(z, p, q):
    n = len(z)
    if all(any(len(z[i]) != len(z[i-d]) for i in range(n)) for d in (p, q)):
        return 'length'
    for i, s in enumerate(z):
        nxt, prev = z[(i+p)%n], z[i-p]
        for j in range(1, p):
            x = z[i-j*q]
            if first(s, x) + first(s[::-1], nxt[::-1]) < len(s):
                return 'forward'
            if first(s, prev) + first(s[::-1], x[::-1]) < len(s):
                return 'reverse'
    return 'period'


def verify(z, p, q):
    word = ''.join('#'+x for x in z)
    primitive = word not in (word+word)[1:-1]
    result = certificate(z, p, q)
    assert primitive == (result != 'period'), (z, result)
    return result


if __name__ == '__main__':
    from collections import Counter
    rng = Random(61217)
    for p, q, symbols in [(2,3,['','a','b','aa','ab','ba','bb']), (3,5,['','a'])]:
        print(p, q, 'exhaustive', Counter(verify(z,p,q) for z in itertools.product(symbols, repeat=p*q)))
    for p,q in [(2,3),(2,5),(3,5),(5,7)]:
        counts = Counter()
        for d in [p,q]:
            for _ in range(5000):
                lengths = [rng.randrange(10) for _ in range(d)]
                z = [''.join(rng.choices('ab',k=lengths[i%d])) for i in range(p*q)]
                counts[verify(z,p,q)] += 1
        print(p, q, 'periodic lengths', counts)
