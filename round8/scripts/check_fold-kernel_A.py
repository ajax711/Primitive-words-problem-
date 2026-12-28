#!/usr/bin/env python3
"""A3 (Round 8), fold-kernel-A.md, Theorem F pipeline check (stdlib).
Random DFA over the fold alphabet: chord letters (x_i, x_{t-i}) in {0,1}^2 plus fixed-token letters F0, F1.
For a cyclic 0/1 token vector x and axis t, fold(x,t) = [fixed token at fp1 if any] chords outward ... [fixed token at fp2 if any].
Claim checked: if T(s) (action of the chord part of fold(w,t)) lies in the minimal ideal of the transition monoid
of the chord letters, then DFA accepts fold(w,t) iff it accepts fold(w^k, t) for k = 2N+1, N = |Q|! (any accept set).
Usage: python3 check_fold-kernel_A.py TRIALS   (~20 s for 300)."""
import random, sys, math
def fold(x, t):
    n = len(x); out = []
    if t % 2 == 0:
        c = t // 2; out.append(('F', x[c % n]))
        for j in range(1, n // 2): out.append((x[(c + j) % n], x[(c - j) % n]))
        out.append(('F', x[(c + n // 2) % n]))
    else:
        c = (t + 1) // 2
        for j in range(0, n // 2): out.append((x[(c + j) % n], x[(t - c - j) % n]))
    return out
LET = [(0, 0), (0, 1), (1, 0), (1, 1)]
def run(delta, q, seq):
    for l in seq: q = delta[q][l]
    return q
def compose(f, g): return tuple(g[f[i]] for i in range(len(f)))
def monoid_and_kernel(delta, Q):
    gens = [tuple(delta[q][l] for q in range(Q)) for l in LET]
    I = tuple(range(Q)); M = {I}; fr = [I]
    while fr:
        nf = []
        for f in fr:
            for g in gens:
                h = compose(f, g)
                if h not in M: M.add(h); nf.append(h)
        fr = nf
    r = min(len(set(f)) for f in M)          # transformation monoid: minimal ideal = elements of minimal rank
    return {f for f in M if len(set(f)) == r}
rng = random.Random(2); T = int(sys.argv[1]); inK = 0; agree = 0; bad = 0
for _ in range(T):
    Q = rng.randint(2, 5)
    delta = [{l: rng.randrange(Q) for l in LET + [('F', 0), ('F', 1)]} for _ in range(Q)]
    K = monoid_and_kernel(delta, Q); acc = set(q for q in range(Q) if rng.random() < 0.5)
    m = rng.randint(6, 14); x = [rng.randint(0, 1) for _ in range(m)]; x = x + x[::-1][1:] + [1 - x[0]]  # length 2m, not a square usually
    n = len(x); t = rng.randrange(n); fs = fold(x, t)
    chords = [l for l in fs if l[0] != 'F']
    a = tuple(run(delta, q, chords) for q in range(Q))
    if a not in K: continue
    inK += 1; N = math.factorial(Q); k = 2 * N + 1
    acc1 = run(delta, 0, fs) in acc; acck = run(delta, 0, fold(x * k, t)) in acc
    if acc1 == acck: agree += 1
    else: bad += 1
print("cases with T(s) in kernel", inK, "agree", agree, "disagree", bad)
