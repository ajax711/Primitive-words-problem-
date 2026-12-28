"""Finite obstruction check. Tested with z3-solver 4.x-compatible API (5.5.0)."""
from itertools import combinations, permutations, product
import z3 as z


def separate(x, y):
    a, b = sorted(x)
    c, d = sorted(y)
    return len({a, b, c, d}) == 4 and ((a < c < b) == (a < d < b))


def check():
    n = 30
    steps = (15, 10, 6)
    indices = range(n)
    pairs = list(combinations(indices, 2))
    directions = [[(i, j) for i, j in pairs if (j-i) % d == 0] for d in steps]
    s = z.Solver()
    v = [z.Int(f'word_{i}') for i in indices]
    s.add(v[0] == 0, v[15] == 1)
    for direction in directions:
        s.add(z.Or([v[i] != v[j] for i, j in direction]))
    # No primitive column. Collect all columns of each chosen period as
    # one vector and encode equality of the three vectors exactly.
    groups = [[z.Int(f'group_{d}_{i}') for i in range(d)] for d in steps]
    for i, j in pairs:
        s.add((v[i] == v[j]) ==
              z.And([g[i % len(g)] == g[j % len(g)] for g in groups]))
    disjoint = 0
    for triple in product(*directions):
        if all(separate(x, y) for x, y in combinations(triple, 2)):
            s.add(z.Or([v[i] == v[j] for i, j in triple]))
            disjoint += 1
    # r is the longest common prefix length, symmetric by construction.
    r = [[z.Int(f'r_{min(i,j)}_{max(i,j)}') for i in indices] for j in indices]
    shared = set()
    for a, b, c in permutations(directions):
        for x, y in product(a, b):
            if len(set(x+y)) != 3:
                continue
            u, = set(x) & set(y)
            p, = set(x)-{u}
            q, = set(y)-{u}
            if (p-u) % n < (q-u) % n:
                continue
            for i, j in c:
                if separate(x, (i, j)) and separate(y, (i, j)):
                    shared.add((u, p, q, i, j))
    for u, p, q, i, j in sorted(shared):
        s.add(z.Or(v[u] == v[p], v[u] == v[q], v[i] == v[j],
                   r[u][p] > r[u][q]))
    # Only this subset of the necessary prefix identities is needed.
    for i, j, k in permutations(range(0, n, 5), 3):
        s.add(z.Implies(r[i][j] < r[i][k], r[j][k] == r[i][j]))
        s.add(z.Implies(v[i] == v[j], r[i][k] == r[j][k]))
    result = s.check()
    print("Z3", z.get_version_string(), "disjoint", disjoint,
          "shared", len(shared), "result", result)
    if result != z.unsat:
        raise RuntimeError(result)


if __name__ == '__main__':
    check()
