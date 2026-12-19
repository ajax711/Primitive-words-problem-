"""Finite case split on two neighboring layers, using equality propagation."""
from itertools import permutations, combinations

def ok(e,f):
    a,b=e
    c,d=f
    return len({a,b,c,d})==4 and not(a<c<b<d or c<a<d<b)

def check(p,r):
    n=2*p*r
    A=[(a,b) for a,b in combinations(range(0,n,2),2) if (b-a)%(2*r)==0]
    B=[(a,b) for a,b in combinations(range(n),2) if (b-a)%(2*p)==0]
    def twin(e):return (e[0]+1,e[1]+1)
    def good(e,f):return ok(e,f) or ok(twin(e),f)
    E=(0,2*r)
    for i in range(n):
        F=tuple(sorted((i,(i+2*p)%n)))
        v=list(range(n))
        def same(e):return v[e[0]]==v[e[1]]
        def merge(e):
            x,y=map(v.__getitem__,e)
            if x!=y:v[:]=[x if t==y else t for t in v]
        for e in A:
            if good(e,F):merge(e);merge(twin(e))
        for f in B:
            if good(E,f):merge(f)
        old=[]
        while old!=v:
            old=v.copy()
            def diff(g):return any({v[g[0]],v[g[1]]}=={v[h[0]],v[h[1]]} for h in (E,twin(E),F))
            for e in A:
                if diff(e) or diff(twin(e)):
                    for f in B:
                        if good(e,f):merge(f)
            for f in B:
                if diff(f):
                    for e in A:
                        if good(e,f):merge(e);merge(twin(e))
            for e in A:
                if same(e) or same(twin(e)):merge(e);merge(twin(e))
        if not (same(E) or same(F)):
            raise AssertionError((p,r,i))
    print(p,r,n)

if __name__=='__main__':
    for p,r in permutations([2,3,5,7],2):check(p,r)
