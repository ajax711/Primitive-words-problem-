#!/usr/bin/env python3
"""Independent checks for audit-nested-anchor-B.md (D). Standard library, about 1 min.
1. Prop. N soundness, exhaustive over {0,1,2}^n, n = 6, 10, 12, all p, both signs.
2. Prop. N (iii) coverage on F(n,p) (types of labels-A sec. 3), every s, all 75 weak orders of u in {0..3}^4
   that are primitive, n in {30, 42, 60, 66, 70, 210}, every p: N holds at s iff u1!=u2 and sign(u3-u4)!=sign(u1-u2).
3. Prop. N (ii) laminarity/distinct endpoints for all n <= 5000 with omega >= 2 and every p."""
import itertools
def primes(n):
    out=[];d=2
    while d*d<=n:
        if n%d==0:
            out.append(d)
            while n%d==0: n//=d
        d+=1
    if n>1: out.append(n)
    return out
def primitive(x):
    n=len(x); return not any(all(x[i]==x[(i+n//p)%n] for i in range(n)) for p in primes(n))
def sgn(v): return (v>0)-(v<0)
def Nholds(x,p,s,sig):
    n=len(x); d=n//p
    if sgn(x[s]-x[(s+d)%n])!=sig: return False
    for q in primes(n):
        if q==p: continue
        if sgn(x[(s+n//q)%n]-x[(s+d-n//q)%n])==sig: return False
    return True
bad=acc=0
for n in (6,10,12):
    for x in itertools.product(range(3),repeat=n):
        for p in primes(n):
            if any(Nholds(x,p,s,sig) for s in range(n) for sig in (1,-1)):
                acc+=1
                if not primitive(x): bad+=1
print('soundness: accepted (x,p)',acc,'non-primitive',bad)
def vtype(i,n,p):
    a=0; m=n
    while m%p==0: m//=p; a+=1
    d=n//p; i%=n
    if i==0: return 1
    if i%d==0: return 2
    if i%(p**a)==0: return 3
    return 4
cov_bad=0; tested=0
for n in (30,42,60,66,70,210):
    for p in primes(n):
        T=[vtype(i,n,p) for i in range(n)]
        for u in itertools.product(range(4),repeat=4):
            x0=[u[T[i]-1] for i in range(n)]
            if not primitive(x0): continue
            for s in (0,7%n,n//2+1):
                x=x0[-s:]+x0[:-s] if s else x0
                tested+=1
                pred = u[0]!=u[1] and sgn(u[2]-u[3])!=sgn(u[0]-u[1])
                got = any(Nholds(x,p,s,sig) for sig in (1,-1))
                if got!=pred: cov_bad+=1
print('coverage on F(n,p): tested',tested,'disagreements',cov_bad)
lam_bad=0
for n in range(6,5001):
    P=primes(n)
    if len(P)<2: continue
    for p in P:
        d=n//p
        pts=[0,d]+[n//q % n for q in P if q!=p]+[(d-n//q)%n for q in P if q!=p]
        if len(set(pts))!=len(pts): lam_bad+=1
print('distinct endpoints failures', lam_bad)
