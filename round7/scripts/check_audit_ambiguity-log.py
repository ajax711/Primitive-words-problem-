#!/usr/bin/env python3
"""Independent audit tests for round7/reports/ambiguity-log.md (written without reading C's script). Stdlib.
 A  forked case: 12/21 words give different trees; arbitrary distinct context words need not
 B  Lemmas 8-10 for random single pieces with exact membership, M=2 (and M=1,3): empty when W not in span S,
    dependence only on the class mod Z S', #distinct columns <= tau*#values <= M B K^(2M-1) (or |det|)
 C  whole argument on covers: crossing order (true) and nested order (control: ply 1, argument must break)
 D  Lemma 6 count (exact, M=2), Lemma 7 (random lists)
 E  a real CNF grammar for the non-squares, times D_m, m=3: Section 3, (3.1), Prop. 4, (5.1)"""
import random, itertools, sys, os, time
from fractions import Fraction as Fr
from math import gcd
from collections import Counter, defaultdict
from functools import lru_cache
sys.setrecursionlimit(100000)
rnd=random.Random(99)
def ech(A):
    A=[[Fr(x) for x in r] for r in A]; p=[]; r=0
    for c in range(len(A[0]) if A else 0):
        i=next((i for i in range(r,len(A)) if A[i][c]!=0),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]; d=A[r][c]; A[r]=[x/d for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]!=0: f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        p.append(c); r+=1
    return A[:r],p
