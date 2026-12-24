"""Finite tests for turning-paths.md. No third-party dependencies."""
from fractions import Fraction as F
from itertools import permutations, product


def nc(paths):
    edges = [sorted(e) for path in paths for e in zip(path,path[1:])]
    return not any(a<c<b<d for a,b in edges for c,d in edges)


def through():
    count = turns = 0
    for n in range(4,10):
        for j in range(1,n-2):
            # Ports 0,j on the left and j+1,n-1 on the right.
            inner = list(range(1,j))+list(range(j+2,n-1))
            for seq in permutations(inner):
                for i in range(len(seq)+1):
                    paths = [(0,*seq[:i],j), (j+1,*seq[i:],n-1)]
                    if nc(paths):
                        assert paths == [tuple(range(j+1)),tuple(range(j+1,n))]
                        count += 1
                    assert not nc([(0,*seq[:i],j+1),(j,*seq[i:],n-1)])
            # Left through path, right upper port visited internally.
            for seq in permutations(inner+[n-1]):
                path = (0,*seq,j)
                if nc([path]):
                    turns += 1
                    # Look at each rotated copy of the directed segment.
                    steps = [F(-(2+i%4)) for i in range(len(path)-1)]
                    A = F(1)
                    for d in steps:
                        A *= d
                    for i in range(len(steps)):
                        B = F(1)
                        for d in steps[i:]+steps[:i]:
                            B *= d
                        assert A == B and A**(n-2) != 1
    return count, turns


def taper():
    cases = 0
    for K in (2,3,7,17,100):
        rho = F(K-1,K)
        c = (1-rho)/20
        t0 = c/100
        eta = t0*c/(10*(K+1))
        for t in (t0,t0*(1+c),F(1,2)/(1+c),F(1,2)):
            for rate,err,share,lost in product((1/(1+c),1,1+c),(-eta,eta),
                                               (0,F(1,3),F(1,2),1),(0,K*eta)):
                r = min(F(1,2),max(t0,t*rate))
                remaining = 1-(1-t)*share-(1-r)*(1-share+err)+lost
                for a in (t,r):
                    assert (1-2*c)*a <= remaining <= (1+2*c)*a
                    for change in (-5*t0,0,5*t0) if t==r==F(1,2) else (0,):
                        demand = remaining+change
                        assert (1-3*c)*a <= demand <= (1+3*c)*a
                        assert demand-rho*(1+3*c)*a > 0
                        cases += 1
    return cases


if __name__ == "__main__":
    print(through(), "two-path and turning configurations")
    print(taper(), "taper checks")
