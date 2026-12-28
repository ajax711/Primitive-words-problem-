#!/usr/bin/env python3
"""Agent B, blockcert-B.md, Theorem EL check.
An even-linear language is given by an NFA N over pair letters (a, b) in {0,1}^2 (start set S, final set F for even
length; centre relation C (state, letter) for odd length). w is in L iff N accepts fold(w) = (w_0,w_{n-1})(w_1,w_{n-2})...
(plus C on the centre letter when n is odd).
Half-block construction: d = 2h, common first half H, T ranges over {0,1}^h; colour T by the transition relations of
zip(H, T^R) and zip(T, H^R). A colour class gives B = {H T}. Claim: on B^m membership depends only on m.
Check: random NFAs (several sizes), brute force over all z in B'^m for a few B' subsets of the class, m <= MMAX,
membership computed directly from the word (not from the colours).
Usage: python3 check_blockcert-EL-B.py TRIALS H MMAX SEED     e.g. 40 7 4 1   (~1 min)"""
import sys, random, itertools

def rel_of(N, word):
    Q, trans = N['Q'], N['trans']
    R = frozenset((q, q) for q in range(Q))
    for c in word:
        R = frozenset((p, r) for (p, q) in R for r in trans.get((q, c), ()))
    return R

def accepts(N, w):
    n = len(w); cur = set(N['S'])
    for i in range(n // 2):
        c = (w[i], w[n - 1 - i]); cur = {r for q in cur for r in N['trans'].get((q, c), ())}
        if not cur: return False
    if n % 2 == 0: return bool(cur & N['F'])
    return any((q, w[n // 2]) in N['C'] for q in cur)

def rand_nfa(rng, Q, dens):
    trans = {}
    for q in range(Q):
        for c in itertools.product('01', repeat=2):
            trans[(q, c)] = tuple(r for r in range(Q) if rng.random() < dens)
    S = {0}; F = {q for q in range(Q) if rng.random() < 0.5}
    C = {(q, a) for q in range(Q) for a in '01' if rng.random() < 0.5}
    return {'Q': Q, 'trans': trans, 'S': S, 'F': F, 'C': C}

def zipw(U, V): return [(U[t], V[t]) for t in range(len(U))]

def main():
    TR, h, MMAX, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed); bad = tested = nonconst_control = 0; skipped = 0
    for tr in range(TR):
        N = rand_nfa(rng, rng.choice([2, 3, 4, 5, 6]), rng.choice([0.3, 0.45, 0.6]))
        H = ''.join(rng.choice('01') for _ in range(h))
        cls = {}
        for T in itertools.product('01', repeat=h):
            T = ''.join(T)
            key = (rel_of(N, zipw(H, T[::-1])), rel_of(N, zipw(T, H[::-1])))
            cls.setdefault(key, []).append(T)
        big = max(cls.values(), key=len)
        if len(big) < 2: skipped += 1; continue
        Bs = [H + T for T in rng.sample(big, min(3, len(big)))]
        for m in range(1, MMAX + 1):
            vals = {accepts(N, ''.join(z)) for z in itertools.product(Bs, repeat=m)}
            tested += 1
            if len(vals) > 1: bad += 1; print('NONCONSTANT', tr, m, Bs)
        # control: two blocks from different classes usually give non-constant membership
        keys = [k for k in cls if cls[k]]
        if len(keys) >= 2:
            Bc = [H + cls[keys[0]][0], H + cls[keys[1]][0]]
            for m in range(2, MMAX + 1):
                if len({accepts(N, ''.join(z)) for z in itertools.product(Bc, repeat=m)}) > 1: nonconst_control += 1; break
    print('trials %d (skipped %d without a 2-element class); (automaton, m) pairs tested %d; non-constant: %d; '
          'control (blocks from two different classes) non-constant in %d trials' % (TR, skipped, tested, bad, nonconst_control))

if __name__ == '__main__': main()
