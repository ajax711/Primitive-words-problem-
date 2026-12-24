"""Finite checks for cycle-window.md."""
from functools import lru_cache
from itertools import combinations, product
from math import prod


@lru_cache(None)
def trees(i,j):
    if i+1==j:
        return (frozenset({(i,j)}),)
    return tuple(left|right|{(i,j)}
                 for k in range(i+1,j)
                 for left in trees(i,k)
                 for right in trees(k,j))


def truncated():
    count = 0
    for m in range(4,11):
        for tree in trees(0,m):
            for i,j in tree:
                if i==0 or j-i<2:
                    continue
                for d in range(1,j-i):
                    for mid in combinations(range(i+1,j),d):
                        cycle = (i,*mid,j)
                        intervals = set(zip(cycle,cycle[1:]))
                        if not intervals <= tree:
                            continue
                        above = {(x,y) for x,y in tree if i<=x<y<=j
                                 and any(x<=a<b<=y for a,b in intervals)}
                        assert len(above)==2*len(intervals)-1
                        assert all(x in cycle and y in cycle for x,y in above)
                        count += 1
    return count


def propagation():
    # Three repeated cycle links per tile with one gap inside each.
    # An interior site connects to either endpoint, or has a singleton.
    checks = 0
    for q in (7,11,13,17,19):
        for edges in product([(2,1),(1,3),(3,2),(4,5)],repeat=3):
            ratios = [-u*pow(v,-1,q)%q for u,v in edges]
            A = prod(ratios)%q
            for modes in product('LRZ',repeat=3):
                row = [1]
                for i in range(12):
                    j = i%3
                    right = row[-1]*ratios[j]%q
                    site = {'L':-2*row[-1], 'R':-3*right, 'Z':0}[modes[j]]
                    row.extend([site%q,right])
                assert all(row[i+6]==A*row[i]%q for i in range(len(row)-6))
                checks += 1
    return checks


if __name__ == "__main__":
    print(truncated(),"truncated cycle trees")
    print(propagation(),"field propagation cases")
