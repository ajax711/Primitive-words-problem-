"""B2 wave 8: certificate complexity of exact concatenations L = E1.E2 of group folds on block alphabets.
E_i = {u : prod_{t<|u|/2} g_i(u_t, u_{|u|-1-t}) in T_i}, cut anywhere (|u|, |v| >= 1). For B = {X0, X1} and m blocks:
C1(m) = max over positive fillings x of the least number of block positions whose values force membership.
Bounded certificates on B means C1(m) bounded in m.
Usage: python3 check_cert-exact-B2.py MODE TRIALS MMAX D SEED [ONLY] [MMIN]   (ONLY: run just that trial index)
MODE canon: g1 = g2 = [a = b = 1] in Z_2, T = {0} (canonical family); MODE s3: random S3 data."""
import sys, random, itertools
import numpy as np
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def fold_vals(w, g, one, op):
    n = len(w); out = []
    for c in range(n + 1):
        x = one
        for t in range(c // 2): x = op(x, g[(w[t], w[c - 1 - t])])
        out.append(x)
    return out
def member(w, d1, d2):
    (g1, T1, one1, op1), (g2, T2, one2, op2) = d1, d2
    pre = fold_vals(w, g1, one1, op1); suf = fold_vals(w[::-1], g2, one2, op2)
    n = len(w)
    return any(pre[c] in T1 and suf[n - c] in T2 for c in range(1, n))
def C1(pos, m):
    words = np.arange(2 ** m); pos = np.array(pos, dtype=bool); best = np.full(2 ** m, m + 1)
    for S in range(2 ** m):
        keys = words & S
        tot = np.bincount(keys, minlength=2 ** m); good = np.bincount(keys, weights=pos, minlength=2 ** m)
        allpos = (tot == good) & (tot > 0)
        ok = allpos[keys]
        best = np.where(ok, np.minimum(best, bin(S).count('1')), best)
    return int(best[pos].max()) if pos.any() else -1, int(pos.sum())
def main():
    mode, trials, mmax, D, seed = sys.argv[1], *map(int, sys.argv[2:6]); rng = random.Random(seed)
    only = int(sys.argv[6]) if len(sys.argv) > 6 else -1
    mmin = int(sys.argv[7]) if len(sys.argv) > 7 else 2
    for tr in range(trials):
        if mode == 'canon':
            g = {(a, b): int(a == '1' and b == '1') for a in '01' for b in '01'}
            dd = (g, {0}, 0, lambda x, y: (x + y) % 2); d1 = d2 = dd
        else:
            d1 = ({(a, b): rng.choice(P) for a in '01' for b in '01'}, {rng.choice(P)}, (0, 1, 2), mul)
            d2 = ({(a, b): rng.choice(P) for a in '01' for b in '01'}, {rng.choice(P)}, (0, 1, 2), mul)
        B = [''.join(rng.choice('01') for _ in range(D)) for _ in range(2)]
        if only >= 0 and tr != only: continue
        row = []
        for m in range(mmin, mmax + 1):
            pos = [member(''.join(B[(z >> k) & 1] for k in range(m)), d1, d2) for z in range(2 ** m)]
            row.append(C1(pos, m))
        print(tr, B, [f'{c}/{p}' for c, p in row])
main()
