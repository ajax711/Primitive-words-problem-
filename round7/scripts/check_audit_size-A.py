#!/usr/bin/env python3
"""Audit tests for size-A.md. Stdlib. A's script was not opened.
 1 Theorem 1: the rules, applied literally to words, against brute force over chord systems
 2 Proposition 3
 3 counterexample to DCW (odd and even n)
 4 counts of W_n vectors in A's table (n=15,21,33,35)"""
import itertools, random
from functools import lru_cache
rnd=random.Random(5)
def primes(n): return [p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,p))]
def primitive(x): n=len(x); return all(any(x[i]!=x[(i+n//p)%n] for i in range(n)) for p in primes(n))
def grammar(x):
    """literal recogniser of the word a b^x0 ... with the rules of Theorem 1"""
    n=len(x); P=primes(n); w=''.join('a'+'b'*v for v in x); N=len(w)
    @lru_cache(None)
    def A(i,j,S,s,e):
        if i==j: return not S and s==e
        if s>=e or w[s]!='a': return False
        t=s+1
        while True:                                   # a Bs A[i+1,j,S]
            if A(i+1,j,S,t,e): return True
            if t<e and w[t]=='b': t+=1
            else: break
        for k in range(i+1,j):
            for p in S:
                if (k-i)%(n//p): continue
                R=sorted(S-{p})
                for m in range(1<<len(R)):
                    S1=frozenset(R[b] for b in range(len(R)) if m>>b&1)
                    for t in range(s+1,e+1):
                        if C(i,k,S1,s,t) and A(k+1,j,S-{p}-S1,t,e): return True
        return False
    @lru_cache(None)
    def D(i,k,S,s,e): return e>s and w[e-1]=='a' and A(i+1,k,S,s,e-1)
    @lru_cache(None)
    def F(i,k,S,s,e): return D(i,k,S,s,e) or (e-s>=2 and w[s]==w[e-1]=='b' and F(i,k,S,s+1,e-1))
    @lru_cache(None)
    def G(i,k,S,s,e): return s<e and w[s]=='b' and (G(i,k,S,s+1,e) or F(i,k,S,s+1,e))
    @lru_cache(None)
    def H(i,k,S,s,e):
        if e-s>=2 and w[s]==w[e-1]=='b' and H(i,k,S,s+1,e-1): return True
        t=e
        while t>s and w[t-1]=='b':
            t-=1
            if D(i,k,S,s,t): return True
        return False
    def C(i,k,S,s,e): return w[s]=='a' and (G(i,k,S,s+1,e) or H(i,k,S,s+1,e))
    return A(0,n,frozenset(P),0,N)
def brute(x):
    n=len(x); P=primes(n)
    Ch=[[(i,k) for i in range(n) for k in range(i+1,n) if (k-i)%(n//p)==0 and x[i]!=x[k]] for p in P]
    def rec(t,used):
        if t==len(P): return True
        for (i,k) in Ch[t]:
            if all(len({i,k,a,b})==4 and not(i<a<k<b or a<i<b<k) for a,b in used) and rec(t+1,used+[(i,k)]): return True
        return False
    return rec(0,[])
c=[0,0]
def one(x):
    g,b=grammar(tuple(x)),brute(x); assert g==b,(x,g,b); assert not g or primitive(x); c[g]+=1
for n,q in((1,4),(2,3),(3,3),(4,3),(5,2),(6,3),(8,2),(9,2)):
    for x in itertools.product(range(q),repeat=n): one(x)
for n,cnt in((10,60),(12,60),(15,40)):
    for _ in range(cnt):
        ps=primes(n); x=[0]*n
        for p in ps:
            v=[rnd.randrange(2) for _ in range(n//p)]; x=[a+v[i%(n//p)] for i,a in enumerate(x)]
        one(x)
print('1 grammar = brute force; rejected/accepted',c)
assert not any(len({i,k,a,b})==4 and not(i<a<k<b or a<i<b<k) for i in range(6) for k in range(i+1,6) if (k-i)%3==0 for a in range(6) for b in range(a+1,6) if (b-a)%2==0)
print('2 n=6: no compatible chord pair')
def ce(n,p):
    pa=1
    while n%(pa*p)==0: pa*=p
    return [(i%(n//p)==0)+(i%pa==0) for i in range(n)]
for n,p in((210,2),(420,2),(15015,3),(45045,3),(1155,3),(105,3)):
    x=ce(n,p); D={i for i in range(n) if i%(n//p)==0}; P=primes(n); assert primitive(x) and len(D)==p
    u=[(i%(n//p)==0) for i in range(n)]; v=[a-b for a,b in zip(x,u)]; q0=next(q for q in P if q!=p)
    assert all(u[i]==u[(i+n//p)%n] and v[i]==v[(i+n//q0)%n] for i in range(n))    # x in V_p+V_q0 inside W_n
    for q in P:
        if q!=p:
            for i in range(n):
                for j in range(1,q):
                    k=(i+j*(n//q))%n
                    if x[i]!=x[k]: assert (i in D)!=(k in D)
    need=len(P)-1
    print('3 n',n,'entries',sorted(set(x)),': the',need,'primes other than',p,'each need their own endpoint among',p,'positions ->','NO certificate' if need>p else 'not excluded by this count')
    if n==105: assert brute(x)
for (p,q),B in(((3,5),6),((3,5),8),((3,7),4),((3,11),3),((5,7),3)):
    # x = a(i mod p)+b(i mod q), normalised min b=0
    def cnt(r,mx,exact_min0):   # nonconstant vectors of length r with max exactly mx, min 0 or any
        f=lambda lo,hi: max(0,hi-lo+1)**r
        if exact_min0: return (f(0,mx)-f(1,mx)-f(0,mx-1)+f(1,mx-1)) if mx>0 else 0
        return f(0,mx)-f(0,mx-1)-1
    t=sum(cnt(p,m,False)*cnt(q,k,True) for m in range(B) for k in range(B-m))
    print('4 n',p*q,'entries <',B,':',t)
