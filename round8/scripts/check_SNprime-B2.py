"""B2 wave 12: Prop SN' check. Blocks = C (random common part outside the window W = [0, v)) + V, V from a random
subset of {0,1}^v of density 1/8 (simulating the C-fibre of a large alphabet B0), then two V's of one class of
(alpha_rho, beta_rho) for the chosen residues rho in S (fold partners are letters of C). Claim: at cuts with
(c - 1) mod d in S, the prefix fold value depends only on c and the blocks within distance d of 0, c - 1 and c/2.
Usage: python3 check_SNprime-B2.py D V RHO SAMPLES M SEED"""
import sys, random, itertools
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
def main():
    d, v, rho, samples, M, seed = map(int, sys.argv[1:7]); rng = random.Random(seed)
    assert all((a + b) % d != rho for a in range(v) for b in range(v))
    g = {(a, b): rng.choice(P) for a in '01' for b in '01'}
    C = ''.join(rng.choice('01') for _ in range(d))
    fibre = [''.join(rng.choice('01') for _ in range(v)) for _ in range(2 ** v // 8)]
    def X(V): return V + C[v:]
    def ab(V):
        Y = X(V)
        al = prod(g[(Y[t], C[(rho - t) % d])] for t in range(v))
        be = prod(g[(C[(rho - u) % d], Y[u])] for u in reversed(range(v)))
        return (al, be)
    cls = {}
    for V in set(fibre): cls.setdefault(ab(V), []).append(V)
    big = [c for c in cls.values() if len(c) >= 2]
    print(f'fibre {len(set(fibre))} words, {len(cls)} classes, classes of size >= 2: {len(big)}')
    if not big: return
    Bc = [X(V) for V in big[0][:2]]
    other = [c[0] for c in cls.values() if c is not big[0]]
    Bn = [X(big[0][0]), X(other[0])]
    for name, B in (('class', Bc), ('control', Bn)):
        table = {}; tests = conf = 0
        for _ in range(samples):
            z = [rng.randrange(2) for _ in range(M)]; w = ''.join(B[i] for i in z); n = len(w)
            for c in range(4 * d, n + 1):
                if (c - 1) % d != rho: continue
                near = sorted({k for p0 in (0, c - 1, c // 2) for k in range(max(0, (p0 - d) // d), min(M - 1, (p0 + d) // d) + 1)})
                key = (c, tuple((k, z[k]) for k in near))
                val = prod(g[(w[t], w[c - 1 - t])] for t in range(c // 2))
                tests += 1
                if key in table and table[key] != val: conf += 1
                table[key] = val
        print(f'{name}: tests {tests}, conflicts {conf}')
main()
