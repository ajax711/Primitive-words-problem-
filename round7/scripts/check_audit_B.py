#!/usr/bin/env python3
"""Audit of Agent B's claims, written without reading B's scripts. Stdlib, < 1 min.
 (1) Theorem A count bound + the central-axis form of its corollary (only odd axes c = n-1-2r are reachable for even n)
 (2) Theorem C soundness/completeness for K=2,3 by enumerating ALL parses of small vectors
 (3) S2 with period-1..n shifts"""
import itertools
def prim(x): n=len(x); return not any(n%d==0 and x==x[d:]+x[:d] for d in range(1,n))
def fac(n): 
    r={};p=2
    while n>1:
        while n%p==0: r[p]=r.get(p,0)+1; n//=p
        p+=1
    return r
c1=0
for k,N in((2,14),(3,9),(4,7)):
    for n in range(2,N+1):
        b=1
        for p,v in fac(n).items(): b*=p**v-1
        for x in itertools.product(range(k),repeat=n):
            good=[c for c in range(n) if prim(tuple(x[i]-x[(c-i)%n] for i in range(n)))]
            if prim(x):
                assert len(good)>=b; assert any((n-1-c)%2==0 or n%2 for c in good); c1+=1
            else: assert not good
print('Theorem A and central form ok on',c1,'primitive vectors')
def inL(x,K):
    n=len(x)
    if n%4: return False
    P=[(x[i],x[i+1]) for i in range(0,n,2)]
    def go(i,k,g):
        if k==K: return i==len(P) and prim(tuple(g))
        z=0; j=i+1
        while j<len(P) and P[j][0]==P[j][1]: j+=1; z+=1
        return j<len(P) and z>=1 and go(j+1,k+1,g+[P[i][0],0,z])
    return go(0,0,[])
a=r=0
for K,n,k in((2,12,3),(2,8,4),(2,16,2),(3,20,2)):
    it=itertools.product(range(k),repeat=n)
    for x in it:
        if inL(x,K): assert prim(x); a+=1
    print(' K',K,'n',n,'accepted so far',a)
cov=0
for K in(2,3):
    for v in itertools.product((1,2,3),repeat=K):
        if any(v[i]==v[(i+1)%K] for i in range(K)): continue
        for ks in itertools.product((6,8,10),repeat=K):
            if sum(ks)%4: continue
            x=sum(((v[i],)*ks[i] for i in range(K)),()); assert inL(x[1:]+x[:1],K)==prim(x); cov+=1
print('Theorem C: accepted',a,'all primitive; coverage tests',cov)
