"""Test Lemma Z' of blockcert2-B2.md §12 exactly as stated: is F(c,x) determined by (c, bits of the boundary blocks
as defined there, N_c(x))?  Boundary block: run interval [Kd+a, Kd+a+E) or its mirror under t -> c-1-t meets one of
0, floor(c/2), c-1.  N counts pairs K<K' of non-boundary active blocks whose I^L_K and I^R_K' overlap in 0<r<E.
EXTRA=1: block 0 also boundary (removed from N); EXTRA=2 (the repair): block 0's bit added to the key, N as stated.  Groups: Z_2 (e=2) and S_3 (e=6).
Usage: python3 check_audit_lemmaZp_D2.py EXTRA SEED (stdlib)"""
import sys, itertools, random
def s3_elems():
    return list(itertools.permutations(range(3)))
def s3mul(x, y): return tuple(y[x[i]] for i in range(3))
def run(extra, seed):
    rng = random.Random(seed); conflicts = 0; tested = 0; examples = []
    for G, e in (('Z2', 2), ('S3', 6)):
        for trial in range(6):
            if G == 'Z2':
                el = [0, 1]; mul = lambda x, y: x ^ y; one = 0
            else:
                el = s3_elems(); mul = s3mul; one = (0, 1, 2)
            g = {(u, v): rng.choice(el) for u in '01' for v in '01'}
            p = 1; E = p * e
            d = 4 * E if G == 'Z2' else 2 * E
            d = max(d, 4 * E)
            a = rng.randrange(1, d - E + 1)  # a > 0
            X0 = '0' * d; X1 = '0' * a + '1' * E + '0' * (d - a - E)
            m = 7 if G == 'Z2' else 6
            table = {}
            for x in itertools.product((0, 1), repeat=m):
                w = ''.join(X1 if b else X0 for b in x)
                for c in range(2 * d, m * d + 1):
                    F = one
                    for t in range(c // 2): F = mul(F, g[(w[t], w[c - 1 - t])])
                    pts = {0, c // 2, c - 1}
                    def boundary(K):
                        lo, hi = K * d + a, K * d + a + E - 1
                        mlo, mhi = c - 1 - hi, c - 1 - lo
                        return any(lo <= q <= hi or mlo <= q <= mhi for q in pts) or (extra == 1 and K == 0)
                    bnd = tuple((K, x[K]) for K in range(m) if boundary(K) or (extra == 2 and K == 0))
                    N = 0
                    nb = [K for K in range(m) if x[K] and not boundary(K)]
                    for K in nb:
                        for K2 in nb:
                            if K < K2:
                                L1 = set(range(K * d + a, K * d + a + E)); R2 = {c - 1 - t for t in range(K2 * d + a, K2 * d + a + E)}
                                r = len(L1 & R2)
                                if 0 < r < E: N += 1
                    key = (c, bnd, N % e)
                    tested += 1
                    if key in table and table[key][0] != F:
                        conflicts += 1
                        if len(examples) < 2: examples.append((G, d, a, c, x, table[key][1], N))
                    else: table.setdefault(key, (F, x))
    print(f'EXTRA={extra}: tests={tested} conflicts={conflicts}')
    for ex in examples: print('  example (group, d, a, c, x, x_other, N):', ex)
A = sys.argv[1:] + [None] * 2
run(int(A[0] or 0), int(A[1] or 1))
