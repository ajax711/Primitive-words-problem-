"""B2 wave 9: Prop SN check. Blocks of length d with support in [0, s) (s = f d), all in one class of
(alpha, beta), where alpha(X) = prod_{t<s} g(X_t, 0) and beta(X) = prod_{t<s, descending} g(0, X_t), for several random S3
folds g at once. Claim: at every cut c whose mirrored supports avoid the supports (residue condition), the prefix
fold value F(c, x) depends only on c and the blocks meeting positions 0, c-1, and [c/2 - d, c/2 + d].
Usage: python3 check_support-class-B2.py NFOLDS D S M SAMPLES SEED"""
import sys, random, itertools
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
def main():
    nf, d, s, M, samples, seed = map(int, sys.argv[1:7]); rng = random.Random(seed)
    gs = [{(a, b): rng.choice(P) for a in '01' for b in '01'} for _ in range(nf)]
    cls = {}
    for v in range(2 ** s):
        X = ''.join(str((v >> k) & 1) for k in range(s)) + '0' * (d - s)
        key = tuple((prod(g[(X[t], '0')] for t in range(s)), prod(g[('0', X[t])] for t in reversed(range(s)))) for g in gs)
        cls.setdefault(key, []).append(X)
    Bc = max(cls.values(), key=len)[:2]
    print(f'{2 ** s} support words, {len(cls)} classes, largest class size {len(max(cls.values(), key=len))}')
    if len(Bc) < 2: return
    allw = [X for v in cls.values() for X in v]
    while True:
        Bn = rng.sample(allw, 2)
        if all(Bn[0] not in v or Bn[1] not in v for v in cls.values()): break
    for name, B in (('class', Bc), ('control (two classes)', Bn)):
        run(name, B, gs, d, s, M, samples, rng)
def run(name, B, gs, d, s, M, samples, rng):
    tables = [dict() for _ in gs]; n = 0; tests = conflicts = neutral = 0
    supp = set(range(s))
    for _ in range(samples):
        z = [rng.randrange(len(B)) for _ in range(M)]; w = ''.join(B[i] for i in z); n = len(w)
        for c in range(4 * d, n + 1):
            mir = {(c - 1 - u) % d for u in range(s)}
            if mir & supp: continue
            neutral += 1
            near = {0, (c - 1) // d} | {k for k in range(max(0, c // 2 - d) // d, min(n - 1, c // 2 + d) // d + 1)}
            key = (c, tuple((k, z[k]) for k in sorted(near)))
            for gi, g in enumerate(gs):
                val = prod(g[(w[t], w[c - 1 - t])] for t in range(c // 2))
                tests += 1
                if key in tables[gi] and tables[gi][key] != val: conflicts += 1
                tables[gi][key] = val
    print(f'{name}: neutral cuts tested: {neutral}; (fold, cut) tests {tests}; conflicts {conflicts}')
main()
