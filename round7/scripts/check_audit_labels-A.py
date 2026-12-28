#!/usr/bin/env python3
"""Audit tests for labels-A.md and size-A.md sec. 9. Stdlib. A's scripts were not opened.
 1 density lemma and Theorem 5 (greedy certificate)
 2 outside W_n: the sparse signed-sum grammar behind the exponent 3+o(1)
 3 Spine Lemma: the rules as written, and with D's two repairs, against brute force
 4 Proposition L with beta=p^a for all odd n<=6000 with omega>=3 (every p) and larger ones; status for even n"""
import itertools, random
from functools import lru_cache
from fractions import Fraction as Fr
rnd=random.Random(7)
def fac(n):
    f={}; q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=1
    return f
def D(n,p): return sum(any(k%q==0 for q in fac(n) if q!=p) for k in range(n))
# ---- 1
runs=[]; g=0
def Wvec(n,mode):
    x=[0]*n
    for p in fac(n):
        m=n//p
        if mode==0: v=[rnd.randint(0,2) for _ in range(m)]
        elif mode==1: v=[int(rnd.random()<2/m) for _ in range(m)]
        else:                      # v also periodic for other primes: sparse residue indicator
            r=rnd.choice([1]+[q for q in fac(n) if q!=p]); m=m//r if m%r==0 and m//r>1 else m; c=rnd.randrange(m); v=[int(i==c) for i in range(m)]
        x=[a+v[i%len(v)] for i,a in enumerate(x)]
    return x
