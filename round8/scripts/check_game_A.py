#!/usr/bin/env python3
"""Round 8, agent A, wave 3: cross-length single-node label game (route A8-5), one label.
Standard library. Usage: python3 check_game_A.py {D|T|S} k   (each run < 1 min).
A family F of primitive gap vectors; one aligned window per word with a-count in [k,2k);
windows of different words may have different lengths and positions; the hybrid replaces the window
of one word by the window of another. Backtracking searches a window choice making all hybrids primitive."""
import sys, random, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_diffanchor_A import primes, primitive

def windows(n, k):
    return [(i, l) for l in range(k, 2*k) if l < n for i in range(n - l + 1)]  # linear windows [i,i+l)

def hybrid(x, W, y, V):
    i, l = W; j, m = V
    return x[:i] + y[j:j+m] + x[i+l:]

def compatible(x, W, y, V):
    return primitive(hybrid(x, W, y, V)) and primitive(hybrid(y, V, x, W))

def solve_one_label(F, k, maxw=None, seed=0):
    """backtracking: choose a window per word so that all pairs are compatible (one label)."""
    rnd = random.Random(seed)
    cand = []
    for x in F:
        ws = windows(len(x), k); rnd.shuffle(ws)
        cand.append(ws[:maxw] if maxw else ws)
    order = list(range(len(F)))
    choice = {}
    def bt(t):
        if t == len(order): return True
        a = order[t]
        for W in cand[a]:
            if all(compatible(F[a], W, F[b], choice[b]) for b in choice):
                choice[a] = W
                if bt(t + 1): return True
                del choice[a]
        return False
    ok = bt(0)
    return ok, dict(choice)

def Dvec(n, p):
    d = n // p; pa = 1
    while n % (pa * p) == 0: pa *= p
    return [int(i % d == 0) + int(i % pa == 0) for i in range(n)]

if __name__ == "__main__":
    fam = sys.argv[1]; k = int(sys.argv[2])
    if fam == 'D':
        ns = [30, 42, 60, 66, 70, 78, 84, 90, 102, 105, 110, 114, 120, 126, 130, 132]
        F = [Dvec(n, 2 if n % 2 == 0 else 3) for n in ns]
    elif fam == 'T':
        F = []
        for n in range(8, 41, 2):
            x = [1] * n; x[0] = 2; x[n // 2] = 0; F.append(x)
    elif fam == 'S':  # spike + coset, p = 3
        F = []
        for n in range(12, 61, 6):
            x = [1] * n
            for t in range(1, 3): x[t * n // 3] = 0
            x[0] = 2; F.append(x)
    F = [x for x in F if primitive(x)]
    print(len(F), "words; scale k =", k)
    ok, ch = solve_one_label(F, k, maxw=60)
    print("one label suffices:" if ok else "one label: no solution found among sampled windows", ch if ok else "")
