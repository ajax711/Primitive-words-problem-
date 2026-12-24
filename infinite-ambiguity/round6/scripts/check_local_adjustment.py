"""Exact branching and repair examples for local-adjustment section 3."""
from fractions import Fraction as Q
from math import floor, ceil


def check(t, n):
    # A star with n leaves. Each pair pays 1 at the special center and
    # j at its leaf, with a singleton available at every leaf.
    weights = [1+i%3 for i in range(n)]
    v = [Q(1,n)]*n + [1-Q(j,n) for j in weights]
    x = [t*q for q in v]
    expected = [Q(0)]*len(v)
    leaves = 0

    def visit(a, prob):
        nonlocal leaves
        free = [i for i in range(n) if a[i].denominator != 1]
        if free:
            i,j = free[:2]
            up = min(ceil(a[i])-a[i], a[j]-floor(a[j]))
            down = min(a[i]-floor(a[i]),ceil(a[j])-a[j])
            for step,p in ((up,down/(up+down)),(-down,up/(up+down))):
                b = a.copy()
                b[i] += step
                b[j] -= step
                visit(b,prob*p)
            return
        assert sum(a[:n]) == t
        # Freeze the independent leaf singleton variables in two
        # branches using a shared uniform random number.
        cuts = sorted({Q(0),Q(1)} | {q-floor(q) for q in a[n:]})
        for lo,hi in zip(cuts,cuts[1:]):
            b = [q/t for q in a[:n]]
            for i,j in enumerate(weights):
                q = a[n+i]
                raw = Q(floor(q)+int(lo < q-floor(q)),t)
                err = 1-j*b[i]-raw
                assert abs(err) <= Q(4*max(weights),t)
                b.append(raw+err)
                assert b[-1] > 0 and b[-1]+j*b[i] == 1
            for i,q in enumerate(b):
                assert (t*q).denominator == 1
                expected[i] += prob*(hi-lo)*q
            leaves += 1
    visit(x,Q(1))
    assert expected == v
    return leaves


if __name__ == "__main__":
    print(sum(check(t,n) for t in range(101,114) for n in range(5,11)),
          "terminal outcomes")
