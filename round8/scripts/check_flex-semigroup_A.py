#!/usr/bin/env python3
"""Check of Lemma P (skew-A.md §5): in a strongly connected step graph with L/R labels, every X->Y walk
whose Parikh vector (x,y) lies at distance >= K from the boundary of the cycle cone can be replaced by
X->Y walks with Parikh (x+e1, y+e2) for all e in {-D,0,D}^2, when D is a multiple of the index of the
cycle lattice in Z^2 (here: D = multiple of the lattice determinant).  Near a one-sided boundary ray
(1,0) or (0,1) only the shift along that ray is claimed; it is checked too.
stdlib; usage: python3 check_flex-semigroup_A.py [graphs] [seed]; ~1 min."""
import random, sys, math
from fractions import Fraction

def scc_graph(rng, g):
    while True:
        E = [(u, rng.randrange(g), rng.choice('LR')) for u in range(g) for _ in range(rng.randint(1, 3))]
        adj = {u: [(v, c) for (uu, v, c) in E if uu == u] for u in range(g)}
        def reach(s):
            S = {s}; st = [s]
            while st:
                u = st.pop()
                for v, _ in adj[u]:
                    if v not in S: S.add(v); st.append(v)
            return S
        if all(len(reach(u)) == g for u in range(g)):
            return adj

def parikh_sets(adj, g, B):
    """P[X][Y] = set of (x,y), x,y<=B, of X->Y walks."""
    P = {}
    for X in range(g):
        seen = {(X, 0, 0)}; st = [(X, 0, 0)]
        while st:
            u, x, y = st.pop()
            for v, c in adj[u]:
                s = (v, x + (c == 'L'), y + (c == 'R'))
                if s[1] <= B and s[2] <= B and s not in seen:
                    seen.add(s); st.append(s)
        for Y in range(g):
            P[(X, Y)] = {(x, y) for (v, x, y) in seen if v == Y}
    return P

def main():
    G = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
    B = 70; K = 18
    tested = bad = 0
    for _ in range(G):
        g = rng.randint(2, 4)
        adj = scc_graph(rng, g)
        P = parikh_sets(adj, g, B)
        cyc = [v for X in range(g) for v in P[(X, X)] if v != (0, 0) and v[0] + v[1] <= 2 * g]
        slopes = [Fraction(y, x + y) for (x, y) in cyc]   # angle proxy in [0,1]
        lo, hi = min(slopes), max(slopes)
        # lattice determinant of the cycle lattice (2D case), via gcd of 2x2 minors and coordinates
        det = 0
        for i in range(len(cyc)):
            for j in range(i + 1, len(cyc)):
                det = math.gcd(det, cyc[i][0] * cyc[j][1] - cyc[i][1] * cyc[j][0])
        gx = 0
        for v in cyc: gx = math.gcd(gx, v[0]); gx = math.gcd(gx, v[1])
        if lo == hi:
            # balanced: only one-sided rays give a claim
            if lo == 0: D = gx; shifts = [(D, 0), (-D, 0)]
            elif lo == 1: D = gx; shifts = [(0, D), (0, -D)]
            else: continue
            def deep(x, y): return x + y >= K
        else:
            D = det
            shifts = [(e1, e2) for e1 in (-D, 0, D) for e2 in (-D, 0, D)]
            def deep(x, y):
                s = x + y
                if s == 0: return False
                # distance proxy: both (x,y)-K*(boundary normal) inside, use slope margins
                t = Fraction(y, s)
                return (t - lo) * s >= K and (hi - t) * s >= K
        for (X, Y), S in P.items():
            for (x, y) in S:
                if not deep(x, y) or x + D > B - 2 or y + D > B - 2:
                    continue
                for (e1, e2) in shifts:
                    tested += 1
                    if (x + e1, y + e2) not in S:
                        bad += 1
    print(f"shift tests: {tested}; failures: {bad}")

if __name__ == '__main__':
    main()
