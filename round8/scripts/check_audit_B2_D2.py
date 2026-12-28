"""Independent checks for blockcert2-B2: (1) Lemma T (two blocks one bit apart: binary power iff block power, for
non-constant fillings); (2) Prop N's unary grammar G_u: S_{0,0} =>* a^l iff r | l and u^(l/r) in L(G) (CYK).
Usage: python3 check_audit_B2_D2.py SEED  (stdlib, ~1 min)"""
import itertools, random, sys
def prim(w): return (w + w).find(w, 1) == len(w)
def lemmaT():
    bad = cnt = 0
    for d in range(1, 5):
        for X in itertools.product('01', repeat=d):
            X = ''.join(X)
            for s in range(d):
                Y = X[:s] + ('1' if X[s] == '0' else '0') + X[s + 1:]
                for m in range(2, 8):
                    for z in itertools.product((X, Y), repeat=m):
                        if len(set(z)) == 1: continue
                        cnt += 1
                        zs = ''.join('x' if b == X else 'y' for b in z)
                        if (not prim(''.join(z))) != (not prim(zs)): bad += 1
    print('Lemma T cases', cnt, 'mismatches', bad)
def cyk(w, rules, term, g):
    n = len(w); T = {}
    for i in range(n): T[(i, i + 1)] = {A for A in range(g) if (A, w[i]) in term}
    for Lg in range(2, n + 1):
        for i in range(n - Lg + 1):
            j = i + Lg; S = set()
            for k in range(i + 1, j):
                for (A, B, C) in rules:
                    if B in T[(i, k)] and C in T[(k, j)]: S.add(A)
            T[(i, j)] = S
    return 0 in T[(0, n)]
def propN(seed):
    rng = random.Random(seed); bad = tests = 0
    for _ in range(150):
        g = rng.randint(2, 3)
        rules = [(rng.randrange(g), rng.randrange(g), rng.randrange(g)) for _ in range(rng.randint(2, 5))]
        term = {(A, c) for A in range(g) for c in '01' if rng.random() < 0.5}
        u = ''.join(rng.choice('01') for _ in range(rng.randint(1, 3))); r = len(u)
        LMAX = 4 * r * 3
        # unary grammar: generate lengths for A_{i,j} up to LMAX
        G = {(A, i, j): set() for A in range(g) for i in range(r) for j in range(r)}
        for (A, c) in term:
            for i in range(r):
                if u[i] == c: G[(A, i, (i + 1) % r)].add(1)
        changed = True
        while changed:
            changed = False
            for (A, B, C) in rules:
                for i in range(r):
                    for j in range(r):
                        for k in range(r):
                            for x in list(G[(B, i, j)]):
                                for y in list(G[(C, j, k)]):
                                    if x + y <= LMAX and x + y not in G[(A, i, k)]:
                                        G[(A, i, k)].add(x + y); changed = True
        for jexp in range(1, LMAX // r + 1):
            tests += 1
            if (jexp * r in G[(0, 0, 0)]) != cyk(u * jexp, rules, term, g): bad += 1
    print('Prop N unary-grammar tests', tests, 'mismatches', bad)
lemmaT(); propN(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
