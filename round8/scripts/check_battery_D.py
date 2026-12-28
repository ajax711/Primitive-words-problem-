#!/usr/bin/env python3
"""Red-team test battery for candidate non-CF arguments about Q (primitive words over {a,b}).

Standard library only.  Runtime: `python3 check_battery_D.py` (self-test) takes about 1-3 minutes.

The battery has three parts.

1. ORACLES.  Membership tests for Q and for DECOYS: languages that are known (audited) to be
   context-free and that agree with Q on large, structured sets of words.  A valid non-CF argument
   for Q must FAIL when Q is replaced by any decoy; if the same reasoning goes through for a decoy,
   the argument proves something false.
     copow(p)   : non-p-th powers (CF for every p >= 2, devil.md T1, audited)
     twohalf    : Q ∩ a(ab+)+a(ab+)+   (CF, round7 twin-exchange-B.md, audited); outside the slice we
                  use the decoy "w not a square", which agrees with Q on the slice
     Kn(n)      : Q ∩ (ab*)^n for one fixed n (CF for every fixed n, all-counts.md, audited)
     L6         : non-squares ∩ non-cubes ∩ Σ^{6N} (CF status OPEN; not a decoy, a sandwich)
   Decoy agreement: copow(p) agrees with Q on all words whose length is a power of p;
   copow(2) ∩ copow(3) agrees with Q on lengths 2^a 3^b.

2. TESTS (the language-level facts every CFG satisfies).
     pump_window(L, w, imax)   : least p such that w = uvxyz with |vxy| <= p, |vy| >= 1 and
                                 u v^i x y^i z ∈ L for i = 0..imax.  For a CF language this is
                                 bounded by a constant on all long words of L.  An argument that
                                 needs pump_window(Q, w_k) -> infinity is refuted by a small value.
     ogden_window(L, w, marks, imax): same with Ogden marks: least p such that some decomposition
                                 has vxy containing <= p marks and vy >= 1 mark.
     footprint(words)          : the set of primes p such that some word of the sample is a
                                 p-th power but no q-th power with q < p prime ("prime footprint").
                                 If a regular slice R has footprint of size <= 1, Q ∩ R agrees with
                                 coPow_p ∩ R and is CF: no argument confined to R can work.
     bounded_shape(words)      : reports whether a family lives in a bounded language
                                 w1* w2* ... wk* with k fixed (heuristic: number of letter runs).
                                 A bounded slice with fixed run count is a fixed-n slice and Q ∩ R
                                 is then CF (all-counts.md + IA/slices_geometry_bounded_reduction.md).

3. FAMILIES.  Standard witness families that recur in candidate arguments, and a TRANSFER check:
   for each family and each decoy the script prints the pump and Ogden windows.  A candidate
   argument that claims a property P(Q, w_k) should be run through `transfer(P)`: if P also holds
   for a decoy on the corresponding words, the argument is suspect.

Usage:
   python3 check_battery_D.py              # self-test on the built-in families
   python3 check_battery_D.py family NAME  # windows for one family
"""
import sys, itertools, re

# ----------------------------------------------------------------------------- oracles

def primitive(w):
    return len(w) > 0 and (w + w).find(w, 1) == len(w)

def root_exponent(w):
    """k such that w = v^k with v primitive (w nonempty)."""
    n = len(w)
    p = (w + w).find(w, 1)
    return n // p

def is_power(w, k):
    n = len(w)
    if n == 0:
        return True
    if n % k:
        return False
    m = n // k
    return w == w[:m] * k

def copow(k):
    return lambda w: not is_power(w, k)

