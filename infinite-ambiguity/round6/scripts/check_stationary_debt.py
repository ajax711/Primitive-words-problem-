"""Finite checks for the local three-copy identities and the orbit arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm


def relations():
    count = 0
    # Two local columns, on the two overlapping pairs of a three-site context.
    # Enumerate torsion solutions on three glued copies.
    for u,v,r,s in product(range(1,4),repeat=4):
        A = F(u*r,v*s)
        # Shift the internal site as well, clearing the needed coefficient.
        L = lcm(v*s,r*v,u*s)
        for q in (4,6,9,10):
            ways = [(i,) for i in range(q)]
            for a,b in [(u,v),(r,s)]*3:
                ways = [x+(j,) for x in ways for j in range(q)
                        if (a*x[-1]+b*j)%q==0]
            for x in ways:
                assert all(L*(A.denominator*x[i+2]-A.numerator*x[i])%q==0
                           for i in range(5))
                count += 1
    return count


def progressions():
    count = 0
    for m,l,L in product(range(10,30),range(1,6),range(1,20)):
        p = 43
        assert gcd(2*L*l,p)==1
        s = 2*L*((-m*pow(2*L*l,-1,p))%p + p)
        assert s>0 and s%(2*L)==0 and (m+s*l)%p==0
        for sign in (-1,1):
            assert sign**s==1
        for drift in (-31,0,17):
            assert (s*drift)%L==0
        count += 1
    return count


if __name__ == "__main__":
    print(relations(),"three-copy torsion solutions")
    print(progressions(),"stationary progressions")
