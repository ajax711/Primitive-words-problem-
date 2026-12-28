"""Independent check of Lemma P (skew-A.md §5) with D0 built by the stated recipe:
D0 = lcm(index of the cycle lattice (2-dim case), lcm(1..g)*g).  Random strongly connected graphs with L/R edges,
all walks X->Y with Parikh vector in a BOX x BOX box.  (a) 2-dim cone: find the least K (<= KMAX) such that every
realised v with distance >= K from both boundary rays and >= K+D from the box edge has v+eps realised for all
eps in {-D,0,D}^2.  (b) for v_R <= 3 and v_L in [K, BOX-D-1]: v +- (D,0) realised.  Reports failures (no K found).
Usage: python3 check_audit_flexP_D2.py TRIALS SEED  (stdlib)"""
import random, sys, math, itertools
from math import gcd

def lcm(a, b): return a * b // gcd(a, b)

def strongly_connected(g, edges):
    adj = {u: [v for (x, v, _) in edges if x == u] for u in range(g)}
    for s in range(g):
        seen = {s}; st = [s]
        while st:
            u = st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        if len(seen) < g: return False
    return True

def simple_cycles(g, edges):
    out = []
    def dfs(start, u, vis, vec):
        for (x, v, t) in edges:
            if x != u: continue
            nv = (vec[0] + (t == 'L'), vec[1] + (t == 'R'))
            if v == start: out.append(nv)
            elif v > start and v not in vis: dfs(start, v, vis | {v}, nv)
    for s in range(g): dfs(s, s, {s}, (0, 0))
    return out

def realised(g, edges, X, BOX):
    R = [[[False] * BOX for _ in range(BOX)] for _ in range(g)]
    R[X][0][0] = True
    for tot in range(0, 2 * BOX - 2):
        for x in range(max(0, tot - BOX + 1), min(tot, BOX - 1) + 1):
            y = tot - x
            for u in range(g):
                if not R[u][x][y]: continue
                for (a, v, t) in edges:
                    if a != u: continue
                    nx, ny = x + (t == 'L'), y + (t == 'R')
                    if nx < BOX and ny < BOX: R[v][nx][ny] = True
    return R

def main(trials, seed, BOX=90, KMAX=40, DCAP=30):
    rng = random.Random(seed)
    done = fa = fb = 0; Ks = []
    while done < trials:
        g = rng.randint(2, 4)
        edges = list({(rng.randrange(g), rng.randrange(g), rng.choice('LR')) for _ in range(rng.randint(g, 2 * g + 2))})
        if not strongly_connected(g, edges): continue
        cyc = simple_cycles(g, edges)
        D0 = lcm(math.lcm(*range(1, g + 1)) * g, 1)
        dets = [abs(a[0] * b[1] - a[1] * b[0]) for a in cyc for b in cyc]
        twod = any(dets)
        if twod:
            I = 0
            for d in dets: I = gcd(I, d)
            D0 = lcm(D0, I)
        D = D0
        if D > DCAP: continue
        done += 1
        # boundary rays: extreme angles of cycle vectors
        angs = [math.atan2(c[1], c[0]) for c in cyc]
        lo, hi = min(angs), max(angs)
        def dist_rays(x, y):
            th = math.atan2(y, x); r = math.hypot(x, y)
            if th < lo or th > hi: return -1
            return min(r * math.sin(th - lo), r * math.sin(hi - th))
        for X in range(g):
            Rx = realised(g, edges, X, BOX)
            for Y in range(g):
                Rv = Rx[Y]
                if twod and hi - lo > 1e-9:
                    bad = []
                    for x in range(BOX):
                        for y in range(BOX):
                            if not Rv[x][y]: continue
                            if x + D >= BOX or y + D >= BOX or x < D or y < D: continue
                            ok = all(Rv[x + e1][y + e2] for e1 in (-D, 0, D) for e2 in (-D, 0, D))
                            if not ok: bad.append(dist_rays(x, y) + 0 if True else 0)
                    # need K with all bad points at distance < K, and K + D <= roughly BOX/3 to be meaningful
                    K = max([b for b in bad if b >= 0] + [0])
                    if K > KMAX: fa += 1; print('(a) no K <=', KMAX, g, edges, X, Y, D, K)
                    else: Ks.append(K)
                # (b): left-only behaviour for small y
                for y in range(0, 4):
                    xs = [x for x in range(BOX) if Rv[x][y]]
                    if not xs: continue
                    # eventual D-periodicity on [BOX/2, BOX-D)
                    for x in range(BOX // 2, BOX - D):
                        if Rv[x][y] and not (Rv[x - D][y] and Rv[x + D][y]):
                            fb += 1; print('(b) fail', g, edges, X, Y, y, x, D); break
    print(f'graphs={trials} (a)-failures={fa} (b)-failures={fb} max K found={max(Ks) if Ks else None}')

A = sys.argv[1:] + [None] * 5
main(int(A[0] or 60), int(A[1] or 1), int(A[2] or 90), int(A[3] or 40), int(A[4] or 30))