for n in (15,21,30,45,63,105,210,225,667,1001,2431):
    ps=list(fac(n)); Dp={p:D(n,p) for p in ps}; ok=sum(n//p+Dp[p] for p in ps)<=n; best=0
    for t in range(150 if n<700 else 60):
        x=Wvec(n,t%3); prim=True; E={}
        for p in ps:
            E[p]=[i for i in range(n) if x[i]!=x[(i+n//p)%n]]
            if not E[p]: prim=False; continue
            gap=max((b-a-1)%n if len(E[p])>1 else n-1 for a,b in zip(E[p],E[p][1:]+E[p][:1])); assert gap<Dp[p],(n,p,gap); best=max(best,Fr(gap+1,Dp[p]))
        if prim and ok:
            ord_=ps[:]; rnd.shuffle(ord_); pos=0
            for p in ord_:
                i=next(i for i in range(pos,n) if x[i]!=x[(i+n//p)%n]); assert i+n//p<=n-1; pos=i+n//p+1
            g+=1
    runs.append((n,ok,float(best)))
print('1 (n, condition of Thm 5, largest (free run+1)/D_p):',runs,'; greedy certificates valid:',g)
# ---- 2
def f(n):
    v={0:1}
    for p in fac(n):
        w=dict(v)
        for k,c in v.items(): j=(k+n//p)%n; w[j]=w.get(j,0)-c
        v={k:c for k,c in w.items() if c}
    return v
print('2 support of f: n=15015:',len(f(15015)),', n=210:',len(f(210)),', coefficients',sorted(set(f(15015).values())))
# ---- 3
sg=lambda a:(a>0)-(a<0)
def rebase(pi,n):
    s0=pi[0][0]; return [((a-s0)%n,(a-s0)%n+b-a,c) for a,b,c in pi]
def spine(x,pi,n,flip):
    """returns True iff some derivation exists; flip = use the reversed sign set at the wrapping chord"""
    for s in range(n):
        lin={}; wrap=None
        for a,b,c in pi:
            u,v=(s+a)%n,(s+b)%n
            if u<v: lin[(u,v)]=c
            else: wrap=(v,u,frozenset(-z for z in c) if flip else c)
        used={i for k in lin for i in k}|(set(wrap[:2]) if wrap else set())
        @lru_cache(None)
        def N(j): return j==s or (j-1 not in used and N(j-1)) or any(v==j-1 and u>=s and sg(x[u]-x[v]) in c and N(u) for (u,v),c in lin.items())
        @lru_cache(None)
        def P(i): return i==s or (i not in used and P(i+1)) or any(u==i and v<s and sg(x[u]-x[v]) in c and P(v+1) for (u,v),c in lin.items())
        if wrap:
            u,v,c=wrap
            if u<s<=v or (u==s-0 and False):
                # C -> a b^y P[u+1,s] N[s,v] a b^z
                if sg(x[u]-x[v]) in c and P(u+1) and N(v): return True
        elif P(0) and N(n): return True
    return False
def brute(x,pi,n): return any(all(sg(x[(s+a)%n]-x[(s+b)%n]) in c for a,b,c in pi) for s in range(n))
sets=[frozenset(c) for r in(1,2,3) for c in itertools.combinations((-1,0,1),r)]
st={'pure':[0,0],'zero-inside':[0,0],'zero-end':[0,0]}; tot=0
for _ in range(1500):
    n=rnd.randint(4,9); k=rnd.randint(1,n//2); cuts=sorted(rnd.sample(range(n),2*k)); off=rnd.randrange(n); pi=[]
    for a,b in zip(cuts[::2],cuts[1::2]): a2=(a+off)%n; pi.append((a2,a2+b-a,rnd.choice(sets)))
    rnd.shuffle(pi); kind='zero-end' if any(b==n for a,b,_ in pi) else 'zero-inside' if any(a<n<b for a,b,_ in pi) else 'pure'
    for _ in range(12):
        x=[rnd.randint(0,2) for _ in range(n)]; b=brute(x,pi,n); tot+=1
        assert spine(x,rebase(pi,n),n,True)==b
        st[kind][0]+=1; st[kind][1]+=spine(x,pi,n,False)!=b
print('3 repaired rules = brute force on',tot,'vectors; rules as written [tests, wrong answers]:',st)
# ---- 4
def flat(n,arcs):
    arcs=sorted((a%n,b-a) for a,b in arcs)
    return all(l>0 for _,l in arcs) and all(a+l<b for (a,l),(b,_) in zip(arcs,arcs[1:]+[(arcs[0][0]+n,0)]))
def prop(n,p,values=False):
    F=fac(n); pa=p**F[p]; d=n//p; Q=[q for q in F if q!=p]; b=pa
    ty=lambda i:(1 if i%n==0 else 2) if i%d==0 else (3 if i%pa==0 else 4)
    res={}
    i0=n//min(Q)+2*b
    A=[(0,b)]+[(n//q,n//q+b) for q in Q]; res['A+p34']=(A+[(i0,i0+d)],ty(0)==1 and ty(b)==3 and all(ty(u)==3==ty(v) for u,v in A[1:]) and ty(i0)==3 and ty(i0+d)==4)
    B=[(d+u,d+v) for u,v in A]; e=B[[n//q for q in [None]+Q if q].index(n//min(Q))+1][1]; j0=(e//pa+1)*pa
    tb=ty(d)==2 and ty(d+b)==4 and all(ty(u)==4==ty(v) for u,v in B[1:])
    res['B+p34']=(B+[(j0,j0+d)],tb and ty(j0)==3 and ty(j0+d)==4)
    res['B+p12']=(B+[(n-d,n)],tb and ty(n-d)==2)
    S=[(0,1)]+[(n//q,n//q+1) for q in F]; res['spike']=(S,all(u%n and v%n for u,v in S[1:]))
    return {k:flat(n,a) and t for k,(a,t) in res.items()}
c=0
for n in list(range(105,6001,2))+[15015,45045,255255,1616615,4849845]:
    if len(fac(n))>=3:
        for p in fac(n): r=prop(n,p); assert all(r.values()),(n,p,r); c+=1
print('4 odd n with omega>=3:',c,'pairs (n,p), all four pattern types flat with the right types')
bad={}
for n in range(30,6001,2):
    if len(fac(n))>=3:
        for p in fac(n):
            for k,v in prop(n,p).items():
                if not v: bad.setdefault((k,p if p<5 else '>=5'),[]).append(n)
print('  even n<=6000, failures (pattern,p): number, first n:',{k:(len(v),v[:4]) for k,v in bad.items()})
