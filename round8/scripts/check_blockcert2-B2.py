#!/usr/bin/env python3
"""Agent B2, round8/reports/blockcert2-B2.md: brute-force checks (standard library only).

T1  Lemma T (two one-bit-apart blocks): for X, Y in {0,1}^d differing in exactly one bit and every
    non-constant filling z in {X,Y}^m, phi(z) is a binary proper power iff z is a block-level proper power.
T2  Barrier P (Pal u NonSq): for every palindromic square phi(z), z in B^m, m = 0 mod 4, the least
    certificate for membership in L0 = Pal u NonSq has size >= m/2 (exact minimum computed).
T3  Path patterns: for squarefree m and a prime q | m, the path pattern P_0 = 0, P_i = P_{i-1} + m/q_i
    (letters alternating) blocks exactly the primes != q, and its positions are distinct mod m/q.
Usage: python3 check_blockcert2-B2.py            (about 1 minute)
"""
import itertools, sys

def is_power(w):
    n = len(w)
    for p in range(1, n // 2 + 1):
        if n % p == 0 and w == w[:p] * (n // p):
            return True
    return False

def t1(dmax=4, mmax=8):
    bad = tested = 0
    for d in range(1, dmax + 1):
        for X in itertools.product('01', repeat=d):
            X = ''.join(X)
            for pos in range(d):
                Y = X[:pos] + ('1' if X[pos] == '0' else '0') + X[pos + 1:]
                for m in range(2, mmax + 1):
                    for z in itertools.product((0, 1), repeat=m):
                        if len(set(z)) < 2:
                            continue
                        w = ''.join(X if c == 0 else Y for c in z)
                        tested += 1
                        if is_power(w) != is_power(z):
                            bad += 1
    print(f"T1: {tested} non-constant fillings (d<={dmax}, m<={mmax}), mismatches: {bad}")
    return bad == 0

def in_L0(w):
    n = len(w)
    if w == w[::-1]:
        return True
    if n % 2 == 1:
        return True
    return w[:n // 2] != w[n // 2:]

def min_cert(z, B, m):
    for k in range(m + 1):
        for I in itertools.combinations(range(m), k):
            free = [i for i in range(m) if i not in I]
            ok = True
            for fill in itertools.product(range(len(B)), repeat=len(free)):
                zz = list(z)
                for i, c in zip(free, fill):
                    zz[i] = c
                if not in_L0(''.join(B[c] for c in zz)):
                    ok = False
                    break
            if ok:
                return k
    return m

def t2():
    allok = True
    for B, ms in ((('0', '1'), (4, 8)), (('01', '10'), (4, 8)), (('001', '011'), (4, 8))):
        for m in ms:
            worst = None
            cnt = 0
            for z in itertools.product(range(len(B)), repeat=m):
                w = ''.join(B[c] for c in z)
                if w == w[::-1] and w[:len(w) // 2] == w[len(w) // 2:]:
                    cnt += 1
                    c = min_cert(z, B, m)
                    worst = c if worst is None else min(worst, c)
                    if c < m // 2:
                        allok = False
            print(f"T2: B={B} m={m}: {cnt} palindromic squares, smallest certificate {worst} (bound m/2 = {m // 2})")
    return allok

def primes_of(m):
    ps, p, r = [], 2, m
    while p * p <= r:
        if r % p == 0:
            ps.append(p)
            while r % p == 0:
                r //= p
        p += 1
    if r > 1:
        ps.append(r)
    return ps

def t3():
    ok = True
    for m in (6, 30, 42, 105, 210, 330, 2310, 30030):
        ps = primes_of(m)
        for q in ps:
            others = [p for p in ps if p != q]
            P = [0]
            for p in others:
                P.append((P[-1] + m // p) % m)
            letters = [i % 2 for i in range(len(P))]
            blocked = set()
            for p in ps:
                r = m // p
                for i in range(len(P)):
                    for j in range(i + 1, len(P)):
                        if (P[i] - P[j]) % r == 0 and letters[i] != letters[j]:
                            blocked.add(p)
            distinct = len({x % (m // q) for x in P}) == len(P)
            good = blocked == set(others) and distinct and len(P) == len(ps)
            ok &= good
        print(f"T3: m={m} primes={ps}: path patterns block exactly the other primes: {ok}")
    return ok

if __name__ == '__main__':
    r = [t1(), t2(), t3()]
    print("ALL OK" if all(r) else "FAILURE")
    sys.exit(0 if all(r) else 1)
