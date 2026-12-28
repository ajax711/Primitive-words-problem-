#!/usr/bin/env python3
"""Agent B2, blockcert2-B2.md §9, Theorem AP check (aperiodic folds are boundary-determined at every offset).
Random DFAs over the pair alphabet {0,1}^2 (complete, 3-6 states); keep those whose transition monoid is aperiodic
(x^N = x^(N+1) for all x, N = #states). Blocks: common random part C of length d - v followed by a variable part V
of v bits; B = several blocks with distinct V. For a word phi(z) and a cut c (prefix of length c), the prefix value is
the transformation of fold(prefix) = (w_0,w_{c-1})(w_1,w_{c-2})... (centre letter ignored). Claim: if c >= 6d, the value
depends only on (c, z_0, z_1, the blocks meeting [c-2d, c), the blocks meeting [c/2 - d, c/2 + d)).
Also counts kernel failures (design condition) and runs a control where blocks are fully random (no common part).
Usage: python3 check_aperiodic-fold-B2.py TRIALS d v NBLOCKS M SEED   e.g. 40 16 3 3 6 1
"""
import sys, random, itertools
def monoid(trans, nq):
    gens = [tuple(trans[(q, a)] for q in range(nq)) for a in range(4)]
    idt = tuple(range(nq)); seen = {idt}; frontier = [idt]
    while frontier:
        nxt = []
        for x in frontier:
            for gg in gens:
                y = tuple(gg[x[q]] for q in range(nq))
                if y not in seen: seen.add(y); nxt.append(y)
        frontier = nxt
        if len(seen) > 5000: return None
    return seen
def aperiodic(M, nq):
    for x in M:
        p = x
        for _ in range(nq): p = tuple(x[p[q]] for q in range(nq))   # x^(nq+1)
        p2 = tuple(x[p[q]] for q in range(nq))
        if p != p2: return False
    return True
def trf(trans, nq, w, c, lo, hi):
    x = tuple(range(nq))
    for t in range(lo, hi):
        a = 2 * int(w[t]) + int(w[c - 1 - t])
        x = tuple(trans[(x[q], a)] for q in range(nq))
    return x
def run(trans, w, c, q0=0):
    q = q0
    for t in range(c // 2):
        q = trans[(q, 2 * int(w[t]) + int(w[c - 1 - t]))]
    return q
def main():
    trials, d, v, nb, M, seed = map(int, sys.argv[1:7]); rng = random.Random(seed)
    goodconf = [0]; got = 0; conflicts = 0; ctrl_conf = 0; tested = 0
    while got < trials:
        nq = rng.randint(3, 6)
        trans = {(q, a): rng.randrange(nq) for q in range(nq) for a in range(4)}
        Mo = monoid(trans, nq)
        if Mo is None or not aperiodic(Mo, nq) or len(Mo) < 4: continue
        got += 1
        minrank = min(len(set(x)) for x in Mo)
        C = ''.join(rng.choice('01') for _ in range(d - v))
        Vs = rng.sample([''.join(t) for t in itertools.product('01', repeat=v)], nb)
        designs = {'design': [C + V for V in Vs],
                   'control': [''.join(rng.choice('01') for _ in range(d)) for _ in range(nb)]}
        for name, B in designs.items():
            table = {}
            for z in itertools.product(range(nb), repeat=M):
                w = ''.join(B[i] for i in z)
                for c in range(6 * d, len(w) + 1):
                    near = set()
                    for p in (0, d, c - 2 * d, c - d, c - 1, c // 2 - d, c // 2, c // 2 + d - 1):
                        if 0 <= p < len(w): near.add(p // d)
                    key = (c, tuple((k, z[k]) for k in sorted(near)))
                    val = run(trans, w, c)
                    if name == 'design': tested += 1
                    if key in table and table[key][0] != val:
                        good = all(len(set(trf(trans, nq, ww, c, lo, hi))) == minrank
                                   for ww in (w, table[key][1]) for (lo, hi) in ((0, d), (c // 2 - d, c // 2)))
                        if name == 'design':
                            conflicts += 1
                            if good: goodconf[0] += 1
                        else: ctrl_conf += 1
                    table[key] = (val, w)
    print(f"{trials} aperiodic automata; design: {tested} (word, cut) tests, {conflicts} conflicts ({goodconf[0]} with kernel words in both windows); control conflicts: {ctrl_conf}")
main()
