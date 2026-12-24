"""Finite checks for the subtree packing and signed projection steps."""
from itertools import combinations, product
from math import gcd


def packing():
    # Complete binary tree on 7 nodes. Every subset closed under paths is a subtree.
    def connected(s):
        return sum((i-1)//2 in s for i in s) == len(s)-1
    subs = [s for mask in range(1,128)
            if connected(s := {i for i in range(7) if mask>>i & 1})]
    count = 0
    for family in combinations(subs,4):
        left = list(family)
        chosen, hit = [], set()
        while left:
            pick = max(left,key=lambda s:min(s).bit_length())
            chosen.append(pick)
            hit.add(min(pick))
            left = [s for s in left if min(pick) not in s]
        assert all(hit & s for s in family)
        assert all(a.isdisjoint(b) for a,b in combinations(chosen,2))
        assert len(hit)==len(chosen)
        count += 1
    return count


def repair():
    # A repeated two-edge path with alternating row +,-,+ at the ports.
    # Each extra copy contributes residual 2 at its middle. The exterior
    # supplies an arbitrary singleton multiple w at the first port.
    count = 0
    for w,L in product(range(1,16),range(1,10)):
        period = w*L//gcd(w*L,2)
        for t in (1,2,7):
            s = t*period
            delta = 2*s//w
            assert delta%L == 0
            r = [0]*(2*s+1)
            r[0] += w*delta
            for i in range(s):
                r[2*i+1] += 2
            for i in range(2*s):
                r[i+1] -= r[i]
                r[i] = 0
            assert not any(r)
            count += 1
    return count


if __name__ == '__main__':
    print(packing(), "subtree families,", repair(), "projection repairs")
