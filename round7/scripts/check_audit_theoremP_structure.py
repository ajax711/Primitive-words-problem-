#!/usr/bin/env python3
"""Audit of Theorem P, grammar side.  Random CNF grammars x D_n (DFA of (ab*)^n).
If every nontrivial SCC is a simple ring with uniquely derivable side children, check
  amb(w) = sum_sigma P_sigma(exp w - c_sigma)   (Lemma 3P)  on all exponent vectors in a box,
plus pair support, laminarity, ||v||<=K2, ||c||<=(2n-1)hK1, #C-paths <= 3nK.
Otherwise take two first-return contexts and check amb >= 2^N on the 12/21 word.
Independent of round2/scripts/recon_checks.py.  Runtime about 1 min.  Stdlib only."""
import random, itertools, sys
from functools import lru_cache
from collections import Counter, defaultdict
sys.setrecursionlimit(10000)
def product(rules,n,S=0):
    # rules: list of (A,B,C) or (A,'a'/'b'); annotated by D_n states 0..n
    R=defaultdict(set)
    for r in rules:
        if len(r)==2:
            if r[1]=='a':
                for i in range(n): R[(i,r[0],i+1)].add('a')
            else:
                for i in range(1,n+1): R[(i,r[0],i)].add('b')
        else:
            for i in range(n+1):
                for j in range(i,n+1):
                    for k in range(j,n+1): R[(i,r[0],k)].add(((i,r[1],j),(j,r[2],k)))
    prod=set(); ch=True
    while ch:
        ch=False
        for X in R:
            if X not in prod and any(b in('a','b') or (b[0] in prod and b[1] in prod) for b in R[X]):
                prod.add(X); ch=True
    R={X:[b for b in R[X] if b in('a','b') or (b[0] in prod and b[1] in prod)] for X in prod}
    st=(0,S,n)
    if st not in R: return None,None
    seen={st}; q=[st]
    while q:
        X=q.pop()
        for b in R[X]:
            if b not in('a','b'):
                for Y in b:
                    if Y not in seen: seen.add(Y); q.append(Y)
    return {X:sorted(R[X],key=str) for X in seen},st
def reach(R):
    adj={X:{Y for b in R[X] if b not in('a','b') for Y in b} for X in R}
    rc={}
    for X in R:
        s=set(); q=list(adj[X])
        while q:
            Y=q.pop()
            if Y not in s: s.add(Y); q+=adj[Y]
        rc[X]=s
    return rc
def counter(R):
    @lru_cache(None)
    def cnt(X,w):
        if len(w)==1: return sum(b==w for b in R[X])
        t=0
        for b in R[X]:
            if b in('a','b'): continue
            for i in range(1,len(w)):
                l=cnt(b[0],w[:i])
                if l: t+=l*cnt(b[1],w[i:])
        return t
    return cnt
word=lambda e:''.join('a'+'b'*x for x in e)
class Big(Exception): pass
def analyse(R,st,n,nv,B):
    rc=reach(R); non={X for X in R if X in rc[X]}
    same=lambda X,Y:Y in rc[X] and X in rc[Y]
    ringrule={}
    @lru_cache(None)
    def ntrees(X): # number of derivation trees, inf if X reaches a cycle
        if X in non or rc[X]&non: return float('inf')
        return sum(1 if b in('a','b') else ntrees(b[0])*ntrees(b[1]) for b in R[X])
    for X in non:
        ins=[b for b in R[X] if b not in('a','b') and (same(X,b[0]) or same(X,b[1]))]
        for b in ins:
            if same(X,b[0]) and same(X,b[1]):
                assert X[0]==X[2]  # both children in the SCC: L(X) has no a (step (a))
                return ('branch',X)
        if len(ins)!=1: return ('two',X)
        b=ins[0]; side=b[1] if same(X,b[0]) else b[0]
        if ntrees(side)!=1: return ('two',X)
        ringrule[X]=(b[0],side,1) if same(X,b[0]) else (b[1],side,0)
    @lru_cache(None)
    def blen(Z): # yield length of the unique side tree
        b=R[Z][0]
        return 1 if b=='b' else blen(b[0])+blen(b[1])
    h=nv; K1=2**(h-1); K2=h*K1; K=2*K2
    def vec(X):
        v=[0]*(n+1); Y=X; l=0
        while True:
            Z,s,side=ringrule[Y]; v[s[0]]+=blen(s); l+=1
            assert s[0]==s[2]==(Y[2] if side else Y[0])
            Y=Z
            if Y==X: break
        assert l<=h and sum(v)<=K2 and all(v[i]==0 for i in range(n+1) if i not in (X[0],X[2]))
        return tuple(v[1:])
    add=lambda c,d:tuple(x+y for x,y in zip(c,d)); zero=(0,)*n
    budget=[0]
    def gen(X,path,parent): # skeletons = trees without a repeated nonterminal on a path
        P=()
        if X in non and not(parent and same(X,parent)): P=(((X[0],X[2]),vec(X)),)
        out=[]
        for b in R[X]:
            if b=='a': out.append((zero,P))
            elif b=='b': out.append((tuple(int(i==X[0]-1) for i in range(n)),P))
            else:
                if b[0] in path or b[1] in path or X in b: continue
                L=gen(b[0],path|{X},X)
                if not L: continue
                for c2,p2 in gen(b[1],path|{X},X):
                    for c1,p1 in L:
                        out.append((add(c1,c2),P+p1+p2)); budget[0]+=1
                        if budget[0]>20000: raise Big
        return out
    sk=gen(st,frozenset(),None)
    for c,p in sk:
        assert sum(c)<=(2*n-1)*h*K1 and len(p)<=3*n*K
        for (s,t),_ in p:
            for (u,v),_ in p: assert not(s<u<t<v)
    cnt=counter(R)
    def P(V,u):
        if min(u)<0: return 0
        if not V: return int(not any(u))
        return sum(P(V[1:],tuple(x-q*y for x,y in zip(u,V[0]))) for q in range(sum(u)+1) if all(x>=q*y for x,y in zip(u,V[0])))
    mx=0
    for e in itertools.product(range(B+1),repeat=n):
        a=cnt(st,word(e)); s=sum(P([v for _,v in p],tuple(x-y for x,y in zip(e,c))) for c,p in sk)
        assert a==s,(R,e,a,s); mx=max(mx,a)
    return ('ok',len(sk),max((len(p) for _,p in sk),default=0),mx)
