"""B2 wave 13 helper: print one SN-prime block pair X0,X1 (d = 48, W = [0,8), random C and residue rho) for folds G1 G2.
Usage: python3 mk_snprime_blocks-B2.py G1 G2 SEED   (e.g. 2413 5413 1); feed to check_wcert-B2.py via BLOCKS."""
import sys, random, itertools
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
g1 = [int(c) for c in sys.argv[1]]; g2 = [int(c) for c in sys.argv[2]]; rng = random.Random(int(sys.argv[3])); d, v = 48, 8
gg = [{(a, b): P[g[2 * int(a) + int(b)]] for a in '01' for b in '01'} for g in (g1, g2)]
while True:
    C = ''.join(rng.choice('01') for _ in range(d)); rho = rng.randrange(2 * v - 1, d); cls = {}
    for x in range(2 ** v):
        V = ''.join(str((x >> k) & 1) for k in range(v)); Y = V + C[v:]
        key = tuple((prod(g[(Y[t], C[(rho - t) % d])] for t in range(v)), prod(g[(C[(rho - u) % d], Y[u])] for u in reversed(range(v)))) for g in gg)
        cls.setdefault(key, []).append(V)
    big = [c for c in cls.values() if len(c) >= 2]
    if big: V0, V1 = rng.sample(rng.choice(big), 2); print(V0 + C[v:] + ',' + V1 + C[v:]); break
