"""B2 wave 10: (MP-weak) for single exact concatenations E1.E2 of S3 folds, on support-class designs with a common part C.
Block = V (window [0,8), two V's of one (alpha, beta) class for both folds) + C (window [20,24)) + zeros, d = 48.
Neutral residues: complement of (R_V + R_V) u (R_V + R_C) mod d. For m = 6..9 the design satisfies (W) for L if, for
every m, either no filling is positive, or all are, or some positive filling has a witness neutral for both pieces
(then Cor. SN gives it a bounded certificate). Requires the compiled C checker (gcc -O2 -o sens_exact_B2 sens_exact_B2.c; path via env SENS or next to this script).
Optional environment variable CWIN="20,32" places common windows (length 4) at several offsets.
Usage: python3 check_mpweak-B2.py LANGS DESIGNS SEED [G1 T1 G2 T2]   (optional fixed language, e.g. 2442 3 5443 2)"""
import random, itertools, subprocess, sys, os
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
def main():
    nl, nd, seed = map(int, sys.argv[1:4]); rng = random.Random(seed)
    exe = os.environ.get('SENS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sens_exact_B2'))
    d, vw, cw = 48, 8, 4
    cws = [int(a) for a in os.environ.get('CWIN', '20').split(',')]
    cpos = [x for c0 in cws for x in range(c0, c0 + cw)]
    neutral = set(range(d)) - {(a + b) % d for a in range(vw) for b in range(vw)} - {(a + b) % d for a in range(vw) for b in cpos}
    NEU = ''.join('1' if r in neutral else '0' for r in range(d))
    summary = {'some design works': 0, 'no design works': 0, 'no class': 0}; perdesign = [0, 0]
    for tr in range(nl):
        g1 = [rng.randrange(6) for _ in range(4)]; g2 = [rng.randrange(6) for _ in range(4)]
        T1, T2 = rng.randrange(6), rng.randrange(6)
        if len(sys.argv) > 7:
            g1 = [int(ch) for ch in sys.argv[4]]; T1 = int(sys.argv[5]); g2 = [int(ch) for ch in sys.argv[6]]; T2 = int(sys.argv[7])
        gg = [{(a, b): P[g[2 * int(a) + int(b)]] for a in '01' for b in '01'} for g in (g1, g2)]
        cls = {}
        for v in range(2 ** vw):
            V = ''.join(str((v >> k) & 1) for k in range(vw))
            key = tuple((prod(g[(V[t], '0')] for t in range(vw)), prod(g[('0', V[t])] for t in reversed(range(vw)))) for g in gg)
            cls.setdefault(key, []).append(V)
        big = [v for v in cls.values() if len(v) >= 2]
        if not big: summary['no class'] += 1; continue
        works = False
        for j in range(nd):
            V0, V1 = rng.sample(rng.choice(big), 2)
            base = ['0'] * d
            for x in cpos: base[x] = rng.choice('01')
            X = [V + ''.join(base[vw:]) for V in (V0, V1)]
            out = subprocess.run([exe, ''.join(map(str, g1)), str(T1), ''.join(map(str, g2)), str(T2), X[0], X[1], '6', '9', NEU],
                                 capture_output=True, text=True).stdout.strip().split('\n')
            ok = True
            for m, l in zip(range(6, 10), out):
                p = int(l.split()[1].split('=')[1].split('/')[0]); q = int(l.split()[-1].split('=')[1])
                if 0 < p < 2 ** m and q == 0: ok = False
            perdesign[0 if ok else 1] += 1
            if ok: works = True
        summary['some design works' if works else 'no design works'] += 1
        if not works: print('  no working design:', g1, T1, g2, T2)
    print('languages:', summary, '; designs satisfying (W) for m = 6..9:', perdesign[0], 'of', sum(perdesign))
main()
