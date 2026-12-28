#!/usr/bin/env python3
"""Independent checks for audit-diffanchor-A.md (D). Standard library; about 1 min.
1. Lemma Delta (both directions) on random vectors, n in {12,30,60}, beta coprime to n.
2. Lemma DA soundness: exhaustive n=6,10,12 (entries<3, all r, beta in 1..3, all offset choices k,k'),
   via brute force over vectors: every vector satisfying a pattern at some s is primitive.
3. Prop E: for all n<=3000 with omega>=3 and all p|n, search offsets (own search, not A's recipe) that are
   pairwise at cyclic distance >=2 together with 0,d; then evaluate the pattern on random members of S(n,p)
   for n<=420 at the spike position, and check (i) primitivity iff u1!=u2 by direct shift test.
4. Union-over-p width remark: number of patterns needed if one pattern per p (= omega(n))."""
import random, itertools
from math import gcd

def primes(n):
    out=[];d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: out.append(n)
    return out

def inV(x,p):
    n=len(x); d=n//p
    return all(x[i]==x[(i+d)%n] for i in range(n))

def primitive(x):
    return not any(inV(x,p) for p in primes(len(x)))

rnd=random.Random(7)
# 1
bad=0
for n in (12,30,60):
    for _ in range(3000):
        if rnd.random()<0.5:
            p=rnd.choice(primes(n)); d=n//p
            base=[rnd.randint(0,3) for _ in range(d)]
            x=[base[i%d] for i in range(n)]
            if rnd.random()<0.5: x[rnd.randrange(n)]+=1
        else:
            x=[rnd.randint(0,2) for _ in range(n)]
        for beta in (b for b in range(1,n) if gcd(b,n)==1 and b<8):
            D=[x[i]-x[(i+beta)%n] for i in range(n)]
            for p in primes(n):
                if inV(x,p)!=inV(D,p): bad+=1
print('Lemma Delta: violations', bad)
# 2
viol=0; sat=0
for n in (6,10,12):
    P=primes(n)
    for r in P:
        d=n//r; others=[q for q in P if q!=r]
        choices=[]
        for q in others:
            choices.append([(k,k2) for k in range(1,q) for k2 in range(1,q)])
        for beta in (1,2,3):
            for combo in itertools.product(*choices):
                for x in itertools.product(range(3),repeat=n):
                    D=[x[i]-x[(i+beta)%n] for i in range(n)]
                    ok=False
                    for s in range(n):
                        if D[s]==D[(s+d)%n]: continue
                        good=True
                        for q,(k,k2) in zip(others,combo):
                            if D[(s+k*n//q)%n]!=0 or D[(s+d+k2*n//q)%n]!=0: good=False;break
                        if good: ok=True;break
                    if ok:
                        sat+=1
                        if not primitive(list(x)): viol+=1
print('Lemma DA exhaustive n=6,10,12: satisfying', sat, 'non-primitive among them', viol)
# 3
def cdist(a,b,n):
    t=(a-b)%n; return min(t,n-t)
def find_offsets(n,p):
    d=n//p; others=[q for q in primes(n) if q!=p]
    pts=[0,d]
    sel={}
    def rec(i,pts):
        if i==len(others): return dict(sel)
        q=others[i]
        for k in range(1,q):
            a=k*n//q
            if any(cdist(a,b,n)<2 for b in pts): continue
            for k2 in range(1,q):
                b2=(d+k2*n//q)%n
                if any(cdist(b2,b,n)<2 for b in pts+[a]): continue
                sel[q]=(k,k2)
                r=rec(i+1,pts+[a,b2])
                if r is not None: return r
        return None
    return rec(0,pts)
fails=[]; npairs=0; evalbad=0; primbad=0
for n in range(30,3001):
    P=primes(n)
    if len(P)<3: continue
    for p in P:
        npairs+=1
        off=find_offsets(n,p)
        if off is None: fails.append((n,p)); continue
        if n<=420:
            d=n//p; others=[q for q in P if q!=p]
            for _ in range(3):
                s=rnd.randrange(n); c=rnd.randint(0,3); u1=rnd.randint(0,3); u2=rnd.randint(0,3)
                x=[c]*n; x[s]=u1
                for t in range(1,p): x[(s+t*d)%n]=u2
                if primitive(x)!=(u1!=u2): primbad+=1
                if u1==u2: continue
                D=[x[i]-x[(i+1)%n] for i in range(n)]
                good = D[s]!=D[(s+d)%n]
                for q in others:
                    k,k2=off[q]
                    if D[(s+k*n//q)%n]!=0 or D[(s+d+k2*n//q)%n]!=0: good=False
                if not good: evalbad+=1
print('Prop E: pairs', npairs, 'no flat offsets for', fails[:10], 'pattern failures', evalbad, 'Prop E(i) failures', primbad)
