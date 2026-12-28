#!/usr/bin/env python3
"""Agent B, round 8, wave 4: the adjacent-chord certificate C_adj as one explicit uniform CFG G_CA over {a,b},
generating words of (ab*)+ (all gap counts n at once). Tests:
 T1 soundness: every word of L(G_CA) of length <= LMAX is primitive (exhaustive over all binary words).
 T2 coverage: every gap word w (in (ab*)+) of length <= LMAX certified by the gap-level C_adj predicate
    has a rotation in L(G_CA).
 T3 the family Z = alpha (gamma beta)^k alpha (beta gamma)^k (alpha,beta,gamma distinct >= 1): a rotation is in L(G_CA).
Usage: python3 check_adjacent-chords-B.py [LMAX]  (default 16; ~1-2 min)."""
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cfg import Parser

def T(*s): return tuple(s)
G = {
 'S':   [T('N0'), T('N0', 'F')],
 'F':   [T('a', 'Bs')],
 'Bs':  [T('b', 'Bs'), T()],
 'Bp':  [T('b', 'Bs')],
 # outer matched chords: a b^y [inner] a b^y
 'N0':  [T('a', 'M0'), T('Z')],
 'M0':  [T('b', 'M0', 'b'), T('N0', 'a')],
 # inner matched nest with optional centre gap
 'N1':  [T('a', 'M1'), T('C')],
 'M1':  [T('b', 'M1', 'b'), T('N1', 'a')],
 'C':   [T(), T('a', 'Bs')],
 'T1':  [T('b', 'T1', 'b'), T('N1', 'a')],          # b^y1 N1 a b^y1
 # b^e a b^e' with e != e', both >= 1
 'Neq': [T('b', 'Nq0', 'b')],
 'Nq0': [T('b', 'Nq0', 'b'), T('Bp', 'a'), T('a', 'Bp')],
 # the two consecutive mismatched chords (outer chord 2, inner chord 1); four excess placements
 'Z':   [T('a', 'ZLL'), T('a', 'ZRR'), T('a', 'ZLR'), T('a', 'ZRL')],
 'ZLL': [T('b', 'ZLL', 'b'), T('Neq', 'T1', 'a')],
 'ZRR': [T('b', 'ZRR', 'b'), T('a', 'T1', 'Neq')],
 'ZLR': [T('b', 'ZLR', 'b'), T('W', 'a')],
 'W':   [T('b', 'W1', 'b')],
 'W1':  [T('b', 'W1', 'b'), T('Bp', 'a', 'T1'), T('a', 'T1', 'Bp')],
 'ZRL': [T('b', 'ZRL', 'b'), T('a', 'V')],
 'V':   [T('b', 'V1', 'b')],
 'V1':  [T('b', 'V1', 'b'), T('Bp', 'T1', 'a'), T('T1', 'a', 'Bp')],
}

def primitive(w): return (w + w).find(w, 1) == len(w)
def gaps(w):
    if not w or w[0] != 'a': return None
    return [len(s) for s in w[1:].split('a')] if True else None

def cert_CA_gap(x):
    """gap-level C_adj: some reflection i -> c - i of Z_n with exactly two mismatched chords, consecutive in the
    chord order, with unequal |differences|."""
    n = len(x)
    for c2 in range(2 * n):                 # centre h = c2/2 (half-integers allowed)
        chords = []
        # chords ordered by distance from centre h: pairs (h+t, h-t), t = 1/2, 1, 3/2, ...
        if c2 % 2 == 0:
            h = c2 // 2; ts = range(1, (n + 1) // 2 + 1)
            pairs = [((h + t) % n, (h - t) % n) for t in ts]
        else:
            h = (c2 - 1) // 2; ts = range(0, n // 2 + 1)
            pairs = [((h + 1 + t) % n, (h - t) % n) for t in ts]
        seen = set(); order = []
        for i, j in pairs:
            if i == j: break
            key = frozenset((i, j))
            if key in seen: break
            seen.add(key); order.append((i, j))
        mis = [k for k, (i, j) in enumerate(order) if x[i] != x[j]]
        if len(mis) == 2 and mis[1] - mis[0] == 1:
            (i1, j1), (i2, j2) = order[mis[0]], order[mis[1]]
            if abs(x[i1] - x[j1]) != abs(x[i2] - x[j2]): return True
    return False

def main():
    LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    P = Parser(G, 'S')
    acc = 0; unsound = 0
    for L in range(1, LMAX + 1):
        for t in itertools.product('ab', repeat=L):
            w = ''.join(t)
            if w[0] != 'a': continue
            if P.accepts(w):
                acc += 1
                if not primitive(w): unsound += 1; print('UNSOUND', w)
    print('T1: accepted %d words of length <= %d, non-primitive among them: %d' % (acc, LMAX, unsound))
    cert = 0; miss = 0
    for L in range(1, LMAX + 1):
        for t in itertools.product('ab', repeat=L - 1):
            w = 'a' + ''.join(t)
            x = gaps(w)
            if not cert_CA_gap(x): continue
            cert += 1
            assert primitive(w)
            if not any(P.accepts(w[r:] + w[:r]) for r in range(L) if w[r] == 'a'):
                miss += 1; print('MISS', w)
    print('T2: gap words <= %d certified by C_adj: %d, with no rotation in L(G_CA): %d' % (LMAX, cert, miss))
    zc = 0; zm = 0
    for k in range(1, 4):
        for al, be, ga in itertools.permutations(range(1, 5), 3):
            x = [al] + [ga, be] * k + [al] + [be, ga] * k
            w = ''.join('a' + 'b' * v for v in x)
            if abs(al - be) == abs(al - ga): continue      # alpha = midpoint: |D| equal, C_adj does not apply
            zc += 1
            if not any(P.accepts(w[r:] + w[:r]) for r in range(len(w)) if w[r] == 'a'): zm += 1; print('ZMISS', x)
    print('T3: Z family words with |alpha-beta| != |alpha-gamma| tested %d, missed %d' % (zc, zm))
    print('grammar: %d nonterminals, %d rules' % (len(G), sum(len(r) for r in G.values())))

if __name__ == '__main__':
    main()
