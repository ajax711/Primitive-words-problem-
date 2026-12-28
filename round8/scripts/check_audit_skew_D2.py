"""Independent check of Lemma S (skew-A.md §1): random CNF grammars, z in L(G), every decomposition
z = P f M f' P' with S =>* P X P', X =>* f Y f', Y =>* M; a = C(f,f'), b = C(g,h) (full context relations);
if (X,Y) in (ab)^N a for N = idempotent exponent, then z^(2N+1) must be in L(G) (CYK).
Usage: python3 check_audit_skew_D2.py TRIALS SEED   (stdlib; ~1 min for 300)"""
import random, sys, itertools
from functools import lru_cache

def gen_grammar(rng, g):
    rules = []  # (X, A, B)
    for X in range(g):
        for _ in range(rng.randint(1, 3)):
            rules.append((X, rng.randrange(g), rng.randrange(g)))
    term = {(X, c) for X in range(g) for c in 'ab' if rng.random() < 0.3}
    return rules, term

def cyk(w, g, rules, term):
    n = len(w)
    T = [[0] * (n + 1) for _ in range(n + 1)]  # bitmask of X deriving w[i:j]
    for i in range(n):
        for X in range(g):
            if (X, w[i]) in term: T[i][i + 1] |= 1 << X
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L; m = 0
            for k in range(i + 1, j):
                l, r = T[i][k], T[k][j]
                if l and r:
                    for (X, A, B) in rules:
                        if l >> A & 1 and r >> B & 1: m |= 1 << X
            T[i][j] = m
    return T

def ctx_rel(u, v, g, rules, term):
    """C(u,v)[X] = bitmask of Y with X =>* u Y v (CNF, sentential forms)."""
    s = u + '#' + v
    Tu = cyk(u, g, rules, term); Tv = cyk(v, g, rules, term)
    @lru_cache(None)
    def C(i, j):  # remaining context u[i:], v[:j]
        res = [0] * g
        for X in range(g):
            m = 0
            if i == len(u) and j == 0: m |= 1 << X
            for (Z, A, B) in rules:
                if Z != X: continue
                # A derives u[i:k], B on spine
                for k in range(i + 1, len(u) + 1):
                    if Tu[i][k] >> A & 1: m |= C(k, j)[B]
                # B derives v[k:j], A on spine
                for k in range(0, j):
                    if Tv[k][j] >> B & 1: m |= C(i, k)[A]
            res[X] = m
        return tuple(res)
    # fixpoint: spine relation may need iteration (unit-like loops are impossible in CNF since each step consumes a letter)
    return C(0, len(v))

def mul(A, B, g):
    return tuple(_or(B, A[X], g) for X in range(g))
def _or(B, mask, g):
    r = 0
    for Y in range(g):
        if mask >> Y & 1: r |= B[Y]
    return r

def main(trials, seed):
    rng = random.Random(seed)
    tested = viol = 0
    for _ in range(trials):
        g = rng.randint(2, 4)
        rules, term = gen_grammar(rng, g)
        for _ in range(4):
            n = rng.randint(3, 6)
            z = ''.join(rng.choice('ab') for _ in range(n))
            T = cyk(z, g, rules, term)
            if not T[0][n] & 1: continue
            for i in range(n + 1):
                for i2 in range(i, n + 1):
                    for j2 in range(i2, n + 1):
                        for j in range(j2, n + 1):
                            P, f, M, fp, Pp = z[:i], z[i:i2], z[i2:j2], z[j2:j], z[j:]
                            if not f and not fp: continue
                            CPS = ctx_rel(P, Pp, g, rules, term)[0]
                            a = ctx_rel(f, fp, g, rules, term)
                            gg = z[i2:] + z[:i]; hh = z[j:] + z[:j2]
                            b = ctx_rel(gg, hh, g, rules, term)
                            ab = mul(a, b, g)
                            # idempotent power
                            pw = [ab]; seen = {ab: 1}; N = None
                            cur = ab; k = 1
                            while True:
                                cur = mul(cur, ab, g); k += 1
                                if cur in seen: break
                                seen[cur] = k
                            for N in range(1, k + 1):
                                e = ab
                                for _ in range(N - 1): e = mul(e, ab, g)
                                if mul(e, e, g) == e: break
                            ea = mul(e, a, g)
                            Tm = T  # M derivability
                            for X in range(g):
                                if not CPS >> X & 1: continue
                                for Y in range(g):
                                    if not (ea[X] >> Y & 1): continue
                                    if not (Tm[i2][j2] >> Y & 1) and M: continue
                                    if not M: continue  # CNF: Y must derive a nonempty M
                                    tested += 1
                                    w = z * (2 * N + 1)
                                    if not cyk(w, g, rules, term)[0][len(w)] & 1:
                                        viol += 1; print('VIOLATION', rules, term, z, (i, i2, j2, j), X, Y, N)
    print(f'tested={tested} violations={viol}')

main(int(sys.argv[1]) if len(sys.argv) > 1 else 300, int(sys.argv[2]) if len(sys.argv) > 2 else 7)
