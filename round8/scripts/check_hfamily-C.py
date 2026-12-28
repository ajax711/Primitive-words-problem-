#!/usr/bin/env python3
"""C (hfamily-C.md). Standard library only.
H(L,D,k,m): x = A p 01 s B p 10 s C (|p|=|s|=k), x' = A p 10 s B p 01 s C, v = x x', w = h(v),
h(0) = a^L b a^(L+D) b, h(1) = a^(L+D) b a^L b.
Checks: Lemma H1 (w primitive), Lemma H2 (all cyclic counts of factors of length <= L are = 0 mod Q, Q = |v|),
Lemma H2' (binary v: counts of factors of length <= k+1 are even), the (NP)/(RG) pump targets (exponents),
Lemma B (anti-diagonal richness: min over kappa, alpha, beta of the window-pair counts, rho = 1),
token-level WFC(W,R) on the run vector (no certificate expected for large m).
Usage: python3 check_hfamily-C.py L D k m seed [W R]     e.g. 10 12 3 150 1 1 6  (~ 20 s)
Writes the letter word to hword.txt for check_hfamily-C.c (letter-level WFC).
"""
import sys, random
from math import gcd
def make(m, k, rnd):
    while True:
        p=[rnd.randint(0,1) for _ in range(k)]; s=[rnd.randint(0,1) for _ in range(k)]
        rest=m-2*(2*k+2); a=rest//4; b=rest//3; c=rest-a-b
        A=[rnd.randint(0,1) for _ in range(a)]; B=[rnd.randint(0,1) for _ in range(b)]; C=[rnd.randint(0,1) for _ in range(c)]
        x=A+p+[0,1]+s+B+p+[1,0]+s+C; xp=A+p+[1,0]+s+B+p+[0,1]+s+C
        v=x+xp
        if expo(v)==1 and not anti(v): return v
def expo(v):
    q=len(v)
    for d in range(1,q+1):
        if q%d==0 and v==v[d:]+v[:d]: return q//d
def anti(v):
    q=len(v); return any(all(v[(j+c)%q]==1-v[j] for j in range(q)) for c in range(1,q))
def h(v,L,D): return ''.join('a'*(L+D*b)+'b'+'a'*(L+D*(1-b))+'b' for b in v)
def wexpo(w):
    n=len(w)
    for d in range(1,n+1):
        if n%d==0 and w==w[d:]+w[:d]: return n//d
def cyc_counts(w,K):
    n=len(w); ww=w+w[:K]; c={}
    for t in range(1,K+1):
        for i in range(n): f=ww[i:i+t]; c[f]=c.get(f,0)+1
    return c
def sgn(z): return (z>0)-(z<0)
def wfc(r,W,R):
    q=len(r)
    for t in range(q):
        cmp=[sgn(r[i]-r[(t-i)%q]) for i in range(q)]
        if not any(cmp): continue
        cnt={}
        for i in range(q):
            P=tuple(cmp[(i+u)%q] for u in range(-W,W+1))
            if any(P): cnt[P]=cnt.get(P,0)+1
        g=0
        for c in cnt.values():
            if c<=R: g=gcd(g,c)
        if g and gcd(g,q)==1: return t
    return None
def main():
    L,D,k,m,seed=map(int,sys.argv[1:6]); W=int(sys.argv[6]) if len(sys.argv)>6 else 1; R=int(sys.argv[7]) if len(sys.argv)>7 else 6
    rnd=random.Random(seed); v=make(m,k,rnd); Q=len(v); w=h(v,L,D)
    print('m=%d Q=%d n=%d' % (m,Q,len(w)))
    print('H1: exponent of w =', wexpo(w))
    c=cyc_counts(w,L); print('H2: counts of factors of length <= L all = 0 mod Q:', all(x%Q==0 for x in c.values()), ' min count', min(c.values()))
    cb=cyc_counts(''.join(map(str,v)),k+1); print("H2': binary counts of length <= k+1 all even:", all(x%2==0 for x in cb.values()))
    for pp in (2,3):
        if Q%pp: continue
        d=Q//pp; vp=([1]+[0]*(d-1))*pp
        print('pump target v\'=(1 0^%d)^%d: exponent of h(v\') =' % (d-1,pp), wexpo(h(vp,L,D)))
    print('RG target (0)^Q: exponent =', wexpo(h([0]*Q,L,D)))
    rho=1; best=None
    code=[v[(j-1)%Q]*4+v[j]*2+v[(j+1)%Q] for j in range(Q)]
    for kap in range(Q):
        cnt=[0]*64
        for j in range(Q): cnt[code[j]*8+code[(kap-j)%Q]]+=1
        mn=min(cnt)
        best=mn if best is None else min(best,mn)
    print('Lemma B (rho=1): min over kappa, alpha, beta of #{j: windows = (alpha,beta)} =', best, '(mean Q/64 = %.1f; the lemma needs m >> 64 log m)' % (Q/64))
    r=[x for b in v for x in (L+D*b, L+D*(1-b))]
    print('token-level WFC(%d,%d) certificate axis:' % (W,R), wfc(r,W,R))
    open('hword.txt','w').write(w)
if __name__=='__main__': main()
