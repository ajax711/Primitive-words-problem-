"""Small arithmetic tests for digit-cover.md."""
from itertools import product


def val(x):
    return (abs(x) & -abs(x)).bit_length()-1


def represent(z,b,e,m):
    r = 1 << b
    q,v = divmod(abs(z),r**m)
    lam = 1 << e
    if not v and q % 128 == 0:
        assert q > 0
        assert abs(z) == r**m*128*(q//128)
        return
    high,low = divmod(abs(z),r**(m+1))
    digits = [(low//r**i)%r for i in range(m+1)]
    j = next(i for i,d in enumerate(digits) if d)
    delta = val(digits[j])
    assert j<m or delta<7
    beta = min({1,2}-{delta})
    alpha = min({0,1,2}-{beta,delta})
    gamma = min({5,6}-{delta})
    assert beta>=e and len({alpha,beta,gamma,delta})==4
    s = r//128*(high+1)-lam
    assert s>=1
    assert abs(z) == sum(r**i*d for i,d in enumerate(digits))+r**m*(128*(s+lam)-r)


def rows(r):
    for radix in (1024,2048):
        for shift in (0,1):
            for bits in product((8,16),repeat=r//2-shift):
                weights = [radix]*shift
                for bit in bits:
                    weights.extend((bit,radix//bit))
                weights += [radix]*shift
                ans = [1]
                for w in weights:
                    ans.append(-w*ans[-1])
                yield ans


if __name__ == '__main__':
    count = 0
    for b,e,m in product((10,11),(0,1),(1,2,4)):
        R = 2**b
        for sign, digit, j in product((-1,1),range(1,R),range(m+1)):
            for high in (0,3):
                represent(sign*(digit*R**j+high*R**(m+1)),b,e,m)
                count += 1
        for h in (1,2,5):
            represent(h*R**(m+1),b,e,m)
            count += 1
    print(count, "signed representations")
    vectors = list(rows(4))
    checked = 0
    for v in product((-1,0,1),repeat=5):
        if any(v):
            assert any(sum(x*y for x,y in zip(row,v)) for row in vectors)
            checked += 1
    print(checked, "nonzero discrepancies detected")
