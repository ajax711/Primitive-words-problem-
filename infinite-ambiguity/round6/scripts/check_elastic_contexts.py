"""Finite checks for elastic-contexts.md, using reading order."""
from itertools import product
from fractions import Fraction


def words():
    z = 'abba'
    for i, j in product(range(len(z)), repeat=2):
        p, q = z[i:], z[j:]
        if not i:
            p = ''
        if not j:
            q = ''
        x = z*3 + 'bba' + z*4
        y = z*2 + 'aab' + z*3
        l, r = (p+x)[:len(x)], (q+y)[:len(y)]
        assert p+x == l+p and q+y == r+q
        start, center, end = 'ab', 'bb', 'aba'
        w = start + l*4 + center + (r*4)[::-1] + end
        for tape, prefix, step, buf, nominal in (
                (w, start, l, p, x), (w[::-1], end[::-1], r, q, y)):
            cut = len(prefix)+2*len(step)
            adj = cut+len(buf)
            assert tape[adj-len(nominal):adj+len(nominal)] == nominal*2
            actual = tape[cut:]+tape[:cut]
            shifted = tape[adj:]+tape[:adj]
            assert buf+shifted*3 == actual*3+buf
        yield 1


def slopes():
    for a, b in product(range(1, 7), repeat=2):
        m = 4*(a+b)-2
        w, h = a*m, b*m
        xs = range(a, w, a)
        ys = range(b, h, b)
        excluded = {Fraction(y*w-x*h, x*(w-x)*w)
                    for x, y in product(xs, ys)}
        k = 1
        while Fraction(1, k) in excluded or 2*w*w >= h*k:
            k += 1
        def curve(x):
            return Fraction(h*x, w) + Fraction(x*(w-x), k)
        assert not {curve(x) for x in xs}.intersection(ys)
        assert all(curve(x+1) > curve(x) for x in range(w))
        yield 1


if __name__ == '__main__':
    print("phase pairs", sum(words()), "slopes", sum(slopes()))
