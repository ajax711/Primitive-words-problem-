#!/usr/bin/env python3
"""Agent B2, round8/reports/blockcert2-B2.md, Lemma SH check (shallow runs are one-counter runs).

Random real-time PDAs over {0,1}: stack alphabet {U, X, Y} on a bottom marker '_'. A move reads one bit, inspects the top
and either pushes one symbol, pops (not the bottom), or keeps the stack. Acceptance: final state with only the bottom left.
A run is (U,c)-shallow if every maximal excursion (time interval during which a symbol other than U lies on the stack
above the maximal prefix _U^k) reads at most c bits.
(1) Direct: search over PDA configurations, tracking the bits read inside the current excursion.
(2) Simulation: a one-counter machine (state, counter k) using PDA moves on top U/_ that push U, pop U or keep, plus macro
    moves "excursion reading v" with |v| <= c, using summaries E(q, top, v) computed separately by brute force.
Claim: (1) and (2) accept the same words. All words of length <= NMAX are compared.
Usage: python3 check_shallow-oc-B2.py TRIALS NMAX C SEED     e.g. 200 9 3 1   (~1 min)
"""
import sys, random, itertools

SYMS = ['U', 'X', 'Y']

def rand_pda(rng, nq):
    moves = {}
    for q in range(nq):
        for top in SYMS + ['_']:
            for b in '01':
                opts = []
                for _ in range(rng.randint(0, 3)):
                    kind = rng.choice(['push', 'push', 'pop', 'keep'])
                    q2 = rng.randrange(nq)
                    if kind == 'push':
                        opts.append((q2, 'push', rng.choice(SYMS)))
                    elif kind == 'pop':
                        if top != '_':
                            opts.append((q2, 'pop', None))
                    else:
                        opts.append((q2, 'keep', None))
                moves[(q, top, b)] = opts
    finals = {q for q in range(nq) if rng.random() < 0.4} or {0}
    return {'nq': nq, 'moves': moves, 'F': finals}

def step(P, q, stack, b):
    for (q2, kind, s) in P['moves'][(q, stack[-1], b)]:
        if kind == 'push':
            yield q2, stack + (s,)
        elif kind == 'pop':
            yield q2, stack[:-1]
        else:
            yield q2, stack

def exc_depth(stack):
    # length of the part above the maximal prefix _U^k
    i = 1
    while i < len(stack) and stack[i] == 'U':
        i += 1
    return len(stack) - i

def direct_accepts(P, w, c):
    cur = {(0, ('_',), 0)}
    for b in w:
        nxt = set()
        for (q, st, e) in cur:
            for q2, st2 in step(P, q, st, b):
                if exc_depth(st) > 0 or exc_depth(st2) > 0:
                    e2 = e + 1
                    if e2 > c:
                        continue
                    if exc_depth(st2) == 0:
                        e2 = 0
                else:
                    e2 = 0
                nxt.add((q2, st2, e2))
        cur = nxt
        if not cur:
            return False
    return any(q in P['F'] and st == ('_',) for (q, st, e) in cur)

def summaries(P, c):
    # E[(q, top, v)] = set of q2: from stack ..top (top in {U,_}) an excursion reading exactly v returns to the same stack
    E = {}
    for q in range(P['nq']):
        for top in ('U', '_'):
            for L in range(1, c + 1):
                for v in itertools.product('01', repeat=L):
                    cur = {(q, (top,))}
                    ok = set()
                    for t, b in enumerate(v):
                        nxt = set()
                        for (p, st) in cur:
                            for p2, st2 in step(P, p, st, b):
                                if t == 0:
                                    if len(st2) == 2 and st2[1] != 'U':
                                        nxt.add((p2, st2))
                                else:
                                    nxt.add((p2, st2))
                        # an excursion ends when the stack returns to (top,); it must not continue afterwards
                        cur = set()
                        for (p, st) in nxt:
                            if len(st) == 1:
                                if t == L - 1:
                                    ok.add(p)
                            else:
                                cur.add((p, st))
                    E[(q, top, ''.join(v))] = ok
    return E

def oc_accepts(P, w, c, E):
    n = len(w)
    # configurations (position, state, counter)
    cur = {(0, 0, 0)}
    seen = set(cur)
    stackq = list(cur)
    acc = False
    while stackq:
        (i, q, k) = stackq.pop()
        if i == n:
            if q in P['F'] and k == 0:
                acc = True
            continue
        top = 'U' if k > 0 else '_'
        new = []
        # ordinary moves at U-level (excursions only via macros)
        for (q2, kind, s) in P['moves'][(q, top, w[i])]:
            if kind == 'push' and s == 'U':
                new.append((i + 1, q2, k + 1))
            elif kind == 'pop':
                new.append((i + 1, q2, k - 1))
            elif kind == 'keep':
                new.append((i + 1, q2, k))
        for L in range(1, c + 1):
            if i + L <= n:
                for q2 in E.get((q, top, w[i:i + L]), ()):
                    new.append((i + L, q2, k))
        for cf in new:
            if cf not in seen:
                seen.add(cf)
                stackq.append(cf)
    return acc

def main():
    trials, nmax, c, seed = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    words = [''.join(t) for L in range(nmax + 1) for t in itertools.product('01', repeat=L)]
    bad = pos = tot = 0
    for _ in range(trials):
        P = rand_pda(rng, rng.randint(2, 4))
        E = summaries(P, c)
        for w in words:
            a, b = direct_accepts(P, w, c), oc_accepts(P, w, c, E)
            tot += 1
            pos += a
            if a != b:
                bad += 1
    print(f"{trials} PDAs, {tot} words, {pos} accepted by shallow runs, mismatches: {bad}")
    sys.exit(0 if bad == 0 else 1)

if __name__ == '__main__':
    main()
