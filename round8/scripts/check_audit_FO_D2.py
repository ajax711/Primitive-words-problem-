"""Independent check of Lemma FO (blockcert-B.md §5), prefix AND suffix cuts.
Blocks X = P V (|P| = d - v).  For each s in S* (s <= d - 2v) colour V by the monoid images of all prefixes and suffixes
of the four pair words in which V meets fixed P letters (derived in audit-blockcert-B.md addendum), plus the letters of
V at the possible fold-centre offsets.  Take the largest class (up to 3 blocks) and check that, for every m <= MMAX,
every cut position c = j*d + s (s in S*), membership of prefix phi(z)[:c] and of suffix phi(z)[c:] is the same for all
z in B^m.  Control: random blocks with the same P.  Usage: python3 check_audit_FO_D2.py TRIALS SEED (stdlib)"""
import random, sys, itertools
def run(trials, seed, d=14, v=5, MMAX=3):
    rng = random.Random(seed); bad = ctrl = nt = 0
    Sstar = [0, 1, 3, d - 2 * v]
    for _ in range(trials):
        q = rng.randint(2, 3)
        delta = {(s, x, y): frozenset(t for t in range(q) if rng.random() < 0.4) for s in range(q) for x in '01' for y in '01'}
        S0 = frozenset([0]); F = frozenset(s for s in range(q) if rng.random() < 0.5)
        Cen = {(s, c) for s in range(q) for c in '01' if rng.random() < 0.5}
        def member(w):
            cur = S0; n = len(w)
            for i in range(n // 2):
                cur = frozenset(t for s in cur for t in delta[(s, w[i], w[n - 1 - i])])
            return bool(cur & F) if n % 2 == 0 else any((s, w[n // 2]) in Cen for s in cur)
        def mu(pairs):
            rel = frozenset((s, s) for s in range(q))
            for (x, y) in pairs:
                rel = frozenset((s, u) for (s, t) in rel for u in delta[(t, x, y)])
            return rel
        P = ''.join(rng.choice('01') for _ in range(d - v))
        def colour(V):
            key = []
            for s in Sstar:
                pws = [[(V[t - (d - v)], P[s + d - 1 - t]) for t in range(d - v, d)],
                       [(P[t], V[s + v - 1 - t]) for t in range(s, s + v)],
                       [(P[s + t], V[v - 1 - t]) for t in range(v)],
                       [(V[s + t - d + v], P[d - 1 - t]) for t in range(d - v - s, d - s)]]
                for pw in pws:
                    key += [mu(pw[:k]) for k in range(len(pw) + 1)] + [mu(pw[k:]) for k in range(len(pw) + 1)]
            return tuple(key) + (V,) * 0
        cls = {}
        for V in itertools.product('01', repeat=v):
            V = ''.join(V); cls.setdefault(colour(V), []).append(V)
        big = max(cls.values(), key=len)
        def test(B):
            for m in range(1, MMAX + 1):
                words = [''.join(z) for z in itertools.product(B, repeat=m)]
                for j in range(m):
                    for s in Sstar:
                        c = j * d + s
                        if c == 0: continue
                        if len({member(w[:c]) for w in words}) > 1 or len({member(w[c:]) for w in words}) > 1: return False
            return True
        if len(big) >= 2:
            nt += 1
            if not test([P + V for V in big[:3]]): bad += 1
        allV = [''.join(t) for t in itertools.product('01', repeat=v)]
        if not test([P + V for V in rng.sample(allV, 2)]): ctrl += 1
    print(f'tested={nt} non-uniform={bad}; control (random V pairs) non-uniform={ctrl}/{trials}')
A = sys.argv[1:] + [None] * 2
run(int(A[0] or 200), int(A[1] or 1))
