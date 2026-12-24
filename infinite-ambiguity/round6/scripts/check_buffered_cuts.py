"""Finite buffer rotation and ordered-cut examples."""
from itertools import product


def rotations():
    total = 0
    for a,b in product(range(7),repeat=2):
        if not (a+b):
            continue
        L,R = 'ABCDEF'[:a],'123456'[:b]
        w = 'z'+L*4+'h'+R[::-1]*4+'w'
        for du,dv in product(range(a+1),range(b+1)):
            u,v = L[:du],R[:dv]
            X,Y = L[du:]+u,R[dv:]+v
            first,last = 1+2*a,1+2*b
            x = (w[first+du:]+w[:first+du])*a
            y = (w[::-1][last+dv:]+w[::-1][:last+dv])*b
            assert x.startswith(X) and x.endswith(X)
            assert y.startswith(Y) and y.endswith(Y)
            for k in (1,2,7):
                left = (u+x*k)[:len(x)*k]
                right = (v+y*k)[:len(y)*k]
                assert u+x*k==left+u and v+y*k==right+v
                assert w[:first]+left+w[first:-last]+right[::-1]+w[-last:]==w*(1+(a+b)*k)
                total += 1
    return total


def intervals():
    total = 0
    for B in range(6):
        for l in range(4*B+2):
            r = 4*B+1-l
            for i,j,k,h in product(range(-B,B+1),repeat=4):
                outer = (i,l+2*B+2+r+j)
                inner = (l+k,l+2*B+2+h)
                assert max(outer[0],inner[0])<min(outer[1],inner[1])
                assert outer[1]-outer[0]>inner[1]-inner[0]
                total += 1
    return total


if __name__ == "__main__":
    print(rotations(),"buffered insertions")
    print(intervals(),"checkpoint comparisons")
