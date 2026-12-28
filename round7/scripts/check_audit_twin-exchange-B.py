#!/usr/bin/env python3
"""Audit tests for twin-exchange-B.md and the converse in audit-of-wave7-B.md sec. 2. Stdlib. B's scripts were not opened before this was written.
 1 Theorem X, Steps 1-2 on derivation trees (toy rings, all four v* placements): the cut at the twin ring separates x- and y-data, exchanged tree has the stated exponent set
 2 Theorem X, Step 3: explicit square uu produced by one of the two exchanges, in exact integers, a,b<=4, M<=5
 3 Step 4: common zero in q Z^h, bound, integer combination of the edges (needed when the sign condition is dropped)
 4 Proposition H and the family H_t (ratios 2^t, 2^(t+1)): generic tree counting against the formula, primitivity, coverage
 5 a(ab+)+a(ab+)+ : primitive = not a square; the standard grammar has one tree per mismatch
 6 converse of the alternation criterion: witnesses of both signs"""
import itertools, random, re
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial, lcm
rnd=random.Random(11)
def prim(w): return (w+w).find(w,1)==len(w)
def blocks(w): return [len(b) for b in w.split('a')[1:]]
# ---------- 1. trees = nested lists ('name', children); 'HOLE' ring nodes explicit
def y(t): return t if isinstance(t,str) else ''.join(y(c) for c in t[1])
def ring(name,left,right,k,inner):
    t=inner
    for _ in range(k): t=(name,['b'*left,t,'b'*right])
    return (name+'top',[t])
def chain(word,off,mult,pre,last):
    """sequence of blocks l=1..M after block 1 has been opened: ring l straddles the letter a of block l+1"""
    return ('G'+pre,[ring(pre+str(l),a,b,mult[l],('mid',['b'*off[l][0]+'a'+'b'*off[l][1]])) for l,(a,b) in enumerate(word)])
def tree(d):
    v=lambda t,side: ('V',[ring('v',1,0,d['kv'],('nil',[''])),t]) if side=='L' else ('V',[t,ring('v',1,0,d['kv'],('nil',['']))])
    core=chain(d['s'],d['ox'],d['mx'],'x',None)
    tail=[core,'aa'+'b'*d['oy1']]
    if d['pos']=='in': tail=[ring('v',1,0,d['kv'],('nil',['']))]+tail if d['eps']>0 else tail+[ring('v',1,0,d['kv'],('nil',['']))]
    tw=ring('tw',1,1,d['kt'],('Nin',tail))
    top=['aa'+'b'*d['ox1']]
    if d['pos']=='out' and d['eps']>0: top.append(ring('v',1,0,d['kv'],('nil',[''])))
    top.append(tw)
    if d['pos']=='out' and d['eps']<0: top.append(ring('v',1,0,d['kv'],('nil',[''])))
    return ('S',top+[chain(d['t'],d['oy'],d['my'],'y',None)])
def cut(t):
    i=next(i for i,c in enumerate(t[1]) if not isinstance(c,str) and c[0]=='twtop'); return t[1][i],lambda s:(t[0],t[1][:i]+[s]+t[1][i+1:])
def vec(c1,word,off,mult,M,extra):
    v=[0]*M; v[0]=c1+extra
    for l,(a,b) in enumerate(word): v[l]+=a*mult[l]+off[l][0]; v[l+1]+=b*mult[l]+off[l][1]
    return v
c1=0
for _ in range(3000):
    M=rnd.randint(2,5); eps=rnd.choice((1,-1)); pos=rnd.choice(('in','out'))
    def rd():
        w=tuple((rnd.randint(1,3),rnd.randint(1,3)) for _ in range(M-1)); o=lambda:[(rnd.randint(0,2),rnd.randint(1,3)) for _ in range(M-1)]; m=lambda:[rnd.randint(0,4) for _ in range(M-1)]
        return dict(s=w,t=w,ox=o(),oy=o(),mx=m(),my=m(),ox1=rnd.randint(1,3),oy1=rnd.randint(1,3),kt=rnd.randint(0,4),kv=rnd.randint(0,4),eps=eps,pos=pos)
    d1,d2=rd(),rd(); i1,_=cut(tree(d1)); _,ctx=cut(tree(d2)); w=y(ctx(i1)); B=blocks(w)
    kv=(d1 if pos=='in' else d2)['kv']
    X=vec(d2['ox1'],d1['s'],d1['ox'],d1['mx'],M,d1['kt']+(kv if eps>0 else 0)); Y=vec(d1['oy1'],d2['t'],d2['oy'],d2['my'],M,d1['kt']+(kv if eps<0 else 0))
    assert B==[0]+X+[0]+Y; c1+=1
print('1 exchanged trees with the stated exponent vector:',c1)
# ---------- 2
def coef(word,u):
    lam=[Fr(0)]*(len(u)); carry=Fr(0)
    for l in range(len(word)-1,-1,-1):
        a,b=word[l]; lam[l]=(u[l+1]-carry)/Fr(b); carry=a*lam[l]
    return u[0]-carry,lam[:len(word)]
