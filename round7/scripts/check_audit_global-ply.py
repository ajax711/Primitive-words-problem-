#!/usr/bin/env python3
"""Independent audit tests for global-ply.md. Stdlib, under 1 min.
 1 Prop. 1 with min omega >= 16 and B <= min omega/8 (exact membership); class count versus gamma
 2 Prop. 3: turn vectors of G_m for m = 3,4,5 on a hand-made grammar, by types of the annotation
 3 Prop. 4: random bounded families at the threshold length
 4 (H2): {s : s#s in P} for a CFL P need not be CF, and may be sparse without being bounded"""
import itertools, random, sys
from fractions import Fraction as Fr
from math import log, floor, lcm
from collections import defaultdict
rnd=random.Random(11)
def psi(r,u):
    T=Fr(u[-1])
    for l in range(len(u)-2,-1,-1): T=u[l]-T/r[l]
    return T
def coords(I,r,eps,z,M):
    """coordinates of z-1 in the basis: chain on class I (x and y side), twin, v*, singletons elsewhere"""
    x=[z[i]-1 for i in range(M)]; y=[z[M+i]-1 for i in range(M)]; out=[x[i] for i in range(M) if i not in I]+[y[i] for i in range(M) if i not in I]; tau=[]
    for u in(x,y):
        lam=Fr(0)
        for l in range(len(I)-2,-1,-1): lam=(u[I[l+1]]-lam)/r[l]; out.append(lam)
        tau.append(u[I[0]]-lam)
    v=tau[0]-tau[1] if eps>0 else tau[1]-tau[0]
    return out+[min(tau) if v>=0 else (tau[1] if eps>0 else tau[0])],v
