"""B2 wave 13: (MP-weak) for single exact S3 concatenations on SN'-type alphabets (random common part C on the whole
block outside W = [0,8), d = 48, one neutral residue rho outside W+W, two V's of one (alpha_rho, beta_rho) class for both
folds). Pass at m: L constant on B^m, or some positive has a witness whose cut has (c-1) mod d = rho (then both pieces
are neutral, since n = 0 mod d). Requires SENS (compiled sens_exact_B2.c).
Usage: SENS=... python3 check_mpweak-SNp-B2.py LANGS DESIGNS SEED MMIN MMAX"""
import random, itertools, subprocess, sys, os
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
def main():
    nl, nd, seed, mmin, mmax = map(int, sys.argv[1:6]); rng = random.Random(seed); exe = os.environ['SENS']
    d, v = 48, 8
    langs_ok = langs_bad = des_ok = des_tot = noclass = 0
    for tr in range(nl):
        g1 = [rng.randrange(6) for _ in range(4)]; g2 = [rng.randrange(6) for _ in range(4)]; T1, T2 = rng.randrange(6), rng.randrange(6)
        gg = [{(a, b): P[g[2 * int(a) + int(b)]] for a in '01' for b in '01'} for g in (g1, g2)]
        works = False
        for j in range(nd):
            C = ''.join(rng.choice('01') for _ in range(d)); rho = rng.randrange(2 * v - 1, d)
            cls = {}
            for x in range(2 ** v):
                V = ''.join(str((x >> k) & 1) for k in range(v)); Y = V + C[v:]
                key = tuple((prod(g[(Y[t], C[(rho - t) % d])] for t in range(v)), prod(g[(C[(rho - u) % d], Y[u])] for u in reversed(range(v)))) for g in gg)
                cls.setdefault(key, []).append(V)
            big = [c for c in cls.values() if len(c) >= 2]
            if not big: noclass += 1; continue
            V0, V1 = rng.sample(rng.choice(big), 2); X = [V0 + C[v:], V1 + C[v:]]
            NEU = ''.join('1' if r == rho else '0' for r in range(d))
            out = subprocess.run([exe, ''.join(map(str, g1)), str(T1), ''.join(map(str, g2)), str(T2), X[0], X[1], str(mmin), str(mmax), NEU],
                                 capture_output=True, text=True).stdout.strip().split('\n')
            ok = True
            for m, l in zip(range(mmin, mmax + 1), out):
                p = int(l.split()[1].split('=')[1].split('/')[0]); q = int(l.split()[-1].split('=')[1])
                if 0 < p < 2 ** m and q == 0: ok = False
            des_tot += 1; des_ok += ok; works = works or ok
        langs_ok += works; langs_bad += not works
        if not works: print('  no passing design:', g1, T1, g2, T2)
    print(f'languages with a passing design {langs_ok}/{langs_ok + langs_bad}; designs passing {des_ok}/{des_tot}; designs without a class {noclass}')
main()
