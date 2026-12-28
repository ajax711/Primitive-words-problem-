"""Small instances of the joint family, including split seam gaps."""
from itertools import product
from math import prod
from check_affine_spines import period


def check(primes, rows, n=400):
    r = prod(primes)
    sites = [10, 52, 140, 280][:len(rows)]
    checks = 0
    for changes in product((-1, 0, 1), repeat=len(rows)):
        w = ['a']*(n*r)
        for j in range(r):
            for x, p, d in zip(sites, rows, changes):
                z = d*((j % p == 0) - (j % p == 1))
                w[j*n+x+z] = 'b'
        active = {p for p, d in zip(rows, changes) if d}
        assert period(w) == n*prod(active)
        assert w.count('b') == r*len(rows)
        gaps = [len(g) for g in ''.join(w).split('b')]
        assert sum(gaps) == (n-len(rows))*r
        if not active:
            cyclic = [gaps[0]+gaps[-1]]+gaps[1:-1]
            assert cyclic == cyclic[:len(rows)]*r
        checks += 1
    return checks


if __name__ == '__main__':
    print("joint families", check([2, 3], [2, 2, 3, 3]) +
          check([2, 3, 5], [2, 3, 5, 5]))
