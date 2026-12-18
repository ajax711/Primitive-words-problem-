"""[computational] Test the exposed witnesses against the merged cut decoder."""
from r9_bigpda_core import cuts


def multiplicity(v):
    w = ''.join('a' * a + 'b' * b for a,b in zip(v[::2], v[1::2]))
    pos = cuts(w)
    sizes = [j-i for i,j in zip(pos, pos[1:] + [len(w)+pos[0]])]
    return sizes.count(max(sizes))


for c in range(1,5):
    tested = 0
    for m in range(4,13):
        v = [3*m,m]*(c+3)
        v[1] += 1
        assert multiplicity(v) == 1
        for d in range(1,m-1):
            for i in range(len(v)):
                if i == 1:
                    continue
                for e in range(int(i != 0), m-1):
                    u = v.copy()
                    u[1] -= d
                    u[i] -= e
                    assert multiplicity(u) > c, (v,u)
                    tested += 1
    print(c, tested)
