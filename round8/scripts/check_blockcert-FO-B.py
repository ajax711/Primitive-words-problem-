#!/usr/bin/env python3
"""Agent B, blockcert-B.md §5, Lemma FO check.
Random even-linear NFA N over pair letters; blocks X = P V (|P| = d - v). Colour of V: for every s in S* and every
truncation r <= v, the transition relations of zip(V[:r], (P[s:s+v][::-1])[:r]) (phi) and zip(P[s:s+v][:r], V[::-1][:r]) (psi).
Claim (prefix part of Lemma FO): for blocks from one colour class, membership of every prefix phi(z_0..z_{j-1}) + P[:s]
(s in S*) depends only on (j, s). The script tests all z in B^j (|B| = 3) for j <= JMAX.
It also reports the same test for suffixes z_j[s:] z_{j+1}... with the cut block fixed (the lemma as sketched does NOT claim this;
it is a diagnostic for the mirrored colouring that suffixes need).
Usage: python3 check_blockcert-FO-B.py TRIALS D V JMAX SEED   e.g. 60 12 4 5 1"""
import sys, random, itertools
import importlib.util
spec = importlib.util.spec_from_file_location('EL', __file__.replace('check_blockcert-FO-B.py', 'check_blockcert-EL-B.py'))
EL = importlib.util.module_from_spec(spec); spec.loader.exec_module(EL)
def main():
    TR, d, v, JMAX, seed = map(int, sys.argv[1:6]); rng = random.Random(seed)
    badp = badsuf = tested = skipped = 0; ctrl = [0]
    for tr in range(TR):
        N = EL.rand_nfa(rng, rng.choice([2, 3, 4]), rng.choice([0.3, 0.45, 0.6]))
        P = ''.join(rng.choice('01') for _ in range(d - v))
        Sstar = sorted(set([0] + rng.sample(range(1, d - 2 * v + 1), 2)))
        cls = {}
        for V in itertools.product('01', repeat=v):
            V = ''.join(V); key = []
            for s in Sstar:
                F = P[s:s + v]
                for r in range(v + 1):
                    key.append(EL.rel_of(N, EL.zipw(V[:r], F[::-1][:r])))
                    key.append(EL.rel_of(N, EL.zipw(F[:r], V[::-1][:r])))
            cls.setdefault(tuple(key), []).append(V)
        big = max(cls.values(), key=len)
        if len(big) < 2: skipped += 1; continue
        B = [P + V for V in rng.sample(big, min(3, len(big)))]
        allV = [V for c in cls.values() for V in c]
        Bc = [P + V for V in rng.sample(allV, 3)]
        for s in Sstar:
            for j in range(1, JMAX + 1):
                if len({EL.accepts(N, ''.join(z) + P[:s]) for z in itertools.product(Bc, repeat=j)}) > 1: ctrl[0] += 1
        for s in Sstar:
            for j in range(0, JMAX + 1):
                vals = {EL.accepts(N, ''.join(z) + P[:s]) for z in itertools.product(B, repeat=j)}
                tested += 1
                if len(vals) > 1: badp += 1
                for X in B:
                    vs = {EL.accepts(N, X[s:] + ''.join(z)) for z in itertools.product(B, repeat=j)}
                    if len(vs) > 1: badsuf += 1
    print('trials %d (skipped %d); prefix tests %d, non-constant prefix tests %d; suffix diagnostic non-constant %d; '
          'control (3 random V, any colours): non-constant prefix tests %d' % (TR, skipped, tested, badp, badsuf, ctrl[0]))
if __name__ == '__main__': main()
