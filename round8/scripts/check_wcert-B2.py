"""B2 wave 11: exact weak-certificate measure for a family on one design.
Also prints C1 = max over languages and positives of the least certificate (the strong measure).
W(m) = min over maximisers z of max over i in ans(z) of (least certificate of phi(z) in L_i). (W_K) holds at m iff W(m) <= K.
Languages: exact S3 concatenations (g1, T1, g2, T2); blocks as in check_mpweak-joint-B2.py (d = 48, V window 8, CWIN).
BLOCKS='X0,X1' overrides the design.
Usage: SENS=... FAMILY='[[g1,T1,g2,T2],...]' python3 check_wcert-B2.py DESIGNS SEED MMIN MMAX"""
import random, itertools, subprocess, sys, os, json
import numpy as np
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
def mincert(pos, m):
    N = 2 ** m; words = np.arange(N); pos = np.array(pos, dtype=bool); best = np.full(N, 99)
    for S in range(N):
        keys = words & S
        tot = np.bincount(keys, minlength=N); good = np.bincount(keys, weights=pos, minlength=N)
        ok = ((tot == good) & (tot > 0))[keys]
        best = np.where(ok, np.minimum(best, bin(S).count('1')), best)
    return best
def main():
    nd, seed, mmin, mmax = map(int, sys.argv[1:5]); rng = random.Random(seed)
    exe = os.environ['SENS']; langs = json.loads(os.environ['FAMILY']); R = len(langs)
    d, vw, cw = 48, 8, 4
    cpos = [x for c0 in map(int, os.environ.get('CWIN', '20,32').split(',')) for x in range(c0, c0 + cw)]
    gg = [{(a, b): P[g[2 * int(a) + int(b)]] for a in '01' for b in '01'} for L in langs for g in (L[0], L[2])]
    cls = {}
    for v in range(2 ** vw):
        V = ''.join(str((v >> k) & 1) for k in range(vw))
        key = tuple((prod(g[(V[t], '0')] for t in range(vw)), prod(g[('0', V[t])] for t in reversed(range(vw)))) for g in gg)
        cls.setdefault(key, []).append(V)
    big = [v for v in cls.values() if len(v) >= 2]
    for j in range(nd):
        V0, V1 = rng.sample(rng.choice(big), 2); base = ['0'] * d
        for x in cpos: base[x] = rng.choice('01')
        X = [V + ''.join(base[vw:]) for V in (V0, V1)]
        if os.environ.get('BLOCKS'): X = os.environ['BLOCKS'].split(',')
        flags = []
        for (g1, T1, g2, T2) in langs:
            out = subprocess.run([exe, ''.join(map(str, g1)), str(T1), ''.join(map(str, g2)), str(T2), X[0], X[1], str(mmin), str(mmax), '1' * d, 'dump'],
                                 capture_output=True, text=True).stdout
            flags.append({int(l.split()[1]): l.split()[2] for l in out.split('\n') if l.startswith('F ')})
        row = []
        for m in range(mmin, mmax + 1):
            N = 2 ** m; pos = [[flags[i][m][z] != '0' for z in range(N)] for i in range(R)]
            cert = [mincert(pos[i], m) for i in range(R)]
            size = [sum(pos[i][z] for i in range(R)) for z in range(N)]; top = max(size)
            W = min(max([int(cert[i][z]) for i in range(R) if pos[i][z]] or [0]) for z in range(N) if size[z] == top)
            C1 = max([int(cert[i][z]) for i in range(R) for z in range(N) if pos[i][z]] or [-1])
            row.append(f'm={m}:W={W},C1={C1}')
        print('design', j, ' '.join(row), flush=True)
main()
