"""Finite tests for prime-forests.md."""
from itertools import product
from math import gcd


def powers():
    count = 0
    for q in (2,3,5,7):
        for power in (1,2,3,4):
            mod = q**power
            for u,v in product(range(1,11),repeat=2):
                g = gcd(u,v)
                if (v//g)%q == 0:
                    continue
                ratio = -(u//g)*pow(v//g,-1,mod)%mod
                # Multiplication by lcm(1,...,10) clears one local
                # common factor. No further loss on concatenation.
                for x in range(mod):
                    rhs = -u*x%mod
                    f = gcd(v,mod)
                    if rhs%f:
                        continue
                    y0 = (rhs//f)*pow(v//f,-1,mod//f)%(mod//f)
                    for y in range(y0,mod,mod//f):
                        assert (2520*y-ratio*2520*x)%mod == 0
                        count += 1
    return count


def continued():
    # Two nonzero multipliers, including a possible stationary mode.
    count = 0
    for q in (3,5,7):
        for A,B in product(range(1,q),repeat=2):
            for x,y in product(range(q),repeat=2):
                z = [x,y]
                for i in range(120):
                    z.append(((A+B)*z[-1]-A*B*z[-2])%q)
                for step in (1,2,3,4):
                    for mode in range(1,q):
                        w = [(z[i+step]-mode*z[i])%q
                             for i in range(0,100,step)]
                        if not any(w[4:6]):
                            assert not any(w)
                            assert z[step*(q-1)]==z[0]
                            count += 1
    return count


def shifts():
    count = 0
    for p in (5,7,11,13,17,19):
        for l in range(1,p):
            for m in range(8*l+2,8*l+100,2):
                s = ((-m*pow(l*(p-1),-1,p))%p+p)*(p-1)
                assert (m+l*s)%p == 0 and s%(p-1)==0
                count += 1
    return count


if __name__ == "__main__":
    print(powers(),"prime-power edge equations")
    print(continued(),"subsequence continuations")
    print(shifts(),"prime-compatible lengths")