def KF(K,e): return factorial(K)**e
sides=[0,0]; c2=0
for _ in range(4000):
    M=rnd.randint(2,5); K=4; L=[(a,b) for a in range(1,5) for b in range(1,5)]
    s=[rnd.choice(L) for _ in range(M-1)]; t=[rnd.choice(L) for _ in range(M-1)]
    def form(w):
        f=[Fr(1)]
        for a,b in w: f.append(-f[-1]*a/b)
        return f
    if form(s)==form(t): continue
    eps=rnd.choice((1,-1)); x=[rnd.randint(1,60) for _ in range(M)]
    def base(word):  # an arbitrary point congruent to x modulo Lambda_word
        c=x[:]; c[0]+=rnd.randint(-20,20)
        for l,(a,b) in enumerate(word):
            k=rnd.randint(-10,10); c[l]+=a*k; c[l+1]+=b*k
        return c
    N=KF(K,M); w=None
    while w is None or sum(p*q for p,q in zip(form(s),w))==sum(p*q for p,q in zip(form(t),w)):
        w=[rnd.randint(1,9)]
        while len(w)<M: w.insert(0,(K+1)*w[0]+rnd.randint(0,9))
    assert min([coef(s,w)[0],coef(t,w)[0]]+coef(s,w)[1]+coef(t,w)[1])>0
    good=[]
    for S,T in((s,t),(t,s)):
        cx,cy=base(S),base(T)
        for e in range(1,60):
            u=[a+N*2**e*b for a,b in zip(x,w)]
            A,la=coef(S,[p-q for p,q in zip(u,cx)]); Bb,lb=coef(T,[p-q for p,q in zip(u,cy)])
            tw,v=(Bb,A-Bb) if eps>0 else (A,Bb-A)
            assert all(z.denominator==1 for z in la+lb+[tw,v])
            if min(la+lb+[tw,v])>=0:
                X=cx[:]; Y=cy[:]; X[0]+=tw+(v if eps>0 else 0); Y[0]+=tw+(v if eps<0 else 0)
                for l in range(M-1): X[l]+=S[l][0]*la[l]; X[l+1]+=S[l][1]*la[l]; Y[l]+=T[l][0]*lb[l]; Y[l+1]+=T[l][1]*lb[l]
                assert X==Y==u; good.append((S is s)); break
    assert good; c2+=1; sides[len(good)-1]+=1
print('2 pairs with different forms:',c2,'- diagonal point in exactly one / in both exchanges:',sides)
# ---------- 3
def nullvec(rows,h):
    A=[r[:] for r in rows]; piv=[]; r=0
    for c in range(h):
        i=next((i for i in range(r,len(A)) if A[i][c]!=0),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]; A[r]=[z/A[r][c] for z in A[r]]
        for j in range(len(A)):
            if j!=r: f=A[j][c]; A[j]=[p-f*q for p,q in zip(A[j],A[r])]
        piv.append(c); r+=1
    fr=next(c for c in range(h) if c not in piv); v=[Fr(0)]*h; v[fr]=Fr(1)
    for i,c in enumerate(piv): v[c]=-A[i][fr]
    m=1
    for z in v: m=lcm(m,z.denominator)
    return [int(z*m) for z in v]
def form(w):
    f=[Fr(1)]
    for a,b in w: f.append(-f[-1]*a/b)
    return f
for h,K in((3,3),(5,3),(5,4)):
    for _ in range(300):
        W=[[(rnd.randint(1,K),rnd.randint(1,K)) for _ in range(h+1)] for _ in range(h-1)]
        eta=nullvec([form(w)[:h] for w in W],h); assert any(eta)
        assert max(map(abs,eta))<=factorial(h-1)*K**((h-1)**2)
        d=[KF(K,h-1)*z for z in eta]+[0,0]
        for w in W:
            r,lam=coef(w,d); assert r==0 and all(z.denominator==1 for z in lam)
print('3 common zeros: 900 systems ok')
# ---------- 4. generic tree counter
def counter(rules,start):
    def cnt(w):
        N=len(w)
        @lru_cache(None)
        def nt(A,i,j): return sum(seq(tuple(r),0,i,j) for r in rules[A])
        @lru_cache(None)
        def seq(r,k,i,j):
            if k==len(r): return int(i==j)
            c=r[k]
            if c in rules:
                if k==len(r)-1: return nt(c,i,j)
                return sum(v*seq(r,k+1,m,j) for m in range(i+1,j+1) for v in [nt(c,i,m)] if v) + (seq(r,k+1,i,j) if c=="G" else 0)   # only G is nullable
            return seq(r,k+1,i+1,j) if i<j and w[i]==c else 0
        return nt(start,0,N)
    return cnt
def gramH(t):
    q=2**t; half=q//2; R={'S':['aabNG'],'N':['bNb','PGaab','GaabP'],'P':['bP','b'],'G':['','EG','IG'],'E':['bE'+'b'*q],'I':['bI'+'b'*(2*q)]}
    if t==1: d1=[1]; d2=[0,2]
    else: d1=list(range(half,q)); d2=[z for z in range(2*q) if z%q<half]
    R['E']+=['ab'+'b'*z for z in d1]; R['I']+=['ab'+'b'*z for z in d2]; return R,d1
