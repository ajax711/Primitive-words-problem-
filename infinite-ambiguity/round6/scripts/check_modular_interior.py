"""Small ring examples for modular-interior.md."""
from itertools import product
from math import lcm


def words(mod,q,u,v,length):
    ends = {}
    for start in range(mod):
        stack = [(start,())]
        while stack:
            x,w = stack.pop()
            if len(w)==length:
                ends.setdefault((start,x),set()).add(w)
            else:
                for y in range(mod):
                    if (u*x+v*y)%mod==0:
                        stack.append((y,w+(y%q,)))
    return ends


def uniqueness():
    tests = failures = 0
    for q,b in ((2,1),(2,2),(2,3),(3,1),(3,2)):
        mod = q**b
        for u,v,length in product(range(1,5),range(1,5),range(1,6)):
            w = words(mod,q,u,v,length)
            test = w[0,0]=={(0,)*length}
            assert test == all(len(a)==1 for a in w.values())
            tests += 1
            failures += not test
    return tests, failures


def loops():
    count = 0
    # Finite graphs on three states with each edge emitting its source.
    # Require uniqueness at every length via a synchronized product walk.
    D = 3
    d = lcm(*range(1,D+1))
    for mask in range(1,1<<(D*D)):
        adj = [[j for j in range(D) if mask>>(i*D+j)&1] for i in range(D)]
        seen = set()
        todo = [(i,i,False) for i in range(D)]
        unique = True
        while todo:
            x,y,diff = todo.pop()
            if x==y and diff:
                unique = False
                break
            if (x,y,diff) in seen:
                continue
            seen.add((x,y,diff))
            todo.extend((a,b,diff or x!=y) for a in adj[x] for b in adj[y])
        if not unique:
            continue
        paths = [(i,) for i in range(D)]
        for _ in range(2*D+2*d):
            paths = [w+(j,) for w in paths for j in adj[w[-1]]]
        for w in paths:
            for i in range(D,len(w)-1-d-D):
                assert w[i]==w[i+d]
                count += 1
    return count


if __name__ == "__main__":
    print(uniqueness(),"uniqueness tests and detected failures")
    print(loops(),"interior period comparisons")
