"""B2 wave 11: joint (W) for families of R exact S3 concatenations on one support-class design.
d = 96, V window [0,16) (two V's in one (alpha, beta) class for all 2R folds), common windows of length 4 at CWIN
(default 40,64). (W) at m holds if some filling z maximising |ans(z)| has, for each language in ans(z), either a
witness neutral for both pieces (bounded certificate, Cor. SN) or the language is positive on every filling.
Environment: D, VW (defaults 96, 16); SHARE=1 makes all R languages share (g1, g2) with independent targets
(then the class is only over 2 folds, so small d works and the non-constant regime is reachable);
FAMILY='[[g1,T1,g2,T2],...]' (JSON) fixes the family.
Usage: SENS=path/to/sens_exact_B2 python3 check_mpweak-joint-B2.py FAMILIES R DESIGNS SEED MMIN MMAX"""
import random, itertools, subprocess, sys, os
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def prod(seq):
    x = (0, 1, 2)
    for y in seq: x = mul(x, y)
    return x
def main():
    nf, R, nd, seed, mmin, mmax = map(int, sys.argv[1:7]); rng = random.Random(seed)
    exe = os.environ.get('SENS', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sens_exact_B2'))
    d, vw, cw = int(os.environ.get('D', 96)), int(os.environ.get('VW', 16)), 4
    cpos = [x for c0 in map(int, os.environ.get('CWIN', '40,64').split(',')) for x in range(c0, c0 + cw)]
    neutral = set(range(d)) - {(a + b) % d for a in range(vw) for b in range(vw)} - {(a + b) % d for a in range(vw) for b in cpos}
    NEU = ''.join('1' if r in neutral else '0' for r in range(d))
    fam_ok = fam_bad = 0; des_ok = des_tot = 0; nonconst = consts = 0
    for f in range(nf):
        langs = [([rng.randrange(6) for _ in range(4)], rng.randrange(6), [rng.randrange(6) for _ in range(4)], rng.randrange(6)) for _ in range(R)]
        if os.environ.get('FAMILY'):
            import json; langs = [tuple(L) for L in json.loads(os.environ['FAMILY'])]; R = len(langs)
        if os.environ.get('SHARE') == '1' and not os.environ.get('FAMILY'):
            langs = [(langs[0][0], L[1], langs[0][2], L[3]) for L in langs]
        gg = [{(a, b): P[g[2 * int(a) + int(b)]] for a in '01' for b in '01'} for L in langs for g in (L[0], L[2])]
        cls = {}
        for v in range(2 ** vw):
            V = ''.join(str((v >> k) & 1) for k in range(vw))
            key = tuple((prod(g[(V[t], '0')] for t in range(vw)), prod(g[('0', V[t])] for t in reversed(range(vw)))) for g in gg)
            cls.setdefault(key, []).append(V)
        big = [v for v in cls.values() if len(v) >= 2]
        if not big: print('family', f, 'no class'); continue
        works = False
        for j in range(nd):
            V0, V1 = rng.sample(rng.choice(big), 2); base = ['0'] * d
            for x in cpos: base[x] = rng.choice('01')
            X = [V + ''.join(base[vw:]) for V in (V0, V1)]
            flags = []
            for (g1, T1, g2, T2) in langs:
                out = subprocess.run([exe, ''.join(map(str, g1)), str(T1), ''.join(map(str, g2)), str(T2), X[0], X[1], str(mmin), str(mmax), NEU, 'dump'],
                                     capture_output=True, text=True).stdout
                flags.append({int(l.split()[1]): l.split()[2] for l in out.split('\n') if l.startswith('F ')})
            ok = True
            for m in range(mmin, mmax + 1):
                N = 2 ** m; fl = [flags[i][m] for i in range(R)]
                allpos = [all(ch != '0' for ch in fl[i]) for i in range(R)]
                for i in range(R):
                    if allpos[i] or all(ch == '0' for ch in fl[i]): consts += 1
                    else: nonconst += 1
                size = [sum(fl[i][z] != '0' for i in range(R)) for z in range(N)]; top = max(size)
                good = any(size[z] == top and all(fl[i][z] == '2' or allpos[i] or fl[i][z] == '0' for i in range(R)) for z in range(N))
                if not good: ok = False; break
            des_tot += 1; des_ok += ok; works = works or ok
        fam_ok += works; fam_bad += not works
        if not works: print('  no passing design:', langs)
    print(f'R={R}: families with a passing design {fam_ok}/{fam_ok + fam_bad}; designs passing {des_ok}/{des_tot}; (language, m) cases non-constant {nonconst}, constant {consts}')
main()
