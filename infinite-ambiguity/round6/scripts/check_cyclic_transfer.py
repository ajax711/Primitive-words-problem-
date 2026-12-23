"""Finite graph checks of cyclic-transfer.md, independent of grammar realizability."""
from itertools import combinations


def reaches(edges, a, b):
    seen = {a}
    for _ in edges:
        for i,j in edges:
            if i in seen:
                seen.add(j)
    return b in seen


def check(n, seams, pos, pairs):
    assert set(pos) | {(i+n)%(2*n) for i in pos} == set(range(2*n))
    assert all(not (a<c<b<d) for a,b in pairs for c,d in pairs)
    both = pairs + [(b,a) for a,b in pairs]
    assert all(reaches(both,0,i) for i in range(2*n))
    arrows = []
    for a,b in pairs:
        assert (a in pos) != (b in pos)
        if b in pos:
            a,b = b,a
        arrows.append(((b+n)%(2*n),a))
    assert all(reaches(arrows,i,j) for i in pos for j in pos)
    flags = []
    for i,j in zip(seams,seams[1:]+[2*n]):
        out = [e for (a,b),e in zip(pairs,arrows)
               if not (i<=a<b<=j or (j==2*n and a==0 and b>=i))]
        flags.append((reaches(out,i,j%(2*n)), reaches(out,j%(2*n),i)))
    return flags


cycle = [(i,i+1) for i in range(5)]+[(0,5)]
for size in (5,6):
    for pairs in combinations(cycle,size):
        flags = check(3,[0,2,4],[0,2,4],list(pairs))
        assert any(all(direction) for direction in zip(*flags))
flags = check(4,[0,2,5],[0,2,3,5],[(1,2),(5,7),(0,1),(0,7),(4,5),(3,4),(5,6)])
assert flags[0] == (False,False)
print("7 six-vertex patterns passed. Eight-vertex outside reachability:", flags)
