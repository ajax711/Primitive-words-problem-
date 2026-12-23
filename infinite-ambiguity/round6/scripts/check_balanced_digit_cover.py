"""Exact leading equations and detection rank for balanced-digit-cover.md."""
from fractions import Fraction
from itertools import product

R = 4096


def weights(k, bits, shifted, second):
    slots = [[k,R]] if shifted else []
    for bit in bits:
        a = (k if second else 8) * (1+bit)
        slots.append([k,a,a,R] if second else [a,a,k,R])
    if shifted:
        slots.append([k,R])
    return [b//a for s in slots for a,b in zip([1]+s,s) if b%a == 0]


def check(m, choices):
    basis = {}
    count = 0
    for k,shifted,second in product(choices,(0,1),(0,1)):
        for bits in product((0,1), repeat=m-shifted):
            w = weights(k,bits,shifted,second)
            assert len(w) == 4*m
            t = Fraction(k-1,R-1)
            z = t
            for v in reversed(w):
                z = 1-v*z
                assert 0 < z < 1
            assert z == t
            row = [1]
            for v in w:
                row.append(-v*row[-1])
            row.append(-(R-k)*row[-1])
            assert row[-2] == R**(m+shifted)
            while any(row):
                i = next(i for i,x in enumerate(row) if x)
                if i not in basis:
                    basis[i] = [Fraction(x,row[i]) for x in row]
                    break
                row = [x-row[i]*y for x,y in zip(row,basis[i])]
            count += 1
    assert len(basis) == 4*m+2
    return count


if __name__ == '__main__':
    print(sum(check(m, ks) for m in range(1,7) for ks in ((32,64),(256,512))),
          "layouts checked, all 12 ranks full")
