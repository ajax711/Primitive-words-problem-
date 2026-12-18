"""Verify the disjoint-endpoint counterexample without a SAT solver."""
from itertools import combinations, product

word = 'ABCDCDCDCDCDCDCDDCDCDCDCDCDCDC'
n = len(word)
assert n == 30
groups = [[(i,j) for i,j in combinations(range(n),2)
           if (j-i) % (n//p) == 0 and word[i] != word[j]] for p in (2,3,5)]
assert all(groups)


def crossing(u, v):
    (a,b), (c,d) = u,v
    return a<c<b<d or c<a<d<b


laminar = [t for t in product(*groups)
           if not any(crossing(u,v) for u,v in combinations(t,2))]
assert laminar
assert all(len(set().union(*t)) < 6 for t in laminar)
print(list(map(len,groups)), len(laminar), laminar[0])
