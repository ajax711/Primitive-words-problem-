#!/usr/bin/env python3
"""Agent B, blockcert-B.md §3: minimal certificate sizes (Definition 2, block positions) for concatenations L1·L2 of
random even-linear languages, on the half-block alphabet B of Theorem EL built for (L1, L2) jointly.
For each positive z in B^m: the least |I| such that every z' agreeing with z on I is positive. Reports, per m,
the maximum and mean of this over positive z, and the number of positive z. Also NonSq as a test language.
Usage: python3 check_blockcert-concat-B.py TRIALS H MMAX NB SEED   e.g. 30 5 6 2 1"""
import sys, random, itertools
import importlib.util
spec = importlib.util.spec_from_file_location('EL', __file__.replace('check_blockcert-concat-B.py', 'check_blockcert-EL-B.py'))
EL = importlib.util.module_from_spec(spec); spec.loader.exec_module(EL)

def concat_acc(N1, N2, w):
    return any(EL.accepts(N1, w[:c]) and EL.accepts(N2, w[c:]) for c in range(len(w) + 1))

def nonsq(w):
    n = len(w); return n % 2 == 1 or w[:n // 2] != w[n // 2:]

def min_cert(B, m, member):
    words = list(itertools.product(range(len(B)), repeat=m))
    val = {z: member(''.join(B[i] for i in z)) for z in words}
    res = []
    for z in words:
        if not val[z]: continue
        best = m
        for k in range(m + 1):
            ok = False
            for I in itertools.combinations(range(m), k):
                if all(val[z2] for z2 in words if all(z2[i] == z[i] for i in I)): ok = True; break
            if ok: best = k; break
        res.append(best)
    return res, sum(val.values()), len(words)

def main():
    TR, h, MMAX, NB, seed = map(int, sys.argv[1:6]); rng = random.Random(seed)
    agg = {m: [] for m in range(2, MMAX + 1)}; aggns = {m: [] for m in range(2, MMAX + 1)}
    for tr in range(TR):
        N1 = EL.rand_nfa(rng, rng.choice([2, 3]), rng.choice([0.3, 0.5]))
        N2 = EL.rand_nfa(rng, rng.choice([2, 3]), rng.choice([0.3, 0.5]))
        H = ''.join(rng.choice('01') for _ in range(h)); cls = {}
        for T in itertools.product('01', repeat=h):
            T = ''.join(T)
            key = tuple(EL.rel_of(N, EL.zipw(a, b)) for N in (N1, N2) for (a, b) in ((H, T[::-1]), (T, H[::-1])))
            cls.setdefault(key, []).append(T)
        big = max(cls.values(), key=len)
        if len(big) < NB: continue
        B = [H + T for T in rng.sample(big, NB)]
        for m in range(2, MMAX + 1):
            r, pos, tot = min_cert(B, m, lambda w: concat_acc(N1, N2, w))
            if r and pos < tot: agg[m].append(max(r))
            if tr == 0:
                r2, _, _ = min_cert(B, m, nonsq); aggns[m] = r2
    for m in range(2, MMAX + 1):
        a = agg[m]
        print('m=%d: automata with non-trivial answers %d; max certificate per automaton: max %s, histogram %s; NonSq max cert %s'
              % (m, len(a), max(a) if a else '-', {k: a.count(k) for k in sorted(set(a))}, max(aggns[m]) if aggns[m] else '-'))

if __name__ == '__main__': main()
