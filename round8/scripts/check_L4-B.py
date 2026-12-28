#!/usr/bin/env python3
"""Corollary L4 check (agent B): flatness of A+p34, B+p34 for omega(n)>=4, and coverage of all 70 order types of F(n,p)
by {A+p34, B+p34, nested N(p), spike, B+p12 when flat} for even n. Usage: python3 check_L4-B.py [LIMIT] (default 3000; 20000 takes ~3 min)."""
import itertools, sys
def fac(n):
    f={};q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=1
    return f
def sg(a): return (a>0)-(a<0)
def laminar(chords,n):
    # chords: list of (lo,hi) with 0<=lo<hi (linear, may exceed n -> wrap not allowed here)
    pts=[p%n for c in chords for p in c]
    if len(set(pts))!=len(pts): return False
    for (a,b),(c,d) in itertools.combinations(chords,2):
        # map to cyclic arcs; test crossing on the cycle
        def inside(x,lo,hi): return (x-lo)%n < (hi-lo)%n and x%n!=lo%n
        if inside(c,a,b)!=inside(d,a,b): return False
    return True
def orders():
    out=set()
    for u in itertools.product(range(4),repeat=4):
        # normalize to weak order
        vals=sorted(set(u)); out.add(tuple(vals.index(t) for t in u))
    return sorted(out)
def check(n,p):
    f=fac(n); a=f[p]; pa=p**a; d=n//p; qs=[q for q in f if q!=p]; m=min(qs)
    def ty(i):
        i%=n
        if i==0: return 1
        if i%d==0: return 2
        if i%pa==0: return 3
        return 4
    pats=[]
    # D's patterns, beta=pa
    A=[(0,pa)]+[(n//q,n//q+pa) for q in qs]
    i0=n//m+2*pa; pA=(i0,i0+d)
    B=[(d+x,d+y) for x,y in A]
    i0b=d+n//m+pa+1
    while i0b%pa: i0b+=1
    pB=(i0b,i0b+d)
    spike=[(0,1)]+[(n//q,n//q+1) for q in f]
    for name,anch,pc in (('A+p34',A,pA),('B+p34',B,pB),('B+p12',B,(n-d,n)),('spike',spike,None)):
        chords=anch+([pc] if pc else [])
        if laminar(chords,n): pats.append((name,anch,pc))
    # nested N(p): anchor (0,d), partners {n/q, d-n/q}
    anch=[(0,d)]+[(n//q,d-n//q) for q in qs]
    ok=laminar([(min(x,y),max(x,y)) for x,y in anch],n)
    if ok: pats.append(('nested',anch,None))
    miss=[]
    for u in orders():
        x=lambda i: u[ty(i)-1]
        # primitive?
        prim=(u[0]!=u[2] or u[1]!=u[3]) and (u[0]!=u[1] or u[2]!=u[3])
        if not prim: continue
        hit=False
        for name,anch,pc in pats:
            s0=sg(x(anch[0][0])-x(anch[0][1]))
            if s0==0: continue
            if all(sg(x(i)-x(j))!=s0 for i,j in anch[1:]) and (pc is None or x(pc[0])!=x(pc[1])):
                hit=True;break
        if not hit: miss.append(u)
    return [p[0] for p in pats],miss
LIMIT=int(sys.argv[1]) if len(sys.argv)>1 else 3000
bad=[]
for n in range(6,LIMIT+1,2):
    f=fac(n)
    if len(f)<3: continue
    for p in f:
        names,miss=check(n,p)
        if miss: bad.append((n,p,names,len(miss),miss[:3]))
print(len(bad)); print("omega>=4 failures:",[b[:2] for b in bad if len(fac(b[0]))>=4]); print("R values:",sorted(set((b[0]//b[1]**fac(b[0])[b[1]], b[1]==3) for b in bad)))
for b in bad[:5]: print(b)
cnt=0;fail=[]
for n in range(30,LIMIT+1):
    f=fac(n)
    if len(f)<4: continue
    for p in f:
        a=f[p]; pa=p**a; d=n//p; qs=[q for q in f if q!=p]; m=min(qs)
        A=[(0,pa)]+[(n//q,n//q+pa) for q in qs]
        i0=n//m+2*pa; pA=(i0,i0+d)
        B=[(d+x,d+y) for x,y in A]
        i0b=d+n//m+pa+1
        while i0b%pa: i0b+=1
        pB=(i0b,i0b+d)
        okA=laminar(A+[pA],n) and i0+d<n
        okB=laminar(B+[pB],n) and i0b<n
        # also flatness in the Spine-Lemma sense: arcs pairwise disjoint (no nesting)
        def disjoint(ch):
            used=set()
            for x,y in ch:
                arc={(x+t)%n for t in range(y-x+1)}
                if arc&used: return False
                used|=arc
            return True
        okA=okA and disjoint(A+[pA]); okB=okB and disjoint(B+[pB])
        cnt+=1
        if not(okA and okB): fail.append((n,p,okA,okB))
print(cnt,'pairs; failures',fail[:10],len(fail))