def twocontexts(R,st,X):
    """two distinct first-return contexts at X as (left b's, right b's); then test the 2^N claim"""
    rc=reach(R)
    best={}; ch=True
    while ch:
        ch=False
        for Z in R:
            for b in R[Z]:
                w=b if b in('a','b') else (best[b[0]]+best[b[1]] if b[0] in best and b[1] in best else None)
                if w is not None and (Z not in best or len(w)<len(best[Z])): best[Z]=w; ch=True
    # enumerate first-return contexts breadth first; side children: up to 2 different trees by yield word count
    def yields(Z,lim=6):
        s=[]
        for l in range(1,lim):
            c=cnt(Z,'b'*l)
            s+=[l]*min(c,2)
            if len(s)>=2: break
        return s[:2]
    cnt=counter(R); ctx=[]; q=[(X,0,0)]
    for _ in range(12):
        nq=[]
        for Y,p,r in q:
            for b in R[Y]:
                if b in('a','b'): continue
                for k in (0,1):
                    Z,s=b[k],b[1-k]
                    if X==Z or X in rc[Z]:
                        if s[0]!=s[2]: continue
                        for l in yields(s):
                            z=(Z,p+(l if k else 0),r+(0 if k else l))
                            (ctx if Z==X else nq).append(z)
        q=nq[:200]
        if len(ctx)>=2: break
    if len(ctx)<2: return None
    (_,p1,q1),(_,p2,q2)=ctx[:2]
    # outer context: word u X v
    out={st:('','')}; Q=[st]
    while Q:
        Y=Q.pop(0)
        for b in R[Y]:
            if b in('a','b'): continue
            for k in(0,1):
                if b[k] not in out:
                    l,r=out[Y]; out[b[k]]=(l+(best[b[0]] if k else ''),(best[b[1]] if not k else '')+r); Q.append(b[k])
    l,r=out[X]; res=[]
    for N in (1,2,3):
        w=l+'b'*(N*(p1+p2))+best[X]+'b'*(N*(q1+q2))+r
        if len(w)>60: break
        c=cnt(st,w); assert c>=2**N,(R,X,w,c); res.append(c)
    return res
if __name__=='__main__':
    rnd=random.Random(20261227); st_=Counter(); maxsk=maxp=0; tested2=0; dep=0
    while st_['ok']<400 or tested2<150:
        nv=rnd.randint(2,5); rules={(rnd.randrange(nv),'a'),(rnd.randrange(nv),'b')}
        for _ in range(rnd.randint(2,6)): rules.add((rnd.randrange(nv),rnd.randrange(nv),rnd.randrange(nv)))
        n=rnd.choice([2,2,3,4]); R,s=product(sorted(rules,key=str),n)
        if not R or not any(X in reach(R)[X] for X in R): st_['trivial']+=1; continue
        try: r=analyse(R,s,n,nv,{2:6,3:4,4:2}[n])
        except Big: st_['big']+=1; continue
        st_[r[0]]+=1
        if r[0]=='ok': maxsk=max(maxsk,r[1]); maxp=max(maxp,r[2]); dep+=r[2]>n
        elif r[0]=='two':
            t=twocontexts(R,s,r[1])
            if t: tested2+=1
    print('Lemma 3P formula verified on',st_['ok'],'ring-structured slice grammars; max #skeletons',maxsk,'max #C-paths',maxp,'(more C-paths than n:',dep,')')
    print('2^N claim verified on',tested2,'grammars with two first-return contexts; other counts',dict(st_))
