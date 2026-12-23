"""Finite geometric and lattice checks for three-peak-splice.md."""
from itertools import combinations, product
from fractions import Fraction


def connected(edges, n):
    seen = {0}
    for _ in range(n):
        for i,j in edges:
            if i in seen or j in seen:
                seen.update((i,j))
    return len(seen) == n


def patterns(n):
    for bits in product(range(2), repeat=n):
        pos = {i+n*b for i,b in enumerate(bits)}
        choices = [(i,j) for i in range(2*n) for j in range(i+1, 2*n)
                   if (i in pos) != (j in pos) and j-i != n]
        for k in range(2*n-1, len(choices)+1):
            for edges in combinations(choices, k):
                if any(a<c<b<d for a,b in edges for c,d in edges):
                    continue
                if connected(edges,2*n):
                    yield pos,edges


def solve(columns, target):
    rows = [list(map(Fraction, row)) for row in zip(*columns, target)]
    det = 1
    for j in range(6):
        i = next(i for i in range(j,6) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        piv = rows[j][j]
        det *= piv
        rows[j] = [x/piv for x in rows[j]]
        for i in range(6):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    return abs(det), [row[-1] for row in rows]


assert not list(patterns(1)) and not list(patterns(2))
cases = list(patterns(3))
assert len(cases) == 14
count = 0
for pos, edges in cases:
    assert pos in ({0,2,4},{1,3,5})
    for tree in combinations(edges,5):
        arrows = [(i,j) if i in pos else (j,i) for i,j in tree]
        for start in pos:
            seen = {start}
            for _ in range(3):
                for i,j in arrows:
                    if (j+3)%6 in seen:
                        seen.add(i)
            assert seen == pos
        weights = [1,2,3]*2
        cols = [[weights[j] if k==i else weights[i] if k==j else 0
                 for k in range(6)] for i,j in tree]
        for x in pos:
            B = cols + [[int(k==x)*2 for k in range(6)]]
            for y in range(6):
                target = [int(y==k) for k in range(6)]
                det,coeff = solve(B,target)
                assert det.denominator == 1
                D = int(det)*7
                mult = [int(det*c)%D for c in coeff]
                assert all((sum(row[j]*mult[j] for j in range(6))-det*r)%D == 0
                           for row,r in zip(zip(*B),target))
                count += 1
print(len(cases), "signed six-peak patterns,", count, "modular corrections")

# Trees on antipodal positions, with diameter ties resolved
# by always taking the nonwrapping half. Cover the elementary open arcs.
trees = 0
for n in (2,4,6,8):
    for edges in combinations(list(combinations(range(n),2)),n-1):
        if any(a<c<b<d for a,b in edges for c,d in edges):
            continue
        if not connected(edges,n):
            continue
        covered = set()
        for a,b in edges:
            short = set(range(a,b))
            if b-a > n//2:
                short = set(range(n))-short
            covered.update(short)
            covered.update((s+n//2)%n for s in short)
        assert len(covered) == n
        trees += 1
print(trees, "noncrossing trees covered the circle")
