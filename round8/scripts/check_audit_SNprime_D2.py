"""Independent check of Prop SN' (blockcert2-B2.md §19; variant of check_audit_SN_D2.py): common random part C outside W=[0,s),
residues S = [2s-1, d-1] (disjoint from W+W); classes by (alpha_rho, beta_rho) for all rho in S. Original docstring of the SN check follows.
Independent check of Prop SN (blockcert2-B2.md §15.2) with random transformation-monoid folds (3-4 states):
blocks with support in [0,s), alpha/beta classes; for neutral cuts c ((c-1) mod d in [2s-1, d-1], c >= 4d) the fold value
must be determined by c and the blocks meeting the centre window [c//2 - d, c//2 + d]. (The block containing c-1 is not
even needed: neutrality keeps its support inside the prefix.)  Control: blocks from different classes.
Usage: python3 check_audit_SN_D2.py TRIALS SEED"""
import random, sys, itertools
def run(T, seed, d=16, s=6, m=10, fills=400):
    rng = random.Random(seed); conf = tests = cconf = 0
    for _ in range(T):
        q = rng.randint(3, 4)
        g = {(a, b): tuple(rng.randrange(q) for _ in range(q)) for a in '01' for b in '01'}
        mul = lambda x, y: tuple(y[x[i]] for i in range(q)); one = tuple(range(q))
        def prod(seq):
            r = one
            for x in seq: r = mul(r, x)
            return r
        C = ''.join(rng.choice('01') for _ in range(d))
        cls = {}
        for sup in itertools.product('01', repeat=s):
            X = ''.join(sup) + C[s:]
            key = []
            for rho in range(2 * s - 1, d):
                key.append(prod(g[(X[t], C[(rho - t) % d])] for t in range(s)))
                key.append(prod(g[(C[(rho - u) % d], X[u])] for u in range(s - 1, -1, -1)))
            cls.setdefault(tuple(key), []).append(X)
        big = sorted(cls.values(), key=len)[-1]
        others = [v for v in cls.values() if v is not big]
        for B, is_ctrl in ((big[:3], False), ([big[0], others[0][0]] if others else None, True)):
            if not B or len(B) < 2: continue
            table = {}
            for _ in range(fills):
                z = [rng.randrange(len(B)) for _ in range(m)]
                w = ''.join(B[k] for k in z)
                for c in range(4 * d, m * d + 1):
                    if not (2 * s - 1 <= (c - 1) % d <= d - 1): continue
                    F = prod(g[(w[t], w[c - 1 - t])] for t in range(c // 2))
                    lo, hi = max(0, (c // 2 - d) // d), min(m - 1, (c // 2 + d) // d)
                    key = (c, tuple(z[lo:hi + 1]))
                    if key in table and table[key] != F:
                        if is_ctrl: cconf += 1
                        else: conf += 1
                    table.setdefault(key, F)
                    if not is_ctrl: tests += 1
    print(f'neutral-cut tests={tests} conflicts={conf}; control conflicts={cconf}')
A = sys.argv[1:] + [None] * 2
run(int(A[0] or 20), int(A[1] or 1))
