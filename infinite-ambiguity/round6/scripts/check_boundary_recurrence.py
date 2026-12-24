"""Finite sanity checks for boundary-recurrence.md, not a grammar audit."""
from itertools import combinations, product


def relations(p):
    def dot(a, b):
        return sum(x*y for x, y in zip(a, b)) % p

    vectors = list(product(range(p), repeat=4))
    # Enumerate row spaces by reduced row echelon bases.
    count = 0
    for rank in range(2, 5):
        for piv in combinations(range(4), rank):
            free = [(i, j) for i in range(rank) for j in range(piv[i]+1, 4)
                    if j not in piv]
            for values in product(range(p), repeat=len(free)):
                rows = [[int(j == k) for j in range(4)] for k in piv]
                for (i, j), val in zip(free, values):
                    rows[i][j] = val
                # Check all three coefficients, including in characteristic 2.
                usable = False
                for (a,b,c,d), (e,f,g,h) in combinations(rows, 2):
                    coefs = (a*f-b*e, a*h+c*f-b*g-d*e, c*h-d*g)
                    usable |= any(t % p for t in coefs)
                pairs = [(v[:2], v[2:]) for v in vectors
                         if all(dot(v, r) == 0 for r in rows)]
                left, right = ({v[i] for v in pairs} for i in (0, 1))
                assert (not usable) == (left == right and len(left) == p
                                        and len(pairs) == p*p)
                count += 1
    return count


def flanks():
    count = 0
    for a,b,c,d in product(range(-2,3), repeat=4):
        # x[i+1] = T x[i]. Use arbitrary linear combinations as labels.
        x, y = 1, 3
        states = []
        for i in range(60):
            states.append((x, y))
            x, y = a*x+b*y, c*x+d*y
        for u,v in product(range(4), repeat=2):
            if u+v == 0:
                continue
            left = [x+j*y for x,y in states for j in range(u)]
            right = [j*x-y for x,y in reversed(states) for j in range(v)]
            data = left + [7,11] + right + [13]
            for step in (u, -v):
                if step:
                    n = len(data)
                    data = [data[(i+2*step)%n] - (a+d)*data[(i+step)%n]
                            + (a*d-b*c)*data[i] for i in range(n)]
            margin = 2*(u+v)
            for start, width in ((0,len(left)), (len(left)+2,len(right))):
                if width:
                    assert not any(data[start+margin:start+width-margin])
            count += 1
    return count


if __name__ == "__main__":
    print(sum(relations(p) for p in (2,3,5)), "relation spaces")
    print(flanks(), "two-flank cases")
