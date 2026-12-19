"""Rank certificates for reports/six-elimination.md. Run without -O."""
from itertools import combinations
P=211
def reduce_rows(rows):
    a={}
    for v in rows:
        v=list(v)
        for j in sorted(a):
            if v[j]:
                v=[(x-v[j]*y)%P for x,y in zip(v,a[j])]
        if any(v):
            j=next(i for i,t in enumerate(v) if t)
            m=pow(v[j],-1,P)
            a[j]=tuple(x*m%P for x in v)
    return tuple(a.values())

def tests():
    for s in range(6):
        yield 'W'+str(s),s,[(1,0,-1,-1,0,1),(0,1,1,0,-1,-1)]
    for i in range(3):
        for j in [0,2,3,5]:
            rows=[(1,-1,-1,0,0,1),(0,0,1,1,-1,-1)]
            yield f'K{i}{j}',(i+j)%6,[r[j:]+r[:j] for r in rows]

    for i in range(3):
        yield f"T{i}",i,[(1,-1,0,0,0,0),(0,1,-1,0,0,0),(0,0,0,1,-1,0),(0,0,0,0,1,-1)]
def place(s,v,z):
    return [(v[(j-s)%6]*(z if j<s else 1))%P for j in range(6)]


def verify(labels):
    modes = [z for z in range(2, P) if pow(z, 35, P) == 1]
    assert len(modes) == 34
    rows = {l: [[place(s, v, z) for v in group] for z in modes]
            for l, s, group in tests()}
    # A missing full rank at even one mode counts conservatively as possible.
    def possible(subset):
        return any(len(reduce_rows(v for l in subset for v in rows[l][j])) < 6
                   for j in range(len(modes)))
    k = (len(labels)+1)//2
    groups = [s for s in combinations(labels, k) if possible(s)]
    print(labels, 'possible subsets of size', k, groups)
    for s in groups:
        assert not possible(set(labels)-set(s))
        for extra in set(labels)-set(s):
            assert not possible((*s, extra))


if __name__ == '__main__':
    verify('W2 W5 K03 K05 K10 K12 K13 K15'.split())
    verify('W5 T0 T1'.split())
    verify('K02 K05 T1 T2'.split())


def paired_ten():
    # A sequence constant on (0,1), (2,3), ... cannot block two
    # distinct W10 phases unless it is 10-periodic.
    modes = [z for z in range(2, P) if pow(z, 21, P) == 1]
    assert len(modes) == 20
    paired = [[int(i == j)-int(i == j+1) for i in range(10)]
              for j in range(0, 10, 2)]
    def equations(s, z):
        for j in range(4):
            row = [0]*10
            row[j] = row[j+1] = 1
            row[j+5] = row[j+6] = -1
            yield [row[(i-s)%10]*(z if i<s else 1)%P for i in range(10)]
    for s,t in combinations(range(10), 2):
        for z in modes:
            rows = paired + list(equations(s,z)) + list(equations(t,z))
            assert len(reduce_rows(rows)) == 10, (s,t,z)
    print("10-block paired case: all 45 phase pairs passed in all 20 modes")


if __name__ == '__main__':
    paired_ten()
