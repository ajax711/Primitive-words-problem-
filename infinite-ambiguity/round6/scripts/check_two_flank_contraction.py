"""Small exact checks for the two-flank orbit construction."""
from fractions import Fraction as F
from itertools import product


def run(u,v,m,j,p):
    s = next(s for s in range(1,10000)
             if (m+s*(u+v))%p == 0 and (m+s*(u+v))//p > p*(m+u+v+4))
    t = (m+s*(u+v))//p
    intervals = [(0,s*u), (s*u+j,s*(u+v)+j)]
    ends = [b%t for a,b in intervals]
    arcs = [range(s*u,s*u+j+1),range(s*(u+v)+j,p*t+1)]
    residues = [i%t for arc in arcs for i in arc]
    assert len(set(residues)) == len(residues)
    sites = [i%t for pair in intervals for i in pair]
    assert all((i-k)%t >= 4 for i in sites for k in sites if i != k)
    assert len(set(sites)) == 4
    # last value = c + f*x + a*delta[0] + b*delta[1]
    forms = []
    histories = []
    for side,(lo,hi) in enumerate(intervals):
        c,f,a,b = F(0),F(1),F(0),F(0)
        history = []
        for i in range(lo,hi):
            d = 2+((i-lo)%(v if side else u)+side)%3
            c,f,a,b = (1-c)/d,-f/d,((i%t == ends[0])-a)/d,((i%t == ends[1])-b)/d
            history.append((c,f,a,b))
        assert abs(a)+abs(b) <= F(1,8)
        forms.append((c,f,a,b))
        histories.append(history)
    (c,f,a,b),(z,g,r,w) = forms
    det = (1-a)*(1-w)-r*b
    for x,y in product([F(0),F(1,2)],repeat=2):
        A,B = c+(f-1)*x,z+(g-1)*y
        D,E = ((1-w)*A+b*B)/det,(r*A+(1-a)*B)/det
        assert -F(1,2)<D<=F(1,2) and -F(1,2)<E<=F(1,2)
        for history,start,change in zip(histories,[x,y],[D,E]):
            for h,k,i,l in history:
                end = h+k*start+i*D+l*E
                assert 0<end<=F(3,4)
            assert end == start+change
    return 4


if __name__ == "__main__":
    print(sum(run(u,v,m,j,7) for u,v in [(1,1),(1,2),(2,1),(2,3),(3,2)]
              for m,j in [(8,4),(10,5)]),"simultaneous extensions")


def half_weight():
    # Test the entire perturbation box at its corners. Each transfer
    # and final update is affine for fixed starting contributions.
    count = 0
    K = 4
    eps = F(1,16*K)
    radius = F(1,2)+eps
    for ds in product([2,4],repeat=3):
        for x,w0,w1,w2 in product([F(0),F(1,2),F(1)], [F(0),F(1,2)],
                                 [F(0),F(1,2)], [F(0),F(1,2)]):
            start = max(0,x+w0-1)
            for D,E in product([-radius,radius],repeat=2):
                z = x
                for i in range(24):
                    w = {0:w0,1:w1,22:w2,23:w1}.get(i,0)
                    target = 1+{0:start,6:D,10:E,14:F(1,2),18:D}.get(i,0)
                    z = F(target-w-z,ds[i%3])
                    assert 0 <= z <= F(4,5)
                    if 2 <= i <= 21:
                        assert z > 0
                for h in (max(0,x/2-eps),min(F(1,2),x/2+eps)):
                    assert -radius <= z+h-x <= radius
                count += 1
    return count


if __name__ == "__main__":
    print(half_weight(),"half-weight box corners")
