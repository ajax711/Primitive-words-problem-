"""Exact check of deletion in noncrossing equal-weight graphs on 4 and 6 gaps."""
from itertools import combinations


def rank(cols):
    # Fraction-free elimination.
    pivots = {}
    for c in cols:
        while any(c):
            i = next(i for i, t in enumerate(c) if t)
            if i not in pivots:
                pivots[i] = c
                break
            u = pivots[i]
            c = tuple(u[i]*a-c[i]*b for a,b in zip(c,u))
    return len(pivots)


def check(n):
    m = 2*n
    edges = list(combinations(range(m), 2)) + [(i,i) for i in range(m)]
    vectors = {e:tuple(int(i in e) for i in range(m)) for e in edges}
    w = [vectors[i,i+n] for i in range(n)]
    tested = bad = 0

    def visit(rest, selected):
        nonlocal tested, bad
        if len(selected) == m-1:
            cols = [vectors[e] for e in selected]
            if rank(cols) != m-1 or rank(cols+w) != m-1:
                return
            # For a fixed arc it suffices to delete every eligible column.
            for k in range(n+2):
                if any(a < k and b > k and a > 0 for a,b in selected):
                    continue
                outside = [vectors[a,b] for a,b in selected if b > k]
                if k <= n:
                    assert rank(w+outside) == m-1
                    tested += 1
                elif rank(w+outside) < m-1:
                    bad += 1
            return
        if len(rest)+len(selected) < m-1:
            return
        for pos, (a,b) in enumerate(rest):
            visit([(c,d) for c,d in rest[pos+1:] if not (a<c<b<d or c<a<d<b)],
                  selected+[(a,b)])
    visit(edges, [])
    print(m, "gaps:", tested, "valid deletions,", bad, "failures one step beyond half")
    assert tested and bad


if __name__ == '__main__':
    check(2)
    check(3)
