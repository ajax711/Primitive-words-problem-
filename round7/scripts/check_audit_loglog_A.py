"""Agent A's audit of round7/reports/note-loglog-removal.md (agent D's note).
Independent sanity checks, standard library, about 20 s.
 C1. Hadamard-type bound: for joint systems built as in the note (block columns v for sigma != sigma0, columns (-v,...,-v) for sigma0,
     ||v||_1 <= K, vectors in d coordinates), every square submatrix B has |det B| <= K^j (s-1)^(d/2)  (here 2M = d).
 C2. Proximity: for random feasible systems Ax = g, x in N^N, some integer solution minimising 1.x has ||z||_inf <= ||g||_1 D + N D,
     where D is the largest absolute value of a square minor of A (the note's bound with Delta = D).
"""
import random, itertools
from fractions import Fraction as Fr

def det(A):
    A = [[Fr(x) for x in r] for r in A]; n = len(A); d = Fr(1)
    for c in range(n):
        i = next((i for i in range(c, n) if A[i][c] != 0), None)
        if i is None:
            return 0
        if i != c:
            A[c], A[i] = A[i], A[c]; d = -d
        d *= A[c][c]
        for i in range(c + 1, n):
            f = A[i][c] / A[c][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return int(d)

def pair_vector(d, K, rnd):
    """nonnegative vector with support of size 1 or 2 and l1 norm <= K (the skeleton columns are pair supported)."""
    v = [0] * d
    i = rnd.randrange(d); j = rnd.randrange(d)
    a = rnd.randint(1, K)
    v[i] += a
    if j != i and a < K:
        v[j] += rnd.randint(1, K - a)
    return v

def joint(d, s, K, r, rnd):
    Vs = [[pair_vector(d, K, rnd) for _ in range(r)] for _ in range(s)]
    cols = []
    for i in range(1, s):
        for v in Vs[i]:
            cols.append([0] * (d * (i - 1)) + v + [0] * (d * (s - 1 - i)))
    for v in Vs[0]:
        cols.append([-x for x in v] * (s - 1))
    A = [[c[i] for c in cols] for i in range(d * (s - 1))]
    return A, Vs

def all_minors(A, maxj):
    R, N = len(A), len(A[0]); out = []
    for j in range(1, min(R, N, maxj) + 1):
        for rows in itertools.combinations(range(R), j):
            for cs in itertools.combinations(range(N), j):
                out.append((j, det([[A[r][c] for c in cs] for r in rows])))
    return out

def C1(rnd, trials=150):
    worst = 0.0
    for _ in range(trials):
        d = rnd.choice([2, 4]); s = rnd.randint(2, 3); K = rnd.randint(1, 4); r = rnd.randint(1, 3)
        A, Vs = joint(d, s, K, r, rnd)
        Kreal = max(sum(v) for V in Vs for v in V)
        for j, m in all_minors(A, 4):
            bound = Kreal ** j * (s - 1) ** (d / 2)
            assert abs(m) <= bound + 1e-9, (A, j, m, bound)
            if m:
                worst = max(worst, abs(m) / bound)
    return worst

def C2(rnd, trials=150):
    checked = 0
    for _ in range(trials):
        d = 2; s = 2; K = rnd.randint(1, 3); r = rnd.randint(1, 3)
        A, _ = joint(d, s, K, r, rnd)
        R, N = len(A), len(A[0])
        x0 = [rnd.randint(0, 3) for _ in range(N)]
        g = [sum(A[i][k] * x0[k] for k in range(N)) for i in range(R)]
        D = max([abs(m) for _, m in all_minors(A, R)] + [1])
        best = None; sols = []
        top = sum(x0)
        for x in itertools.product(range(top + 1), repeat=N):
            if sum(x) > top:
                continue
            if all(sum(A[i][k] * x[k] for k in range(N)) == g[i] for i in range(R)):
                t = sum(x)
                if best is None or t < best:
                    best, sols = t, [x]
                elif t == best:
                    sols.append(x)
        bound = sum(abs(v) for v in g) * D + N * D
        assert any(max(z) <= bound for z in sols), (A, g, sols, bound)
        checked += 1
    return checked

if __name__ == "__main__":
    rnd = random.Random(2027)
    print("C1 ok: largest ratio |minor| / (K^j (s-1)^(d/2)) seen = %.3f" % C1(rnd))
    print("C2 ok: proximity bound held on %d random feasible systems" % C2(rnd))
