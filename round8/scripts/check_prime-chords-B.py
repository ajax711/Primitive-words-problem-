#!/usr/bin/env python3
"""Agent B, round 8, wave 4: the prime-chord certificate C_r as ONE explicit uniform CFG G_R over {a,b}
(gap words, all n at once). A word of (ab*)+ is generated iff some rotation reads as a reflection nest (chords
a b^y ... a b^y, optional centre gap, optional far gap) with exactly r mismatched chords, r in RSET, and
(if r >= 2) one designated pair of mismatched chords that are consecutive in the chord order with unequal
absolute differences. Sound for r = 1 and r prime (value classes of D are unions of period orbits).
Tests: T1 soundness (all binary words <= LMAX), T2 coverage vs the predicate cert_CR of check_uniform-Fnp-B.py.
Usage: python3 check_prime-chords-B.py [LMAX] (default 14)."""
import sys, os, itertools
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from cfg import Parser

RSET = (1, 2, 3, 5, 7)

def build(RSET=RSET):
    G = {}
    T = lambda *s: tuple(s)
    G['Bs'] = [T('b', 'Bs'), T()]; G['Bp'] = [T('b', 'Bs')]
    G['C'] = [T(), T('a', 'Bs')]; G['F'] = [T('a', 'Bs')]
    G['Neq'] = [T('b', 'Nq0', 'b')]
    G['Nq0'] = [T('b', 'Nq0', 'b'), T('Bp', 'a'), T('a', 'Bp')]
    R = max(RSET)
    for k in range(R + 1):
        for f in (0, 1):
            N = 'N%d_%d' % (k, f); M = 'M%d_%d' % (k, f); X = 'X%d_%d' % (k, f)
            G[N] = [T('a', M)]
            G[M] = [T('b', M, 'b'), T(N, 'a')]
            if k == 0 and f == 0: G[N].append(T('C'))
            if k >= 1:
                inner = 'N%d_%d' % (k - 1, f)
                G[N].append(T('a', X))
                G[X] = [T('b', X, 'b'), T('Bp', inner, 'a'), T(inner, 'a', 'Bp')]
            if k >= 2 and f == 1:
                inner = 'N%d_0' % (k - 2); t1 = 'T1_%d' % (k - 2)
                G[t1] = [T('b', t1, 'b'), T(inner, 'a')]
                z = 'Z%d' % k
                G[N].append(T('a', z + 'LL')); G[N].append(T('a', z + 'RR'))
                G[N].append(T('a', z + 'LR')); G[N].append(T('a', z + 'RL'))
                G[z + 'LL'] = [T('b', z + 'LL', 'b'), T('Neq', t1, 'a')]
                G[z + 'RR'] = [T('b', z + 'RR', 'b'), T('a', t1, 'Neq')]
                G[z + 'LR'] = [T('b', z + 'LR', 'b'), T(z + 'W', 'a')]
                G[z + 'W'] = [T('b', z + 'W1', 'b')]
                G[z + 'W1'] = [T('b', z + 'W1', 'b'), T('Bp', 'a', t1), T('a', t1, 'Bp')]
                G[z + 'RL'] = [T('b', z + 'RL', 'b'), T('a', z + 'V')]
                G[z + 'V'] = [T('b', z + 'V1', 'b')]
                G[z + 'V1'] = [T('b', z + 'V1', 'b'), T('Bp', t1, 'a'), T(t1, 'a', 'Bp')]
    tops = []
    for r in RSET:
        top = 'N%d_%d' % (r, 0 if r == 1 else 1)
        tops += [T(top), T(top, 'F')]
    G['S'] = tops
    return G

def main():
    LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    G = build(); P = Parser(G, 'S')
    import importlib.util
    spec = importlib.util.spec_from_file_location('U', os.path.join(here, 'check_uniform-Fnp-B.py'))
    U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
    acc = bad = 0
    for L in range(1, LMAX + 1):
        for t in itertools.product('ab', repeat=L - 1):
            w = 'a' + ''.join(t)
            if P.accepts(w):
                acc += 1
                if not U.primitive_word(w): bad += 1; print('UNSOUND', w)
    print('T1: G_R accepts %d words of length <= %d; non-primitive: %d' % (acc, LMAX, bad))
    cert = miss = 0
    for L in range(1, LMAX + 1):
        for t in itertools.product('ab', repeat=L - 1):
            w = 'a' + ''.join(t)
            if not U.cert_CR(w, RSET): continue
            cert += 1
            if not any(P.accepts(w[r:] + w[:r]) for r in range(L) if w[r] == 'a'): miss += 1; print('MISS', w)
    print('T2: words <= %d certified by C_r (r in %s): %d; with no rotation in L(G_R): %d' % (LMAX, RSET, cert, miss))
    print('grammar: %d nonterminals, %d rules' % (len(G), sum(len(v) for v in G.values())))

if __name__ == '__main__':
    main()
