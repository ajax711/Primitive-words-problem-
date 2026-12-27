"""Scout A, route A2: test the non-crossing witness statement on integer alphabets.
A gap vector x (cyclic word over an integer alphabet) of length n has non-crossing witnesses if for each prime p | n
there is a chord (i, i + j*n/p mod n), 1 <= j < p, with x[i] != x[i+j*n/p], and the chosen chords pairwise do not cross
on the circle (shared endpoints allowed). Standard library only. Runtime about 10 seconds."""
import itertools, random

def primes(n):
    ps, m, d = [], n, 2
    while d * d <= m:
        if m % d == 0:
            ps.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        ps.append(m)
    return ps

def primitive(x):
    n = len(x)
    return all(x != x[n // p:] + x[:n // p] for p in primes(n))

def cross(c1, c2):
    a, b = c1; c, d = c2
    if len({a, b, c, d}) < 4:
        return False
    return (a < c < b < d) or (c < a < d < b)

def has_nc(x):
    n = len(x); W = []
    for p in primes(n):
        s = set()
        for i in range(n):
            for j in range(1, p):
                k = (i + j * n // p) % n
                if x[i] != x[k]:
                    s.add(tuple(sorted((i, k))))
        W.append(sorted(s))
    def rec(t, chosen):
        if t == len(W):
            return True
        return any(all(not cross(c, d) for d in chosen) and rec(t + 1, chosen + [c]) for c in W[t])
    return rec(0, [])

def exhaustive(n, k):
    tot = bad = 0
    for x in itertools.product(range(k), repeat=n):
        if primitive(x):
            tot += 1
            bad += not has_nc(x)
    return tot, bad

def periodic_sums(n, trials, K, seed):
    rnd = random.Random(seed); ps = primes(n); tot = bad = 0
    for _ in range(trials):
        comps = [[rnd.randrange(K) for _ in range(n // p)] for p in ps]
        sub = rnd.sample(range(len(ps)), rnd.randint(2, len(ps)))
        x = tuple(sum(comps[t][i % (n // ps[t])] for t in sub) for i in range(n))
        if primitive(x):
            tot += 1
            bad += not has_nc(x)
    return tot, bad

if __name__ == "__main__":
    print("n=6, 4 letters, exhaustive:", exhaustive(6, 4))
    print("n=12, 3 letters, exhaustive:", exhaustive(12, 3))
    for n in (30, 42, 60):
        print("n=%d, periodic-sum samples:" % n, periodic_sums(n, 1500, 2, 2))

# ---- Partial lemma of scout-A.md section 2: f = prod_p (1 - sigma^{n/p}) e_0 ----
from fractions import Fraction

def f_vector(n):
    f = [0] * n; f[0] = 1
    for p in primes(n):
        d = n // p
        f = [f[i] - f[(i - d) % n] for i in range(n)]
    return f

def rank(rows):
    rows = [[Fraction(v) for v in r] for r in rows]; r = 0
    if not rows:
        return 0
    m = len(rows[0])
    for c in range(m):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                t = rows[i][c] / rows[r][c]
                rows[i] = [a - t * b for a, b in zip(rows[i], rows[r])]
        r += 1
    return r

def phi(n):
    return sum(1 for k in range(1, n + 1) if __import__('math').gcd(k, n) == 1)

def check_lemma(n):
    f = f_vector(n)
    shifts = [[f[(i - j) % n] for i in range(n)] for j in range(n)]
    ok_orth = True
    for p in primes(n):
        d = n // p
        for r0 in range(d):  # basis vector of V_p: indicator of the class r0 mod d
            v = [1 if i % d == r0 else 0 for i in range(n)]
            ok_orth &= all(sum(a * b for a, b in zip(s, v)) == 0 for s in shifts)
    return ok_orth, rank(shifts) == phi(n), max(abs(v) for v in f) <= 2 ** len(primes(n))

if __name__ == "__main__":
    for n in (6, 12, 30, 42, 60, 210):
        print("lemma f, n=%d: (orthogonal to all V_p, rank = phi(n), |f| <= 2^omega):" % n, check_lemma(n))

# ---- vertex-disjoint variant (shared endpoints forbidden) ----
def cross_disjoint(c1, c2):
    a, b = c1; c, d = c2
    if len({a, b, c, d}) < 4:
        return True
    return (a < c < b < d) or (c < a < d < b)

if __name__ == "__main__":
    cross = cross_disjoint
    print("vertex-disjoint, n=6, 4 letters:", exhaustive(6, 4))
    print("vertex-disjoint, n=12, 3 letters:", exhaustive(12, 3))
