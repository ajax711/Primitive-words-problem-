"""Validate the clause families of infinite-ambiguity/round6/scripts/check_full30.py on real tuples of D^30.
The script's clauses are rebuilt here verbatim but recorded per family instead of being sent to a solver.
For a real tuple z (z_0 != z_15; v = equality classes renumbered so that v_0 = 0, v_15 = 1; L, r = lcp, t = lcs):
 - 'general' and 'trans' families must hold for every tuple (necessary identities);
 - 'triple' must hold iff the disjoint-triple test fails; 'shared' iff the shared test fails;
 - 't3fail' (query 2) must hold iff test 3 fails at every u in 5Z (only for tuples with constant background);
 - 'nosingle' iff no direction has all its unequal pairs at one vertex.
Requires z3-solver (used only to build and evaluate the expressions). Usage: python3 ... N SEED"""
import sys, random, itertools
from itertools import product, combinations, permutations
import z3 as z
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import importlib.util
spec = importlib.util.spec_from_file_location('bf', __file__.rsplit('/', 1)[0] + '/check_audit_full30_D2.py')
n = 30
v = z.Ints(' '.join(f'x{i}' for i in range(n)))
pairs = [[(i, j) for i, j in combinations(range(n), 2) if (j - i) % d == 0] for d in (15, 10, 6)]
def compatible(a, b, c, d): return (a < c < b) == (a < d < b) and len({a, b, c, d}) == 4
F = {k: [] for k in ['triple', 'shared', 'general', 'trans', 'trans2', 'nosingle', 't3fail', 'bgeq']}
for xyz in product(*pairs):
    if all(compatible(*x, *y) for x, y in combinations(xyz, 2)):
        F['triple'].append(z.Or([v[i] == v[j] for i, j in xyz]))
L = [z.Int('l' + str(i)) for i in range(n)]
r = [[z.Int(f'r{min(i,j)}_{max(i,j)}') for i in range(30)] for j in range(30)]
t = [[z.Int(f't{min(i,j)}_{max(i,j)}') for i in range(30)] for j in range(30)]
cases = set()
for a, b, c in permutations(pairs):
    for (x, y), (k, l) in product(a, b):
        if len({x, y, k, l}) != 3: continue
        u = next(iter({x, y} & {k, l}))
        v1, w = next(iter({x, y} - {u})), next(iter({k, l} - {u}))
        if (v1 - u) % n < (w - u) % n: continue
        for i, j in c:
            if len({u, v1, w, i, j}) < 5: continue
            if not all(compatible(min(u, tt), max(u, tt), i, j) for tt in (v1, w)): continue
            cases.add((u, v1, w, i, j))
for u, p, q, i, j in cases:
    F['shared'].append(z.Or(v[u] == v[p], v[u] == v[q], v[i] == v[j], z.Not(r[u][p] + t[u][q] < L[u])))
for i, j in combinations(range(n), 2):
    F['general'].append(z.Implies(v[i] == v[j], L[i] == L[j]))
    for a in [r, t]:
        F['general'] += [a[i][j] >= 0, a[i][j] <= L[i], a[i][j] <= L[j], z.Implies(v[i] == v[j], a[i][j] == L[i])]
    F['general'].append(z.Implies(z.And(L[i] == L[j], v[i] != v[j]), r[i][j] + t[i][j] < L[i]))
for l in pairs:
    for i in range(30): F['nosingle'].append(z.Or([v[a] != v[b] for a, b in l if a != i and b != i]))
for i, j, k in permutations(range(30), 3):
    if not (i % 2 == j % 2 == k % 2 or i % 3 == j % 3 == k % 3 or i % 5 == j % 5 == k % 5): continue
    for a in [r, t]: F['trans'].append(z.Implies(a[i][j] < a[i][k], a[j][k] == a[i][j]))
for i, j, k in permutations([0, 5, 10, 15, 20, 25, 1], 3):
    for a in [r, t]:
        F['trans2'] += [z.Implies(a[i][j] < a[i][k], a[j][k] == a[i][j]), z.Implies(v[i] == v[j], a[i][k] == a[j][k])]
for i in range(30):
    if i % 5:
        for a in [r, t]:
            for k in range(0, 30, 5): F['bgeq'].append(a[i][k] == a[1][k])
