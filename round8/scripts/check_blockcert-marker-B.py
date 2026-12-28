#!/usr/bin/env python3
"""Agent B, blockcert-B.md §7: can a two-block alphabet kill long mirror factors for BOTH letter involutions
(identity: palindromes; swap: u = swap(u^R)) at every offset? For block length d, search pairs {X, Y} and report the
largest mirror factor (either kind) in all cyclic words of {X,Y}^m (m = MW), and the best pair found.
Usage: python3 check_blockcert-marker-B.py D MW SAMPLES SEED   e.g. 10 6 3000 1"""
import sys, random, itertools
SW = str.maketrans('01', '10')
def maxmirror(w):
    n = len(w); ww = w + w; best = 0
    for c in range(2 * n):            # centres between letters (even) or on letters (odd), for both involutions
        for inv in (0, 1):
            if inv == 1 and c % 2 == 1: continue   # swap-mirrors have even length
            i = c // 2; j = i + (c % 2) if c % 2 else i
            if c % 2: L, R = i - 1, i + 1; length = 1
            else: L, R = i - 1, i; length = 0
            while length < n - 1 and L >= -n and R < 2 * n:
                a, b = ww[L % (2 * n)], ww[R % (2 * n)]
                ok = (a == b) if inv == 0 else (a != b)
                if not ok: break
                length += 2; L -= 1; R += 1
            best = max(best, length)
    return best
def main():
    d, MW, S, seed = map(int, sys.argv[1:5]); rng = random.Random(seed); bestpair = None; bestval = 10 ** 9
    for _ in range(S):
        X = ''.join(rng.choice('01') for _ in range(d)); Y = ''.join(rng.choice('01') for _ in range(d))
        if X == Y: continue
        val = max(maxmirror(''.join(z)) for z in itertools.product((X, Y), repeat=MW))
        if val < bestval: bestval, bestpair = val, (X, Y)
    print('d=%d, m=%d: best pair %s with longest mirror factor %d (= %.2f d) over all cyclic words of {X,Y}^%d'
          % (d, MW, bestpair, bestval, bestval / d, MW))
    X, Y = bestpair
    for m in (MW + 2, MW + 4):
        print('  same pair at m=%d: longest mirror factor %d' % (m, max(maxmirror(''.join(z)) for z in itertools.product((X, Y), repeat=m))))
if __name__ == '__main__': main()

def ratio2(w, inv):
    """longest l such that some cyclic factor x y, |x| = l, |y| = 2l, has x_i = y^R_{2i} (inv=0) or x_i != y^R_{2i} (inv=1),
    and the same with the roles reversed (y x, |y| = 2l, x_i = y_{2i})."""
    n = len(w); ww = w * 3; best = 0
    for a in range(n):
        for l in range(1, n // 3 + 1):
            x = ww[a:a + l]; yr = ww[a + l:a + 3 * l][::-1]
            if all((x[i] == yr[2 * i]) != bool(inv) for i in range(l)): best = max(best, l)
            y = ww[a:a + 2 * l]; x2 = ww[a + 2 * l:a + 3 * l][::-1]
            if all((x2[i] == y[2 * i]) != bool(inv) for i in range(l)): best = max(best, l)
    return best
if len(sys.argv) > 5:
    X, Y = sys.argv[5], sys.argv[6]
    for m in (3, 5, 7):
        print('ratio-2 mirror, pair %s %s, m=%d: longest l (identity) %d, (swap) %d' % (X, Y, m,
              max(ratio2(''.join(z), 0) for z in itertools.product((X, Y), repeat=m)),
              max(ratio2(''.join(z), 1) for z in itertools.product((X, Y), repeat=m))))
