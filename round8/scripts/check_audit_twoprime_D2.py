"""Independent check of twoprime-D (Theorems T, T') and r2q-D on real words of D^m, D = a(ab+)+.
For each word w = z_0...z_{m-1} in D^m: compare (direct primitivity of w) with the cover
  C0 (gap vector of tau(w) primitive), C1 (disjoint non-crossing unequal U-pair and V-pair),
  C2 (shared endpoint x, start partner J, end partner K of different kinds, order J,x,K, min StartMis <= max EndMis),
or (mode r2q) C0 + N(S,+-2) only. Reports soundness violations and coverage misses.
Usage: python3 check_audit_twoprime_D2.py  (runtime ~ a few minutes)"""
import itertools, random, sys

def primitive(w):
    return (w + w).find(w, 1) == len(w)

def startmis(S, X):
    r = [t for t in range(min(len(S), len(X))) if S[t] != X[t]]
    if len(X) < len(S): r.append(len(X))
    return r

def endmis(S, X):
    d = len(X) - len(S)
    r = [t for t in range(len(S)) if 0 <= t + d < len(X) and S[t] != X[t + d]]
    if len(X) < len(S): r.append(len(S) - len(X) - 1)
    return r

def primes(m):
    ps, k, n = [], 2, m
    while k * k <= n:
        if n % k == 0:
            ps.append(k)
            while n % k == 0: n //= k
        k += 1
    if n > 1: ps.append(n)
    return ps

def c0(z, m, shifts):
    l = [len(s) for s in z]
    return all(any(l[i] != l[(i + s) % m] for i in range(m)) for s in shifts)

def crossing(i, j, k, l, m):
    # chords {i,j},{k,l}, four distinct points; cross iff exactly one of k,l in open arc (i,j)
    def inside(x):
        return 0 < (x - i) % m < (j - i) % m
    return inside(k) != inside(l)

def cover_general(z, m):
    p, q = primes(m)
    U, V = m // p, m // q
    if c0(z, m, (U, V)): return True
    up = [(i, (i + U * a) % m) for i in range(m) for a in range(1, p) if z[i] != z[(i + U * a) % m]]
    vq = [(i, (i + V * a) % m) for i in range(m) for a in range(1, q) if z[i] != z[(i + V * a) % m]]
    for (i, j) in up:
        for (k, l) in vq:
            if len({i, j, k, l}) == 4 and not crossing(i, j, k, l, m): return True
    # C2: x shared; J start partner, K end partner, of different kinds
    for (x, P) in up:
        for (y, Qq) in vq:
            if x != y: continue
            for (J, K) in ((P, Qq), (Qq, P)):
                if (K - x) % m < (J - x) % m:
                    sm, em = startmis(z[x], z[J]), endmis(z[x], z[K])
                    if sm and em and min(sm) <= max(em): return True
    return False

def cover_r2q(z, m):
    q = m // 2
    if c0(z, m, (q, 2)): return True
    for S in range(m):
        a = startmis(z[S], z[(S + q) % m]); b = endmis(z[S], z[(S + 2) % m])
        if a and b and min(a) <= max(b): return True
        a = startmis(z[S], z[(S - 2) % m]); b = endmis(z[S], z[(S + q) % m])
        if a and b and min(a) <= max(b): return True
    return False

def run(m, tuples, cov, label):
    bad_sound = bad_cov = n = 0
    for z in tuples:
        w = ''.join(z)
        pr = primitive(w)
        cv = cov(z, m)
        n += pr
        if cv and not pr: bad_sound += 1
        if pr and not cv:
            bad_cov += 1
            if bad_cov <= 3: print('  MISS', m, z)
    print(f'{label} m={m}: primitive={n} soundness_violations={bad_sound} misses={bad_cov}', flush=True)

def segs(maxlen):
    out = []
    for L in range(3, maxlen + 1):
        for t in itertools.product('ab', repeat=L - 2):
            s = 'aa' + ''.join(t)
            if s[2] == 'b' and 'aa' not in s[1:] and s[-1] == 'b': out.append(s)
    return out

random.seed(1)
pool = segs(6)  # all D-words of length <= 6: aab,aabb,aabbb,aabab,aabbbb,aababb,aabbab
small = ['aab', 'aabb', 'aabab']
eq = ['aabab', 'aabbb', 'aabbab', 'aababb']
for m in (6, 10):
    run(m, itertools.product(small, repeat=m), cover_r2q, 'r2q exh{aab,aabb,aabab}')
run(6, itertools.product(pool, repeat=6), cover_r2q, 'r2q exh pool<=6')
for m in (6, 10, 12, 15, 18, 20, 21, 24, 28, 35, 36, 45):
    run(m, itertools.product(small, repeat=m) if m <= 10 else [], cover_general, 'general exh') if m <= 10 else None
def structured(m, N):
    # near-periodic tuples: background with period g or U or V plus a few defects, mixed pools
    p, q = primes(m)
    out = []
    for _ in range(N):
        per = random.choice([1, m // (p * q), m // p, m // q, 2, 3])
        P = random.choice([small, eq, pool, ['aab', 'aabb']])
        base = [random.choice(P) for _ in range(per)]
        z = [base[i % per] for i in range(m)]
        for _ in range(random.choice([1, 1, 2, 2, 3])):
            z[random.randrange(m)] = random.choice(P)
        out.append(tuple(z))
    return out
for m in (6, 10, 14, 22, 26):
    run(m, structured(m, 20000), cover_r2q, 'r2q structured')
for m in (12, 15, 18, 20, 21, 24, 28, 33, 35, 36, 40, 45, 50, 54, 63, 75):
    run(m, structured(m, 6000), cover_general, 'general structured')
# extra exhaustive runs
run(6, itertools.product(eq, repeat=6), cover_general, 'general exh eq-pool')
run(12, itertools.product(small, repeat=12), cover_general, 'general exh')
run(15, itertools.product(['aab', 'aabb', 'aabab'], repeat=15) if len(sys.argv) > 1 else itertools.product(['aab', 'aabb'], repeat=15), cover_general, 'general exh')
run(20, itertools.product(['aab', 'aabb'], repeat=20), cover_general, 'general exh 2-pool')
run(21, itertools.product(['aab', 'aabb'], repeat=21), cover_general, 'general exh 2-pool')
# equal-length pools: C0 never fires, so C1/C2 carry everything (Lemma S, Theorem 1' Case A)
e2 = ['aabab', 'aabbb']; e3 = ['aababb', 'aabbab', 'aabbbb']
for m in (6, 10, 12, 14, 15, 18, 20, 21):
    run(m, itertools.product(e2, repeat=m), cover_general, 'general exh equal-2')
for m in (6, 10, 14):
    run(m, itertools.product(e2, repeat=m), cover_r2q, 'r2q exh equal-2')
for m in (6, 10, 12):
    run(m, itertools.product(e3, repeat=m), cover_general, 'general exh equal-3')
# mixed lengths in V-periodic length pattern (Case B): lengths alternate by parity
for m in (6, 10, 14):
    run(m, itertools.product(*[(['aab', 'aabb'] if i % 2 == 0 else ['aabab', 'aabbb']) for i in range(m)]), cover_r2q, 'r2q exh caseB')
