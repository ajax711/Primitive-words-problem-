#!/usr/bin/env python3
"""Audit of Theorem P, geometric side.  Stdlib only, about 1-2 min.
 T1 slice lemma (R_m word primitive iff x != y)      T2 Lemma X, random weighted laminar families, M<=4
 T3 classification of poly_P sec.3 with DEPENDENT lists V (M=2): membership pattern of P(t,d)
 T4 Lemma D (effective Deep constant), exhaustive on small boxes
 T5 determinant bounds for the joint system: Delta <= K^R s^(rank V_0 / 2)
 T6 Lemma H on random cones                             T7 poly_G4 toy: skeleton offset Theta(n) in one block"""
import random, itertools
from fractions import Fraction as Fr
from math import gcd, isqrt
rnd=random.Random(7)
def rref(A):
    A=[[Fr(x) for x in r] for r in A]; p=[]; r=0
    if not A: return A,p
    for c in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][c]!=0),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]; d=A[r][c]; A[r]=[x/d for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]!=0:
                f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        p.append(c); r+=1
    return A[:r],p
rank=lambda A:len(rref(A)[1])
def det(A):
    A=[[Fr(x) for x in r] for r in A]; n=len(A); d=Fr(1)
    for c in range(n):
        i=next((i for i in range(c,n) if A[i][c]!=0),None)
        if i is None: return 0
        if i!=c: A[c],A[i]=A[i],A[c]; d=-d
        d*=A[c][c]
        for i in range(c+1,n):
            f=A[i][c]/A[c][c]; A[i]=[x-f*y for x,y in zip(A[i],A[c])]
    return int(d)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
