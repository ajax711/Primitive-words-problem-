"""Noncrossing mismatch search. python-sat 1.9.dev27. See reports/rainbow.md."""
from itertools import combinations
from functools import lru_cache
import sys


def primes(n):
    p = 2
    while n > 1:
        if n%p == 0:
            yield p
            while n%p == 0:
                n //= p
        p += 1


def solve(n, binary):
    from pysat.solvers import Cadical195
    ps = list(primes(n))
    ids = {}
    groups = []
    edges = [None]
    sat = Cadical195()
    for p in ps:
        group = []
        for i in range(n//p):
            for a,b in combinations(range(i,n,n//p),2):
                v = n + len(edges)
                ids[a,b] = ids[b,a] = v
                group.append(len(edges))
                edges.append((a,b))
                if binary:
                    x,y = a+1,b+1
                    for clause in [[x,y,-v],[-x,-y,-v],[x,-y,v],[-x,y,v]]:
                        sat.add_clause(clause)
        sat.add_clause([n+j for j in group])
        groups.append(group)
    # A shift by n/p generates its subgroup. Rotate a mismatch to zero.
    sat.add_clause([n+1])
    if binary:
        sat.add_clause([1])

    @lru_cache(maxsize=20000)
    def compatible(j):
        a,b = edges[j]
        return sum(1<<k for k in range(1,len(edges)) if not
                   (a<edges[k][0]<b<edges[k][1] or edges[k][0]<a<edges[k][1]<b))

    def search(g):
        if not g:
            return []
        sel = min(g,key=int.bit_count)
        if not sel: return None
        rest = g.copy()
        rest.remove(sel)
        while sel:
            bit = sel & -sel
            sel -= bit
            j = bit.bit_length()-1
            r = search([v & compatible(j) for v in rest])
            if r is not None:
                return [edges[j]] + r
        return None

    def orbit(lits):
        for d in range(n):
            for s in [1,-1]:
                sat.add_clause([sign*ids[(d+s*a)%n,(d+s*b)%n] for sign,(a,b) in lits])

    clauses = []
    while sat.solve():
        model = sat.get_model()
        g = [sum(1<<j for j in group if model[n+j-1]>0) for group in groups]
        witness = search(g)
        if witness:
            lits = [(-1,e) for e in witness]
        else:
            # The edges labelled equal generate components. Require each
            # unequal edge to have endpoints in distinct components.
            adj = [[] for _ in range(n)]
            for j,(a,b) in enumerate(edges[1:],1):
                if model[n+j-1]<0:
                    adj[a].append(b)
                    adj[b].append(a)
            labels = [-1]*n
            lits = None
            for i in range(n):
                if labels[i] < 0:
                    q = [i]
                    prev = {i:None}
                    for v in q:
                        labels[v] = i
                        for z in adj[v]:
                            if z not in prev:
                                prev[z] = v
                                q.append(z)
            for j,(a,b) in enumerate(edges[1:],1):
                if model[n+j-1]>0 and labels[a]==labels[b]:
                    q = [a]
                    prev = {a:None}
                    for v in q:
                        if v==b: break
                        for z in adj[v]:
                            if z not in prev:
                                prev[z]=v
                                q.append(z)
                    lits=[(-1,(a,b))]
                    while b!=a:
                        lits.append((1,(b,prev[b])))
                        b=prev[b]
                    break
            if lits is None:
                if binary: labels=[int(x>0) for x in model[:n]]
                print(n, binary, 'counterexample', labels, flush=True)
                return
        clauses.append(lits)
        orbit(lits)
    print(n, 'binary' if binary else 'any', 'UNSAT', len(clauses),len(edges)-1,flush=True)
    sat.delete()


if __name__ == '__main__':
    for n in sys.argv[2:]:
        solve(int(n),sys.argv[1]=='binary')
