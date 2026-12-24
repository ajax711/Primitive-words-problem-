"""Small exact checks for branching-contraction.md."""
from fractions import Fraction as F
from itertools import product


def boxes():
    count = 0
    for rho in [F(1,2),F(2,3),F(7,8),F(99,100)]:
        c = (1-rho)/20
        for size in range(1,5):
            for choices in product([1,1+c,1/(1+c)], repeat=size):
                loads = [rho*F(i+1,size*(size+1)//2) for i in range(size)]
                assert sum(loads)==rho
                for extremes in product([0,1],repeat=size):
                    incoming = sum(a*t*b*(1+3*c)
                                   for a,t,b in zip(loads,choices,extremes))
                    for bound in [1-3*c,1+3*c]:
                        assert 0<bound-incoming<=1+3*c
                        count += 1
    return count


def sparse_intervals():
    count = 0
    for n in range(5,14):
        m = 2*n
        for mask in range(1,1<<n):
            support = [i for i in range(m) if (mask>>(i%n))&1]
            for i,j in zip(support,support[1:]+[support[0]+m]):
                if j==i+1:
                    continue
                gap = {k%m for k in range(i+1,j)}
                opposite = {(k+n)%m for k in gap}
                assert not (gap & opposite or opposite.intersection(support))
                for b in range(1,(n+3)//4):
                    if len(opposite)>=b:
                        continue
                    bad = {(k-step)%m for k in gap for step in range(b+1)}
                    assert len(bad)<2*b
                    assert not any((k+n)%m in bad for k in bad)
                    count += 1
    return count


if __name__ == "__main__":
    print(boxes(),"branch box corners")
    print(sparse_intervals(),"sparse exceptional arcs")