def kernel1(rows,d): # primitive integer generator of the kernel when it is a line
    E,p=rref(rows)
    if len(p)!=d-1: return None
    f=next(c for c in range(d) if c not in p); v=[Fr(0)]*d; v[f]=Fr(1)
    for r,c in zip(E,p): v[c]=-r[f]
    L=1
    for x in v: L=L*x.denominator//gcd(L,x.denominator)
    v=[int(x*L) for x in v]; g=0
    for x in v: g=gcd(g,x)
    return [x//g for x in v]
def cross(a,b): (s,t),(u,v)=a,b; return s<u<t<v or u<s<v<t
def laminar(d,k,K):
    pairs=[(i,j) for i in range(d) for j in range(i,d)]; F=[]; V=[]
    for _ in range(4*k):
        p=rnd.choice(pairs)
        if any(cross(p,q) for q in F): continue
        F.append(p); v=[0]*d; v[p[0]]=rnd.randint(1,K); v[p[1]]=rnd.randint(1,K); V.append(tuple(v))
        if len(V)==k: break
    return V
def facets(V,d): # full-dimensional cone: primitive inner normals
    N=set()
    for S in itertools.combinations(sorted(set(V)),d-1):
        nu=kernel1(S,d)
        if nu is None: continue
        s=[dot(nu,v) for v in V]
        if all(x>=0 for x in s): N.add(tuple(nu))
        elif all(x<=0 for x in s): N.add(tuple(-x for x in nu))
    return N
def member(u,V,d): # u in N V, V of rank d (basis first)?  complete search; extra generators mod |det|
    B=V[:d]; D=det([[B[j][i] for j in range(d)] for i in range(d)]); ex=V[d:]
    inv=[]
    def solve(w):
        E,p=rref([[B[j][i] for j in range(d)]+[w[i]] for i in range(d)]); return [r[-1] for r in E]
    a=solve(u); bs=[solve(v) for v in ex]
    if not ex: return all(x>=0 and x.denominator==1 for x in a)
    if len(ex)==1:
        lo=Fr(0); hi=None
        for x,y in zip(a,bs[0]): # x - q y >= 0
            if y>0: hi=x/y if hi is None else min(hi,x/y)
            elif y<0: lo=max(lo,x/y)
            elif x<0: return False
        q=-(-lo.numerator//lo.denominator); c=0
        while c<abs(D) and (hi is None or q<=hi):
            if all((x-q*y).denominator==1 for x,y in zip(a,bs[0])): return True
            q+=1; c+=1
        return False
    raise NotImplementedError
def basisfirst(V):
    B=[];R=[]
    for v in V:
        if rank(B+[v])>len(B): B.append(v)
        else: R.append(v)
    return B,R
# T1
cnt=0
for m in (2,3,4):
    for z in itertools.product((1,2,3),repeat=2*(m-1)):
        x,y=z[:m-1],z[m-1:]; w=''.join('a'+'b'*i for i in (0,)+x+(0,)+y); assert ((w+w).find(w,1)==len(w))==(x!=y); cnt+=1
print('T1 ok',cnt)
# T2
h=t=0
for _ in range(40000):
    M=rnd.randint(1,4); V=laminar(2*M,rnd.randint(1,4*M),4); W=[[int(j in(i,i+M)) for j in range(2*M)] for i in range(M)]
    r=rank([list(v) for v in V]); t+=1
    if rank([list(v) for v in V]+W)==r: h+=1; assert r>=2*M-1
print('T2 ok, families',t,'spanning W:',h)
# T3
M=2;d=4;c4=c3=dep=zero=0
while c4<250 or zero<40:
    V=laminar(d,rnd.choice([4,5]),3)
    if rank([list(v) for v in V])<d: continue
    B,X=basisfirst(V)
    if len(X)>1: continue
    V=B+X; F=facets(V,d)
    om=(rnd.randint(1,9),rnd.randint(1,9)); w=om+om
    if any(dot(f,w)<0 for f in F): continue
    thr=[f for f in F if dot(f,w)==0]
    if any(f[0]+f[2] or f[1]+f[3] for f in thr): continue   # omega on the boundary of C_sigma
    assert len(thr)<=1
    I=abs(det([list(v) for v in B])); c=tuple(rnd.randint(1,6) for _ in range(d))
    N0=I
    if thr: # index of Z V_F in its saturation divides the gcd of maximal minors of V_F; use lcm with a minor
        VF=[v for v in V if dot(thr[0],v)==0]; g=0
        for S in itertools.combinations(VF,3):
            for cols in itertools.combinations(range(4),3): g=gcd(g,det([[v[i] for i in cols] for v in S]))
        N0=I*g//gcd(I,g)
    N0*= 400*max([abs(x) for f in F for x in f]+[1])  # beats nu(c)+K0 nu(u0) for these sizes
    T=N0*4000
    # move c into Z V_sigma so that sigma is met by the family P(t,delta)
    co=[rnd.randint(-2,3) for _ in V]; c=[sum(k*v[i] for k,v in zip(co,V)) for i in range(d)]
    s=0
    while min(c)<1:
        c=[x+sum(v[i] for v in V) for i,x in enumerate(c)]
    mem=lambda de:member(tuple(T*w[i]+(N0*de[i-2] if i>=2 else 0)-c[i] for i in range(d)),V,d)
    base=mem((0,0))
    if not thr:
        assert base; c3+=1; continue       # type 3: hits Delta, so excluded for a valid cover
    nu=thr[0]; c4+=1; dep+=bool(X)
    for de in itertools.product(range(-3,4),repeat=2):
        psi=dot(nu[2:],de); r=mem(de)
        if psi>0: assert r
        elif psi<0: assert not r
        else: assert r==base; zero+=any(de)
print('T3 ok: type-4 pieces',c4,'(dependent lists',dep,'), type-3',c3,', psi=0 tests',zero)
# T4
n4=0
for _ in range(400):
    d=2; V=laminar(d,3,2)
    if len(V)<3 or rank([list(v) for v in V])<2: continue
    B,X=basisfirst(V); V=B+X; K=2;s=len(V); u=[sum(v[i] for v in V) for i in range(d)]
    D0=(d*K*K)**(d//2); D1=int(d*(d**.5*K)*(d*K+s*K*D0))+1
    F=facets(V,d) ; I=abs(det([list(v) for v in B]))
    for y in itertools.product(range(0,9),repeat=d):
        x=tuple(y[i]+D1*u[i] for i in range(d))
        if any(dot(f,y)<0 for f in F): continue
        # y in Z V ?
        inZ=any(all(r[-1].denominator==1 for r in rref([[B[j][i] for j in range(d)]+[y[i]-q*X[0][i]] for i in range(d)])[0]) for q in range(I))
        if inZ: assert member(x,V,d); n4+=1
print('T4 ok',n4)
# T5
worst=0
for _ in range(1500):
    d=4; s=rnd.randint(2,4); K=4; cols=[]
    Vs=[[v for v in laminar(d,5,2)] for _ in range(s)]
    for i in range(1,s):
        for v in Vs[i]: cols.append([0]*(d*(i-1))+list(v)+[0]*(d*(s-1-i)))
    n1=len(cols)
    for v in Vs[0]: cols.append([-x for x in v]*(s-1))
    K=max(sum(v) for V in Vs for v in V); R=d*(s-1)
    for _ in range(6):
        k=rnd.randint(1,min(R,len(cols))); rr=rnd.sample(range(R),k)
        # greedily pick independent columns to reach nonsingular submatrices often
        pick=[]
        for j in rnd.sample(range(len(cols)),len(cols)):
            if rank([[cols[q][i] for i in rr] for q in pick+[j]])>len(pick): pick.append(j)
            if len(pick)==k: break
        if len(pick)<k: continue
        D=abs(det([[cols[q][i] for i in rr] for q in pick])); m0=sum(q>=n1 for q in pick)
        assert m0<=d and D*D<=K**(2*k)*(s-1)**m0; worst=max(worst,D)
print('T5 ok, largest minor seen',worst)
# T6
n6=0
for _ in range(300):
    d=rnd.choice([2,3]); hh=3; x0=[rnd.randint(-9,9) for _ in range(d)]
    N=[v for v in ([rnd.randint(-hh,hh) for _ in range(d)] for _ in range(12)) if dot(v,x0)>0]
    if not N: continue
    b=int(d*(d**.5*hh)**(d-1))+1
    ok=False
    for r in range(1,b+1):
        for x in itertools.product(range(-r,r+1),repeat=d):
            if max(map(abs,x))==r and all(dot(v,x)>=1 for v in N): ok=True;break
        if ok: break
    assert ok; n6+=1
print('T6 ok',n6)
# T7: S->aU, U->BUA|a, B->b, A->aC, C->bC|b ; the q=0 skeleton with n a's
def toy(n):
    u='a'
    for _ in range(n-2): u='b'+u+'ab'      # U -> B U A
    return [len(x) for x in ('a'+u).split('a')[1:]]
assert all(toy(n)[0]==n-2 and sum(e==1 for e in toy(n)[2:])==n-2 for n in range(3,12))
print('T7 ok: block 1 offset n-2')