bad=0
for M in(2,3,4,5):
    for _ in range(40):
        om=[rnd.randint(16,rnd.choice((18,40,200))) for _ in range(M)]; B=rnd.randint(2,min(om)//8)
        cl=defaultdict(list)
        for i,o in enumerate(om): cl[floor(log(o)/log(1.5)+1e-12)].append(i)
        g=log(max(om)/min(om))/log(1.5)+1; bad+=len(cl)>g; assert len(cl)<=g+1
        fam=[(I,r) for I in cl.values() for r in rnd.sample(list(itertools.product((2,3),repeat=len(I)-1)),min(6,2**(len(I)-1)))]
        for I,r in fam:   # non-crossing
            E=[(I[l],I[l+1]) for l in range(len(I)-1)]; E+=[(a+M,b+M) for a,b in E]+[(I[0],I[0]+M)]
            assert not any(a[0]<b[0]<a[1]<b[1] for a in E for b in E)
        for _ in range(60):
            h=[rnd.randrange(B) for _ in om]; e=[rnd.randrange(B) for _ in om] if rnd.random()<.7 else h[:]
            z=[o+a for o,a in zip(om,h)]+[o+a for o,a in zip(om,e)]; ply=0; nz=0
            for I,r in fam:
                t=[z[i]-z[M+i] for i in I]; nz+=psi(r,t)!=0
                for eps in(1,-1):
                    c,v=coords(I,r,eps,z,M); assert v==eps*psi(r,t); ply+=min(c+[0])>=0 and v>0
            assert ply==nz
            if h==e: assert ply==0
print('1 ok; profiles with more classes than gamma:',bad); assert log(18/17)/log(1.5)+1<2 and floor(log(17)/log(1.5))!=floor(log(18)/log(1.5))
print('  omega = (17,18): gamma = %.2f but 2 classes'%(log(18/17)/log(1.5)+1))
# 2
G={'S':[('W','P')],'P':[('N','W')],'N':[('B','N1'),('B2','N2'),('A','W')],'N1':[('N','BB')],'N2':[('N','B')],'B2':[('BB','B')],'BB':[('B','B')],'W':[('X','W'),'a','b'],'X':['a','b'],'A':['a'],'B':['b']}
for ch in(1,2):  # two unforked variants: only the ring (1,2), or only the ring (3,1)
    H={k:list(v) for k,v in G.items()}; H['N']=[r for r in H['N'] if r!=(('B2','N2') if ch==1 else ('B','N1'))]; res=[]
    for m in(3,4,5):
        n=2*m; d={('z','a'):('al',1)}
        for i in range(1,n+1):
            if i not in(1,m+1): d[('al',i),'b']=d[('be',i),'b']=('be',i)
            if i<n: d[(('al',i) if i in(1,m+1) else ('be',i)),'a']=('al',i+1)
        by=defaultdict(set); R=defaultdict(set); go=True
        while go:
            go=False
            for A in H:
                for b in H[A]:
                    new=[(p,q,b) for (p,l),q in d.items() if l==b] if isinstance(b,str) else [(p,q,(p,r,q,b)) for p,r in by[b[0]] for r2,q in by[b[1]] if r2==r]
                    for p,q,rhs in new:
                        if rhs not in R[p,A,q]: R[p,A,q].add(rhs); by[A].add((p,q)); go=True
        s0=('z','S',('be',n)); seen={s0}; st=[s0]; kids=lambda b:() if isinstance(b,str) else ((b[0],b[3][0],b[1]),(b[1],b[3][1],b[2]))
        while st:
            for b in R[st.pop()]:
                for Y in kids(b):
                    if Y not in seen: seen.add(Y); st.append(Y)
        vec=set()
        def word(Z):
            for b in R[Z]:
                return 1 if isinstance(b,str) else sum(word(Y) for Y in kids(b))
        def succ(X): return {Z for b in R[X] for Z in kids(b) if (Z[0],Z[2])==(X[0],X[2])}
        reach={}
        for X in seen:
            a=set(); q=list(succ(X))
            while q:
                Y=q.pop()
                if Y not in a: a.add(Y); q+=succ(Y)
            reach[X]=a
        for X in seen:   # rings: walk along children with the same (p,q)
            def walk(Y,path,a,c):
                for b in R[Y]:
                    k=kids(b)
                    for i in range(len(k)):
                        Z=k[i]
                        if (Z[0],Z[2])!=(X[0],X[2]) or (Z!=X and X not in reach[Z]): continue
                        s=k[1-i]
                        assert s[0]==s[2] and s not in reach[s] and len(R[s])==1
                        a2,c2=(a+word(s),c) if i==1 else (a,c+word(s))
                        if Z==X: vec.add((X[1],'z' if X[0]=='z' else X[0][0],X[2][0],a2,c2))
                        elif Z not in path: walk(Z,path|{Z},a2,c2)
            if X[0]!=X[2]: walk(X,{X},0,0)
        res.append(vec)
    assert res[0]==res[1]==res[2]; print('2 variant',ch,'turn vectors (nonterminal, left type, right type, a, b), same for m=3,4,5:',sorted(res[0]))
# 3
for _ in range(300):
    k=rnd.randint(1,3); ws=[[(rnd.randint(1,4),rnd.randint(1,4)) for _ in range(rnd.randint(1,3))] for _ in range(k)]; L=lcm(*map(len,ws)); q=rnd.randint(1,4); n=(k*q+1)*(k*L+1); S=set()
    tries=0
    while len(S)<q and tries<200:
        tries+=1; w=[]
        for i in range(k):
            left=n-len(w); e=left//len(ws[i]) if i==k-1 else rnd.randint(0,left//len(ws[i])); w+=ws[i]*e
        if len(w)==n: S.add(tuple(w))
    if not S: continue
    cuts={0,n}
    for s in S:   # recover some boundaries by brute force parse
        def parse(p,i):
            if i==k: return [] if p==n else None
            e=(n-p)//len(ws[i])
            while e>=0:
                if s[p:p+e*len(ws[i])]==tuple(ws[i]*e):
                    r=parse(p+e*len(ws[i]),i+1)
                    if r is not None: return [p+e*len(ws[i])]+r
                e-=1
        cuts|=set(parse(0,0))
    c=sorted(cuts); a,b=max(zip(c,c[1:]),key=lambda t:t[1]-t[0]); assert b-a>=k*L
    C=[]
    for w in ws:
        x=Fr(1)
        for p,r in w: x*=Fr(-p,r)
        C.append(x**(L//len(w)))
    pol=[1]
    for x in C: pol=[(pol[i-1]*x.denominator if i else 0)-(pol[i]*x.numerator if i<len(pol) else 0) for i in range(len(pol)+1)]
    assert pol[-1] and max(map(abs,pol))<=(2*4**L)**k
    for s in S:
        nu=[Fr(1)]
        for p,r in s: nu.append(nu[-1]*Fr(-p,r))
        assert sum(pol[t]*nu[a+t*L] for t in range(k+1))==0
print('3 ok: Prop. 4')
# 4
import re
def inP(s,t):  # {a^i b^i c^j # a^k b^l c^l}
    f=lambda u:re.fullmatch('(a*)(b*)(c*)',u); x,y=f(s),f(t); return bool(x and y and len(x[1])==len(x[2]) and len(y[2])==len(y[3]))
D=[''.join(w) for n in range(10) for w in itertools.product('abc',repeat=n) if inP(''.join(w),''.join(w))]
assert D==['a'*i+'b'*i+'c'*i for i in range(4)]
def dbl(b,off): return b[0]==1 and len(b)%2==0 and all(b[i+1]==2*b[i] for i in range(off,len(b)-1,2))
# P2 = {s#t}: s doubles the pairs (1,2),(3,4),..; t doubles (2,3),(4,5),..  Both sides are one-counter languages over {a,b}.
fam=[[2**i for i in range(2*j)] for j in range(1,5)]
for b in itertools.product(range(1,9),repeat=4): assert (dbl(b,0) and dbl(b,1))==(list(b)==fam[1])
assert all(dbl(b,0) and dbl(b,1) for b in fam)
print('4 ok: copy sets',D[1:],'(not CF); and gap words',fam[:3],'... (<= 1 word per length, unbounded number of different gaps, so not a bounded language)')