def hval(x,t,d1):
    q=2**t; lam=0; w=[]
    for l in range(len(x)-1,-1,-1):
        v=x[l]-1-lam
        if v<0: return None
        if l==0: return v,tuple(w[::-1])
        r=q if v%q in d1 else 2*q; lam=v//r; w.append(r)
def word(x,yy): return 'a'+''.join('a'+'b'*v for v in x)+'a'+''.join('a'+'b'*v for v in yy)
for t in(1,2):
    R,d1=gramH(t); C=counter(R,'S'); tot=acc=0
    test=[(x,z) for a in(1,2) for b in(1,2) for x in itertools.product(range(1,6),repeat=a) for z in itertools.product(range(1,6),repeat=b)]
    test+=[(tuple(rnd.randint(1,7) for _ in range(3)),tuple(rnd.randint(1,7) for _ in range(rnd.choice((2,3))))) for _ in range(150)]
    for x,z in test:
        a,b=hval(x,t,d1),hval(z,t,d1); e=int(a is not None and b is not None and a[0]!=b[0]); w=word(x,z); assert C(w)==e,(x,z); assert not e or prim(w); tot+=1; acc+=e
    for n in range(1,11):
        for l in itertools.product('ab',repeat=n):
            w=''.join(l); c=C(w)
            if c: assert c==1 and re.fullmatch('a(ab+)+a(ab+)+',w) and prim(w)
    out=[]
    for M,Rr in((2,6),(3,4)):
        S=[hval(x,t,d1) for x in itertools.product(range(Rr,2*Rr),repeat=M)]; assert None not in S
        c=sum(a[0]!=b[0] for a in S for b in S); assert c>=(1-1/Rr)*len(S)**2; out.append((M,Rr,len(S)**2,c,len({a[1] for a in S})))
    print('4 H_%d: words'%t,tot,'accepted',acc,'one tree each; shells (M,R,points,covered,words seen):',out)
# ---------- 5
NS={'S':['AB','BA'],'A':['XAX','a'],'B':['XBX','b'],'X':['a','b']}; C=counter(NS,'S'); k=0
for n in range(4,16):
    for l in itertools.product('ab',repeat=n-3):
        w='aab'+''.join(l)
        if re.fullmatch('a(ab+)+a(ab+)+',w):
            sq=n%2==0 and w[:n//2]==w[n//2:]; assert prim(w)==(not sq); k+=1
            if n%2==0 and n<=12: assert C(w)==sum(w[i]!=w[i+n//2] for i in range(n//2))
print('5 words of a(ab+)+a(ab+)+ up to length 15:',k,'primitive = non-square; trees = mismatches (length <= 12)')
# ---------- 6
def Ts(r,u):
    T=[Fr(u[-1])]
    for l in range(len(r)-1,-1,-1): T.insert(0,u[l]-T[0]/r[l])
    return T
def witness(s,t,i,j,large):
    M=len(s)+1; u=[None]*M; Tsn=Ttn=None
    for l in range(M-1,-1,-1):      # u[l] is the coordinate l+1; ratio index l-1 is applied after it
        cs=Tsn/s[l] if l<M-1 else Fr(0); ct=Ttn/t[l] if l<M-1 else Fr(0)
        m=max(cs,ct)
        if l==j+1 or l==0: m+=10**6*(1+m)
        elif l==i+1 and large: m+=10**6*(1+m)
        u[l]=m; Tsn,Ttn=m-cs,m-ct
    return u
def alt(s,t):
    g={(1 if a>b else -1)*(-1)**l for l,(a,b) in enumerate(zip(s,t)) if a!=b}; return len(g)==1
na=nb=0
pairs=[(s,t) for M in(3,4) for s in itertools.product((2,3,5),repeat=M-1) for t in itertools.product((2,3,5),repeat=M-1) if s!=t]
pairs+=[(tuple(Fr(rnd.randint(1,9),rnd.randint(1,9)) for _ in range(6)),)*1+(tuple(Fr(rnd.randint(1,9),rnd.randint(1,9)) for _ in range(6)),) for _ in range(500)]
for s,t in pairs:
    if s==t: continue
    if alt(s,t): na+=1; continue
    D=[l for l in range(len(s)) if s[l]!=t[l]]
    g=lambda l:(s[l]>t[l])==(l%2==0)
    i,j=next((i,j) for i,j in zip(D,D[1:]) if g(i)!=g(j))
    sg=set()
    for lg in(False,True):
        u=witness(s,t,i,j,lg); a,b=Ts(s,u),Ts(t,u); assert min(a+b)>=0; d=a[0]-b[0]; assert d!=0; sg.add(d>0)
    assert len(sg)==2,(s,t); nb+=1
print('6 non-alternating pairs with witnesses of both signs:',nb,'(alternating pairs skipped:',na,')')