rank=lambda A:len(ech(A)[1])
def rkmod(A,p=2**61-1):
    A=[[x%p for x in r] for r in A]; r=0
    for c in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][c]),None)
        if i is None: continue
        A[r],A[i]=A[i],A[r]; iv=pow(A[r][c],-1,p); A[r]=[x*iv%p for x in A[r]]
        for i in range(r+1,len(A)):
            f=A[i][c]
            if f: A[i]=[(x-f*y)%p for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r
def det(M):
    n=len(M)
    if n==0: return 1
    if n==1: return M[0][0]
    return sum((-1)**j*M[0][j]*det([r[:j]+r[j+1:] for r in M[1:]]) for j in range(n) if M[0][j])
def solve(S,u): # coordinates of u in independent list S, or None
    d=len(u); E,p=ech([[v[i] for v in S]+[u[i]] for i in range(d)])
    if len(S) in p: return None
    return [r[-1] for r in E]
# ---------- A
def fill(word,T):
    for side,U in reversed(word): T=(T,U) if side==0 else (U,T)
    return T
def rt(k): return 'b' if k==1 else (lambda i:(rt(i),rt(k-i)))(rnd.randint(1,k-1))
nc=0; coll=0
for _ in range(20000):
    k1=[(rnd.randint(0,1),rt(rnd.randint(1,3))) for _ in range(rnd.randint(1,3))]
    k2=[(rnd.randint(0,1),rt(rnd.randint(1,3))) for _ in range(rnd.randint(1,3))]
    T=rt(rnd.randint(1,4))
    if len(k1)==len(k2) and k1!=k2 and fill(k1,T)==fill(k2,T): coll+=1
    if k1+k2==k2+k1: continue
    P=(k1+k2,k2+k1); s={fill(sum((P[i] for i in e),[]),T) for e in itertools.product((0,1),repeat=3)}
    assert len(s)==8; nc+=1
print('A ok: 12/21 families',nc,'; pairs of distinct contexts with equal filled tree (so the step needs an argument):',coll)
# ---------- B
def cross(a,b): (s,t),(u,v)=a,b; return s<u<t<v or u<s<v<t
def family(M,k,K):
    d=2*M; F=[];S=[]
    for _ in range(12*k):
        p=(lambda a,b:(min(a,b),max(a,b)))(rnd.randrange(d),rnd.randrange(d))
        if any(cross(p,q) for q in F): continue
        v=[0]*d
        if p[0]==p[1]: v[p[0]]=rnd.randint(1,K)
        else: v[p[0]]=rnd.randint(1,K-1); v[p[1]]=rnd.randint(1,K-v[p[0]])
        if rank(S+[v])==len(S)+1: S.append(v); F.append(p)
        if len(S)==k: break
    return S
def randS(M,K):
    d=2*M
    return family(M,rnd.choice([d,d,d-1,d-1,max(1,d-2)]),K)
st=Counter(); tight=Fr(0)
def testpiece(M,K,B,S,c,kap):
    d=2*M; W=[[int(j in(i,i+M)) for j in range(d)] for i in range(M)]; H=K**d; C1=sum(c)
    beta=H*(2*M*B+C1)+kap*H
    inW=all(solve(S,w) is not None for w in W)
    # generic omega for the forms of this S (n_v on W, or some functional vanishing on S): retry until |form|>beta
    rows=range(d); forms=[]
    if inW:
        J=next(J for J in itertools.combinations(rows,len(S)) if det([[v[i] for v in S] for i in J]))
        Del=det([[v[i] for v in S] for i in J])
        for k in range(len(S)):
            f=[0]*d
            for a,i in enumerate(J):
                f[i]=(-1)**(a+k)*det([[S[q][x] for q in range(len(S)) if q!=k] for x in J if x!=i])
            for q in range(len(S)): assert sum(x*y for x,y in zip(f,S[q]))==(Del if q==k else 0)
            forms.append(f)
    else:
        w=next(w for w in W if solve(S,w) is None); T=S+[w]
        J=next(J for J in itertools.combinations(rows,len(T)) if det([[v[i] for v in T] for i in J])); f=[0]*d
        for a,i in enumerate(J): f[i]=(-1)**(a+len(S))*det([[v[x] for v in S] for x in J if x!=i])
        forms=[f]
    assert all(abs(x)<=H for f in forms for x in f)
    act=[f for f in forms if any(f[i]+f[i+M] for i in range(M))]
    while True:
        om=[rnd.randint(1,8*(2*beta+1)) for _ in range(M)]
        if all(abs(sum((f[i]+f[i+M])*om[i] for i in range(M)))>beta for f in act): break
    box=list(itertools.product(range(B),repeat=M)); F={}
    # affine solve: precompute coordinates of basis directions
    for h in box:
        for de in box:
            z=[om[i]+h[i] for i in range(M)]+[om[i]+de[i] for i in range(M)]
            a=solve(S,[x-y for x,y in zip(z,c)])
            F[h,de]=int(a is not None and all(x.denominator==1 and x>=kap for x in a))
    hit=any(F.values())
    if not inW: assert not hit; st['W not in span: box missed']+=1; return
    if not hit: st['W in span, box missed']+=1; return
    n=[any(solve(S,w)[k]!=0 for w in W) for k in range(len(S))]; S1=[v for v,x in zip(S,n) if x]
    assert len(S1)>=d-1
    cl=[]; rep=[]
    for de in box:
        for r in rep:
            a=solve(S1,[0]*M+[x-y for x,y in zip(de,r)])
            if a is not None and all(x.denominator==1 for x in a): cl.append(rep.index(r)); break
        else: cl.append(len(rep)); rep.append(de)
    col=[tuple(F[h,de] for h in box) for de in box]
    for i in range(len(box)):
        for j in range(i): assert cl[i]!=cl[j] or col[i]==col[j]
    if len(S1)==d: bound=abs(det(S1)); assert bound<=K**d; st['rank 2M']+=1
    else:
        mi=[(-1)**i*det([[v[x] for x in range(d) if x!=i] for v in S1]) for i in range(d)]
        assert all(sum(a*b for a,b in zip(mi,v))==0 for v in S1)
        assert max(map(abs,mi))<=K**(d-1); bound=M*B*max(map(abs,mi)); st['rank 2M-1'+(' (S larger)' if len(S)>len(S1) else '')]+=1
    assert len(rep)<=bound; assert rkmod(col)<=len(set(col))<=len(rep); st['nonconstant']+=len(set(sum(col,())))>1
for M,K,B,num in((1,3,6,150),(2,3,3,1500),(2,4,4,60),(3,2,2,30)):
    done=0
    while done<num:
        S=randS(M,K)
        if len(S)<2*M-2 or not S: continue
        # small offsets; put c into a random position so that the lattice condition can be met
        testpiece(M,K,B,S,[rnd.randint(0,4) for _ in range(2*M)],rnd.randint(0,5)); done+=1
print('B ok',dict(st))
# ---------- C  covers of {x != y}
def cover(M,B,nested):
    box=list(itertools.product(range(B),repeat=M))
    if nested: f=lambda h,d:int(h!=d)                                   # first (outermost) mismatch: one piece family
    else: f=lambda h,d:sum(a!=b for a,b in zip(h,d))                     # exists i: x_i != y_i
    F=[[f(h,d) for d in box] for h in box]; p=max(map(max,F)); prod=1
    P=2**61-1
    for k in range(1,p+1): prod*=rkmod([[(1-x*pow(k,-1,P))%P for x in r] for r in F])
    return p,rkmod(F),prod,B**M
for M,B in((1,5),(2,4),(2,6),(3,3)):
    for nested in(0,1):
        p,r,prod,full=cover(M,B,nested); assert prod>=full
        if nested: assert p==1 and r>=full-1
        else: assert r<=1+M*(B-1)
        print('C  M',M,'B',B,'nested' if nested else 'crossing','ply',p,'rank F',r,'prod of ranks',prod,'>= B^M',full)
# control: in the nested order the family {e_xi+e_yi} is non-crossing, contains W and has only M members
M=4; pos={('x',i):i for i in range(M)}; pos.update({('y',i):2*M-1-i for i in range(M)})
E=[tuple(sorted((pos['x',i],pos['y',i]))) for i in range(M)]; assert not any(cross(a,b) for a in E for b in E)
E2=[(i,i+M) for i in range(M)]; assert all(cross(a,b) for a in E2 for b in E2 if a!=b)
print('C ok: nested control violates Lemma 5 (|S|=M), as it must; crossing order does not')
# ---------- D
def I_count(M,K):
    d=2*M; vec=[]
    for i in range(d):
        for a in range(1,K+1): v=[0]*d; v[i]=a; vec.append(((i,i),v))
        for j in range(i+1,d):
            for a in range(1,K):
                for b in range(1,K-a+1): v=[0]*d; v[i]=a; v[j]=b; vec.append(((i,j),v))
    tot=0
    def go(k,S,F):
        nonlocal tot; tot+=1
        for q in range(k,len(vec)):
            p,v=vec[q]
            if any(cross(p,x) for x in F) or rank(S+[v])<=len(S): continue
            W=[[int(j in(i,i+M)) for j in range(d)] for i in range(M)]
            if len(S)+1<d-1: assert rank(S+[v]+W)>len(S)+1
            go(q+1,S+[v],F+[p])
    go(0,[],[]); return tot
for K in(2,3): t=I_count(2,K); assert t<=(16*K**24)**2; print('D |I| for M=2, K =',K,':',t,'(Lemma 5 checked on all)')
for _ in range(3000):
    d=4;K=3; V=[rnd.choice(family(2,3,K)) for _ in range(rnd.randint(2,7))]; kap=K**d
    q=[rnd.choice([rnd.randint(0,3*kap),rnd.randint(kap,9*kap)]) for _ in V]; tgt=[sum(a*v[i] for a,v in zip(q,V)) for i in range(d)]; steps=0
    while True:
        h=[i for i in range(len(V)) if q[i]>=kap]
        T=next((T for s in range(2,len(h)+1) for T in itertools.combinations(h,s) if rank([V[i] for i in T])<s),None)
        if T is None: break
        base=[V[i] for i in T[1:]]; J=next(J for J in itertools.combinations(range(d),len(base)) if det([[v[x] for x in J] for v in base]))
        r=[(-1)**k*det([[V[i][x] for x in J] for i in T if i!=T[k]]) for k in range(len(T))]
        assert all(sum(r[k]*V[i][x] for k,i in enumerate(T))==0 for x in range(d)) and max(map(abs,r))<=kap and max(r)>0
        j=min(q[i]//r[k] for k,i in enumerate(T) if r[k]>0)
        for k,i in enumerate(T): q[i]-=j*r[k]
        assert min(q)>=0; h2=[i for i in range(len(V)) if q[i]>=kap]; assert set(h2)<set(h); steps+=1
    assert tgt==[sum(a*v[i] for a,v in zip(q,V)) for i in range(d)]
print('D ok: Lemma 7 on 3000 lists')
# ---------- E   non-squares: S -> AB | BA | odd ; here n b's arbitrary, language = {w : w != uu}
def gram():
    # CNF: A = words of odd length with middle a, B with middle b; X = any letter
    return {'S':[('A','B'),('B','A'),'a','b',('A1','X'),('B1','X')],'A':['a',('A1','X')],'A1':[('X','A')],'B':['b',('B1','X')],'B1':[('X','B')],'X':['a','b']}
def dm(m):
    n=2*m; d={('z','a'):('al',1)}
    for i in range(1,n+1):
        if i not in(1,m+1): d[('al',i),'b']=('be',i); d[('be',i),'b']=('be',i)
        if i<n: d[(('al',i) if i in(1,m+1) else ('be',i)),'a']=('al',i+1)
    return d,('be',n)
ab=lambda p:0 if p=='z' else p[1]
def E_test(m,mx):
    G=gram(); g=len(G); d,fin=dm(m); Q={'z'}|set(d.values()); n=2*m; R=defaultdict(set); ch=True
    by=defaultdict(set)
    while ch:
        ch=False
        for A in G:
            for b in G[A]:
                new=[((p,A,q),b) for (p,l),q in d.items() if l==b] if isinstance(b,str) else [((p,A,q),((p,b[0],r),(r,b[1],q))) for (p,r) in by[b[0]] for (r2,q) in by[b[1]] if r2==r]
                for X,rhs in new:
                    if rhs not in R[X]: R[X].add(rhs); by[A].add((X[0],X[2])); ch=True
    s0=('z','S',fin); seen={s0}; st=[s0]
    while st:
        for b in R[st.pop()]:
            if not isinstance(b,str):
                for Y in b:
                    if Y not in seen: seen.add(Y); st.append(Y)
    R={X:sorted(R[X],key=str) for X in seen}
    adj={X:{Y for b in R[X] if not isinstance(b,str) for Y in b} for X in R}; rc={}
    for X in R:
        s=set(); q=list(adj[X])
        while q:
            Y=q.pop()
            if Y not in s: s.add(Y); q+=adj[Y]
        rc[X]=s
    non={X for X in R if X in rc[X]}; same=lambda X,Y:Y in rc[X] and X in rc[Y]
    @lru_cache(None)
    def nt(X): return float('inf') if X in non or rc[X]&non else sum(1 if isinstance(b,str) else nt(b[0])*nt(b[1]) for b in R[X])
    @lru_cache(None)
    def ln(X): b=R[X][0]; return 1 if isinstance(b,str) else ln(b[0])+ln(b[1])
    step={}
    for X in non:
        c=[(b,k) for b in R[X] if not isinstance(b,str) for k in(0,1) if same(X,b[k])]
        assert len(c)==1; b,k=c[0]; assert nt(b[1-k])==1 and b[k][0]==X[0] and b[k][2]==X[2]; step[X]=(b[k],b[1-k])
    K=g*2**(g-1)+1
    def turn(X):
        v=[0]*(n+1); Y=X; l=0
        while l==0 or Y!=X: Z,s=step[Y]; assert s[0]==s[2] and s[0][0]=='be'; v[ab(s[0])]+=ln(s); Y=Z; l+=1
        assert l<=g and 0<sum(v)<=K; return tuple(v[i] for i in range(1,n+1) if i not in(1,m+1))
    zero=(0,)*(n-2); idx={i:k for k,i in enumerate(i for i in range(1,n+1) if i not in(1,m+1))}
    unit=lambda i:tuple(int(k==idx[i]) for k in range(n-2)); add=lambda a,b:tuple(x+y for x,y in zip(a,b))
    @lru_cache(None)
    def sk(X,top): # skeletons below X; top: number of ring steps already used on the current ring path
        P=() if X not in non or top>0 else (turn(X),); rl=len([Y for Y in non if same(X,Y)]) if X in non else 0; o=[]
        for b in R[X]:
            if isinstance(b,str): o.append((unit(ab(X[2])) if b=='b' else zero,P)); continue
            t=[0,0]; ok=True
            for k in(0,1):
                if X in non and same(X,b[k]):
                    t[k]=top+1; ok=ok and top+1<rl
            if not ok: continue
            for c1,p1 in sk(b[0],t[0]):
                for c2,p2 in sk(b[1],t[1]): o.append((add(c1,c2),P+p1+p2))
        return o
    SK=sk(s0,0); C0=n*g*2**(2*g+2)
    @lru_cache(None)
    def cnt(X,w):
        if len(w)==1: return sum(b==w for b in R[X])
        return sum(cnt(b[0],w[:i])*cnt(b[1],w[i:]) for b in R[X] if not isinstance(b,str) for i in range(1,len(w)))
    kap=0
    for c,V in SK:
        assert sum(c)<=C0
        sp=[(min(i for i,x in enumerate(v) if x),max(i for i,x in enumerate(v) if x)) for v in V]
        assert all(sum(x>0 for x in v)<=2 for v in V) and not any(cross(a,b) for a in sp for b in sp)
    kap=3; tot=0; M=m-1; mxamb=mxF=0
    def reps(V,u):
        if not V: 
            if not any(u): yield ()
            return
        v=V[0]; j=0
        while min(u)>=0:
            for r in reps(V[1:],u): yield (j,)+r
            u=tuple(a-b for a,b in zip(u,v)); j+=1
    for z in itertools.product(range(1,mx+1),repeat=2*M):
        w='a'+''.join('a'+'b'*i for i in z[:M])+'a'+''.join('a'+'b'*i for i in z[M:]); a=cnt(s0,w); t=F=0
        for c,V in SK:
            u=tuple(x-y for x,y in zip(z,c))
            if min(u)<0: continue
            for q in reps(V,u):
                t+=1; hv=[v for v,k in zip(V,q) if k>=kap]; F+=not hv or rank(hv)==len(hv)
        assert a==t and F<=a and (F==0)==(z[:M]==z[M:]); tot+=1; mxamb=max(mxamb,a); mxF=max(mxF,F)
    print('E ok: m',m,'nonterminals of G_m',len(R),'rings',len(non),'skeletons',len(SK),'points',tot,'max amb',mxamb,'max F',mxF)
E_test(3,5)
print('all ok')
