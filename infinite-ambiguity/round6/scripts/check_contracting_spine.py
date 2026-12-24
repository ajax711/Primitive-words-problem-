"""Finite exact checks for contracting-spine.md."""
from fractions import Fraction as F
from itertools import product
from math import lcm, prod


def positive():
    count = 0
    for length in range(1,5):
        for tile in product([F(2), F(5,2), F(3)], repeat=length):
            for m in (2*length+2, 2*length+4):
                p = 7
                s = next(s for s in range(1,500) if (m+s*length)%p == 0
                         and (m+s*length)//p > m+length+3)
                b = s*length
                t = (m+b)//p
                # Keep the last edge separate for the optional mixture.
                c,a,d = F(0),F(1),F(0)
                forms = []
                for i in range(b-1):
                    r = tile[i%length]
                    c,a,d = (1+F(i%t == 0,8)-c)/r,-a/r,(((b-i)%t == 0)-d)/r
                    forms.append((c,a,d))
                for x in (F(0),F(1,4),F(1,2),F(7,8),F(1)):
                    last = max(x,1/tile[-1])
                    delta = (last*(1-c-a*x)-x)/(1+last*d)
                    assert -F(1,2) < delta <= F(1,2)
                    assert all(u+v*x+w*delta > 0 for u,v,w in forms)
                    assert last*(1-c-a*x-d*delta) == x+delta > 0
                    count += 1
    return count


def windows():
    count = 0
    primes = [2,3,5,7]
    K = 9
    def val(n,p):
        a = 0
        while n%p == 0:
            n //= p
            a += 1
        return a
    for length in range(1,6):
        for tile in product([(4,2),(5,2),(6,3),(8,3),(9,4)], repeat=length):
            B = 0
            for p in primes:
                z = [val(u,p)-val(v,p) for u,v in tile]
                sums = [sum(z[i:j]) for i in range(length) for j in range(i,length+1)]
                B = max(B,min(max(sums),-min(sums)))
            L = lcm(*range(1,K+1))*prod(p**(2*B) for p in primes)
            A = prod(F(-u,v) for u,v in tile)
            for i in range(length):
                circ = tile[i:]+tile[:i]
                rows = [0]*(length+1)
                coeff = F(L*A.denominator)
                for j in reversed(range(length)):
                    u,v = circ[j]
                    coeff /= v
                    assert coeff.denominator == 1
                    rows[j] += u*coeff
                    rows[j+1] += v*coeff
                    coeff *= -u
                assert rows == [-L*A.numerator]+[0]*(length-1)+[L*A.denominator]
                count += 1
    return count


def seam():
    count = 0
    # Construct cyclic field rows using a generator with order dividing h.
    for q in (13,17,29,41,61,73,97):
        for r in range(2,q):
            for n in range(3,10):
                m = 2*n
                for length in range(1,n):
                    A = pow(r,length,q)
                    if pow(A,m,q) == 1:
                        continue
                    s = next((s for s in range(1,q) if pow(r,m+s*length,q)==1),None)
                    if s is None:
                        continue
                    for cut in range(1,m+1):
                        f = [pow(r,i,q)*(1 if i<cut else pow(A,s,q))%q
                             for i in range(m+1)]
                        assert f[0] == f[m]
                        bad = {i for i in range(m) if f[(i+length)%m] != A*f[i]%q}
                        assert bad and bad <= {(cut-j)%m for j in range(1,length+1)}
                        assert any((f[i]+f[i+n])%q for i in range(n))
                        count += 1
    return count


if __name__ == "__main__":
    print(positive(), "positive extensions")
    print(windows(), "rational windows")
    print(seam(), "modular seams")
