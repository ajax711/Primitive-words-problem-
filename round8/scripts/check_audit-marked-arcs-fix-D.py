# D: rerun of check_marked-arcs-C.py with circle-correct compatibility (see sd3-D.md). Run from the repository root.
import sys
src=open('round8/scripts/check_marked-arcs-C.py').read()
pre=src.split("if __name__=='__main__' and sys.argv[1]!='multi'")[0]
exec(pre)
def compatible_fixed(A,B,N):
    # nested in some unrolling
    for sh in (-N,0,N):
        b=(B[0]+sh,B[1]+sh,B[2]+sh,B[3]+sh,tuple(x+sh for x in B[4]))
        for X,Y in ((A,b),(b,A)):
            if X[2]<=Y[0] and Y[1]<=X[3]: return True
    # otherwise: on the circle the extents may share at most one position, a mismatch letter of both
    shared=set()
    for sh in (-N,0,N):
        lo=max(A[0],B[0]+sh); hi=min(A[1],B[1]+sh)
        for x in range(lo,hi+1): shared.add(x%N)
    if not shared: return True
    if len(shared)==1:
        x=next(iter(shared)); return x in {y%N for y in A[4]} and x in {y%N for y in B[4]}
    return False
def covered_fixed(v,L,c):
    m=len(v); ps=primes(m); A=[arcs(v,p,L,c) for p in ps]
    if any(not a for a in A): return None
    for combo in itertools.product(*A):
        if all(compatible_fixed(combo[i],combo[j],m*L) for i in range(len(combo)) for j in range(i+1,len(combo))):
            if boundary_free(combo,m,L): return combo
    return None
for m,L in ((6,3),(12,3),(30,2),(30,3)):
    for c in range(L):
        for w in (1,):
            v=tuple([1]+[0]*(m-1))
            print('m',m,'L',L,'c',c,'single defect: orig',covered(v,L,c) is not None,'fixed',covered_fixed(v,L,c) is not None)
# exhaustive single-column rerun with the fix for m = 6, 12
for m,L in ((6,3),(12,3)):
    seen=set(); tot=bad=0
    for v in itertools.product((0,1),repeat=m):
        k=min(v[r:]+v[:r] for r in range(m))
        if k in seen: continue
        seen.add(k)
        if not prim(v): continue
        for c in range(L):
            tot+=1
            if covered_fixed(v,L,c) is None: bad+=1
    print('fixed model exhaustive m',m,'L',L,'cases',tot,'uncovered',bad)
# multi-column rerun with the fix (C's generator, seed 3)
import random
from math import gcd
def covered_multi_fixed(cols,L):
    m=len(cols[0]); ps=primes(m); A=[]
    for p in ps:
        lst=[]
        for c,v in enumerate(cols): lst+=arcs(v,p,L,c)
        if not lst: return None
        A.append(lst)
    for combo in itertools.product(*A):
        if all(compatible_fixed(combo[i],combo[j],m*L) for i in range(len(combo)) for j in range(i+1,len(combo))):
            if boundary_free(combo,m,L): return combo
    return None
for (m,L,T) in ((30,3,1000),(30,5,400)):
    random.seed(3); ps=primes(m); tot=bad=badorig=0
    inv=lambda v,s: all(v[i]==v[(i+s)%m] for i in range(m))
    for t in range(T):
        cols=[]
        for c in range(L):
            p=random.choice(ps+[None])
            if p is None: cols.append(tuple([random.randint(0,1)]*m)); continue
            g=m
            for q in ps:
                if q!=p: g=gcd(g,m//q)
            core=[random.randint(0,1) for _ in range(g)]
            v=[core[i%g] for i in range(m)]
            if random.random()<0.5:
                for _ in range(random.randint(1,2)): v[random.randrange(m)]^=1
            cols.append(tuple(v))
        if not all(any(not inv(v,m//p) for v in cols) for p in ps): continue
        tot+=1
        if covered_multi_fixed(cols,L) is None: bad+=1
    print('fixed multi m',m,'L',L,'cases',tot,'uncovered',bad)