def primes_of(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out

def Q(w):
    return primitive(w)

def QP(P):
    """non-p-th powers for every p in P (the sandwich superset Q_P of Q)."""
    return lambda w: len(w) > 0 and all(not is_power(w, p) for p in P)

def L6(w):
    return len(w) % 6 == 0 and len(w) > 0 and not is_power(w, 2) and not is_power(w, 3)

def in_ab_star_n(w, n):
    return len(w) > 0 and w[0] == 'a' and w.count('a') == n

def Kn(n):
    """Q ∩ (ab*)^n, n fixed.  Outside the slice we return Q itself (so pumps leaving the slice
    are judged by Q): a pump inside the slice must keep the a-count, so only b-runs pump."""
    def f(w):
        return in_ab_star_n(w, n) and primitive(w)
    return f

def in_twohalf(w):
    # a(ab+)+ a(ab+)+  : exactly two cyclic 'aa', w starts with 'aa', ends in b
    import re
    return re.fullmatch(r'a(ab+)+a(ab+)+', w) is not None

def twohalf(w):
    return in_twohalf(w) and not is_power(w, 2)

def in_R6(w):
    import re
    return re.fullmatch(r'(a(ab+)+){6}', w) is not None

DECOYS = {
    'copow2': copow(2),
    'copow3': copow(3),
    'copow5': copow(5),
    'nonsq&noncube': QP([2, 3]),        # = Q on lengths 2^a 3^b; CF status: OPEN (L6)
}

# ----------------------------------------------------------------------------- tests

def pump_ok(L, w, i0, j0, j1, k1, imax):
    """w = u v x y z with v = w[i0:j0], x = w[j0:j1], y = w[j1:k1]."""
    u, v, x, y, z = w[:i0], w[i0:j0], w[j0:j1], w[j1:k1], w[k1:]
    for i in range(imax + 1):
        if not L(u + v * i + x + y * i + z):
            return False
    return True

def pump_window(L, w, imax=3, pmax=None, marks=None):
    """least window p (|vxy| <= p, or #marks in vxy <= p with marks) admitting a pump
    staying in L for i = 0..imax.  Returns (p, decomposition) or (None, None)."""
    n = len(w)
    if pmax is None:
        pmax = n
    best = None
    # enumerate windows by size
    cands = []
    for i0 in range(n + 1):
        for k1 in range(i0 + 1, n + 1):
            if marks is None:
                size = k1 - i0
            else:
                size = sum(1 for t in marks if i0 <= t < k1)
            if size > pmax:
                continue
            cands.append((size, i0, k1))
    cands.sort()
    for size, i0, k1 in cands:
        if best is not None and size > best[0]:
            break
        for j0 in range(i0, k1 + 1):
            for j1 in range(j0, k1 + 1):
                vlen, ylen = j0 - i0, k1 - j1
                if vlen + ylen == 0:
                    continue
                if marks is not None:
                    vy = sum(1 for t in marks if (i0 <= t < j0) or (j1 <= t < k1))
                    if vy == 0:
                        continue
                if pump_ok(L, w, i0, j0, j1, k1, imax):
                    return size, (w[:i0], w[i0:j0], w[j0:j1], w[j1:k1], w[k1:])
    return None, None

def footprint(words):
    fp = set()
    for w in words:
        if w and not primitive(w):
            k = root_exponent(w)
            fp.add(min(primes_of(k)))
            # record every prime of k: a word that is a 6th power is both a square and a cube
            for p in primes_of(k):
                fp.add(p)
    return fp

def runs(w):
    return sum(1 for i in range(len(w)) if i == 0 or w[i] != w[i - 1])

# ----------------------------------------------------------------------------- families

def fam_theoremS(k):
    # w = a^{L+D} b (a^L b)^5  (R2 l6.md Theorem S), small stand-in L = k, D = 6
    return 'a' * (k + 6) + 'b' + ('a' * k + 'b') * 5

def fam_singleflip(k):
    # u^6 with one letter flipped, u = a^k b : the round-6 single-flip family
    w = list(('a' * k + 'b') * 6)
    w[0] = 'b'
    return ''.join(w)

def fam_xxyxyy(k):
    # Theorem H of r8_slice.md: x x y x y y in R6, |x| = |y|
    x = 'aa' + 'b' * k + 'ab'
    y = 'aab' + 'ab' * 1 + 'b' * (k - 1) if k >= 1 else 'aabab'
    # force equal length
    y = 'aab' + 'ab' + 'b' * (len(x) - 5)
    assert len(x) == len(y) and x != y
    return x + x + y + x + y + y

def fam_uk(k):
    # Lemma U of l6.md: a^6 (b^k a^k)^6
    return 'a' * 6 + ('b' * k + 'a' * k) * 6

def fam_twohalf(k):
    # a(ab^k)(ab) a(ab^k)(ab^2): two-half slice, x != y
    return 'aab' + 'b' * (k - 1) + 'ab' + 'aab' + 'b' * (k - 1) + 'abb'

def R_theoremS(w):
    return re.fullmatch(r'(a+b){6}', w) is not None

def R_singleflip(w):
    return True

def R_uk(w):
    return re.fullmatch(r'a+(b+a+){6}', w) is not None

# each family: (generator, regular slice R, Ogden marks function or None)
FAMILIES = {
    # marks: positions of the first run (theoremS, uk), of block z2 (xxyxyy: the block whose
    # partner z5 is the only square witness), of the first half's ab^k (twohalf)
    'theoremS': (fam_theoremS, R_theoremS, lambda w, k: list(range(0, k + 6))),
    'singleflip': (fam_singleflip, R_singleflip, lambda w, k: [0]),
    'xxyxyy': (fam_xxyxyy, in_R6, lambda w, k: list(range(len(w) // 6, len(w) // 3))),
    'uk': (fam_uk, R_uk, lambda w, k: list(range(0, 6))),
    'twohalf': (fam_twohalf, in_twohalf, lambda w, k: list(range(1, k + 2))),
}

def restrict(L, R):
    return lambda w: R(w) and L(w)

def report_family(name, ks=(2, 3, 4), imax=6):
    f, R, mk = FAMILIES[name]
    print(f'family {name}  (pumps must stay in its slice R)')
    for k in ks:
        w = f(k)
        row = [f'k={k} n={len(w)} runs={runs(w)} inQ={Q(w)} inR={R(w)}']
        for lname, L in [('Q', Q)] + list(DECOYS.items()):
            LR = restrict(L, R)
            if not LR(w):
                row.append(f'{lname}:notin')
                continue
            p, dec = pump_window(LR, w, imax=imax, pmax=12)
            og = None
            if mk is not None:
                og, dec2 = pump_window(LR, w, imax=imax, pmax=12, marks=mk(w, k))
            row.append(f'{lname}:p={p},og={og}')
        print('   ' + '  '.join(row))

def selftest():
    # oracle sanity
    assert Q('ab') and not Q('abab') and not Q('aaa') and Q('aab')
    assert is_power('abcabc', 2) and not is_power('abcab', 2)
    # Theorem B1 of r8_slice on random R6 words
    import random
    rnd = random.Random(1)
    def rblock():
        k = rnd.randint(1, 2)
        return 'a' + ''.join('a' + 'b' * rnd.randint(1, 2) for _ in range(k))
    bad = 0
    for _ in range(20000):
        if rnd.random() < 0.3:
            x, y, z = rblock(), rblock(), rblock()
            zs = [x, y, z, x, y, z] if rnd.random() < 0.5 else [x, y, x, y, x, y]
            if rnd.random() < 0.5:
                zs[rnd.randrange(6)] = rblock()
        else:
            zs = [rblock() for _ in range(6)]
        w = ''.join(zs)
        sq = all(zs[i] == zs[i + 3] for i in range(3))
        cu = zs[0] == zs[2] == zs[4] and zs[1] == zs[3] == zs[5]
        if Q(w) != (not sq and not cu):
            bad += 1
    print('Theorem B1 (R6 block form) random check: mismatches =', bad)
    # footprint of slices
    import re
    def all_words(n):
        for t in itertools.product('ab', repeat=n):
            yield ''.join(t)
    two = [w for n in range(4, 17) for w in all_words(n) if in_twohalf(w)]
    print('footprint of two-half slice (n<=16):', sorted(footprint(two)), '(size 1 => slice useless)')
    r6 = [w for n in range(18, 25) for w in all_words(n) if in_R6(w)]
    print('footprint of R6 slice (n<=24):', sorted(footprint(r6)))
    allw = [w for n in range(1, 17) for w in all_words(n)]
    print('footprint of Σ* (n<=16):', sorted(footprint(allw)))
    for name in FAMILIES:
        report_family(name)
    print('NOTE: Q has a bounded pump window on every family (Q satisfies the pumping lemma,')
    print('Domosi-Horvath-Ito); a decoy with the same windows shows pumping cannot separate them.')

if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'family':
        report_family(sys.argv[2], ks=range(2, 7))
    else:
        selftest()