for u in range(0, 30, 5):
    for a, b in [(10, 15), (15, 20)]:
        q, p = (u + a) % 30, (u + b) % 30
        F['t3fail'].append(z.Implies(r[u][p] + t[u][q] < L[u], z.And(r[q][1] + t[u][q] >= L[q], r[u][p] + t[p][1] >= L[p])))

bf = importlib.util.module_from_spec(spec); sys.argv_saved = sys.argv; sys.argv = ['x', '0']; spec.loader.exec_module(bf); sys.argv = sys.argv_saved

def evaluate(zt):
    cls = {}; order = [zt[0], zt[15]]
    for s in zt:
        if s not in order: order.append(s)
    idx = {s: k for k, s in enumerate(order)}
    sub = [(v[i], z.IntVal(idx[zt[i]])) for i in range(n)] + [(L[i], z.IntVal(len(zt[i]))) for i in range(n)]
    seen = set()
    for i in range(n):
        for j in range(n):
            nm = (min(i, j), max(i, j))
            if nm in seen: continue
            seen.add(nm)
            sub.append((r[i][j], z.IntVal(bf.lcp(zt[i], zt[j])))); sub.append((t[i][j], z.IntVal(bf.lcs(zt[i], zt[j]))))
    out = {}
    for k in F:
        so = z.Solver(); so.add([a == b for a, b in sub]); so.add(z.Not(z.And(F[k])))
        out[k] = (so.check() == z.unsat)
    return out

def main(N, seed):
    rng = random.Random(seed); pools = [bf.segs(5), bf.segs(6)]
    bad = {}; cnt = 0; stat = {}
    while cnt < N:
        zt = bf.gen(rng, rng.choice(pools))
        if zt[0] == zt[15]: continue
        cnt += 1
        ev = evaluate(zt)
        U = [[(i, j) for (i, j) in P if zt[i] != zt[j]] for P in bf.PAIRS]
        Lz = [len(s) for s in zt]
        tripleT = any(bf.noncross(e, f) and bf.noncross(e, g) and bf.noncross(f, g) for e in U[0] for f in U[1] for g in U[2])
        sh = bf.t2(zt, U) == 'shared' or (bf.t2(zt, U) == 'triple' and None)
        # recompute shared alone
        def shared_only():
            for A, Bd in permutations(range(3), 2):
                C = 3 - A - Bd; D = bf.DIRS
                for u in range(n):
                    for p in [(u + k * D[A]) % n for k in range(1, n // D[A])]:
                        for q in [(u + k * D[Bd]) % n for k in range(1, n // D[Bd])]:
                            if not ((q - u) % n < (p - u) % n): continue
                            if bf.lcp(zt[u], zt[p]) + bf.lcs(zt[u], zt[q]) >= Lz[u]: continue
                            for (i, j) in U[C]:
                                if len({u, p, q, i, j}) < 5: continue
                                if any(bf.inside(a, b, i) and bf.inside(a, b, j) for a, b in [(u, q), (q, p), (p, u)]): return True
            return False
        exp = {'general': True, 'trans': True, 'trans2': True, 'triple': not tripleT, 'shared': not shared_only(),
               'nosingle': all(not all(i0 in e for e in U[k]) for k in range(3) for i0 in range(n)) if all(U) else ev['nosingle']}
        bgconst = all(zt[i] == zt[1] for i in range(n) if i % 5)
        if bgconst:
            exp['bgeq'] = True
            t3f = True
            for u in range(0, 30, 5):
                for a, b in ((10, 15), (15, 20)):
                    q, p = (u + a) % n, (u + b) % n
                    if bf.lcp(zt[u], zt[p]) + bf.lcs(zt[u], zt[q]) < Lz[u] and (bf.lcp(zt[q], zt[1]) + bf.lcs(zt[u], zt[q]) < Lz[q] or bf.lcp(zt[u], zt[p]) + bf.lcs(zt[p], zt[1]) < Lz[p]): t3f = False
            exp['t3fail'] = t3f
        for k, val in exp.items():
            stat[(k, val)] = stat.get((k, val), 0) + 1
            if ev[k] != val: bad[k] = bad.get(k, 0) + 1
    print(f'tuples={N} family mismatches={bad}')
    print('instances (family, expected value):', dict(sorted(stat.items())))
A = sys.argv[1:] + [None] * 2
main(int(A[0] or 50), int(A[1] or 1))
