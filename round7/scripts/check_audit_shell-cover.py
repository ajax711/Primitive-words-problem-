#!/usr/bin/env python3
"""Independent audit tests for shell-cover-barrier.md and Lemma S of sandwich-A.md. Stdlib; written without opening C's script.
 1  Lemma 1: exact probabilities over all ratio sequences vs the bounds of steps (i)-(iv); existence of s sequences
 2  M=2: every piece enumerated explicitly (integral offsets), points generated forwards: diagonal, uniqueness, ply, shell coverage
 3  M=3,4: membership by coordinates recomputed by substitution, all points of the shell or random ones; box also outside the shell
 4  Lemma S by brute force"""
import itertools, random
from fractions import Fraction as Fr
from math import log2, ceil
from collections import Counter
rnd=random.Random(5)
def psi(r,u):
    T=Fr(u[-1])
    for l in range(len(u)-2,-1,-1): T=u[l]-T/r[l]
    return T
# 1
worst=0
for M,B in((2,4),(3,3),(4,3),(5,2),(6,2)):
    J=ceil(log2(4*B)); seqs=list(itertools.product((2,3),repeat=M-1)); ann=Counter(); n=0
    for t in itertools.product(range(-B,B+1),repeat=M):
        if not any(t): continue
        z=[r for r in seqs if psi(r,t)==0]; n+=1
        assert 2*len(z)<=len(seqs)      # step (i): probability <= 1/2 for one sequence
        worst=max(worst,Fr(len(z),len(seqs)))
    s=(4*J+4)*ceil(log2(18*M*B*B)); ok=0
    for _ in range(5):
        R=set(tuple(rnd.choice((2,3)) for _ in range(M-1)) for _ in range(s))
        ok+=all(any(psi(r,t)!=0 for r in R) for t in itertools.product(range(-B,B+1),repeat=M) if any(t))
    assert ok>=1; print('1 M',M,'B',B,'t tested',n,'s',s,'random families without common zero',ok,'/5')
print('1 max probability of a zero',worst)
# steps (ii),(iii): random deep tests
for _ in range(20000):
    B=rnd.randint(2,6); J=ceil(log2(4*B)); T0=rnd.choice([x for x in range(-2*B,2*B+1) if x]); t=[rnd.randint(-B,B) for _ in range(J)]
    good=0
    for r in itertools.product((2,3),repeat=J):
        T=Fr(T0)
        for a,b in zip(t,r):
            T=a-T/b
            if T.denominator!=1: break
        else: good+=1
    assert 2*good<=2**J
print('1 step (ii) ok')
def gens(r,eps,M):
    S=[]; e=lambda *p:[sum(c for q,c in p if q==i) for i in range(2*M)]
    S.append(e((0,1),(M,1)))
    for l in range(M-1): S.append(e((l,1),(l+1,r[l]))); S.append(e((M+l,1),(M+l+1,r[l])))
    S.append(e((0 if eps>0 else M,1))); return S
def solve(S,u):
    n=len(u); A=[[Fr(S[j][i]) for j in range(n)]+[Fr(u[i])] for i in range(n)]
    for c in range(n):
        i=next(i for i in range(c,n) if A[i][c]!=0); A[c],A[i]=A[i],A[c]; d=A[c][c]; A[c]=[x/d for x in A[c]]
        for i in range(n):
            if i!=c and A[i][c]!=0: f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[c])]
    return [A[i][-1] for i in range(n)]
# supports non-crossing
for M in range(2,7):
    P=[tuple(i for i,x in enumerate(v) if x) for v in gens((3,)*(M-1),1,M)]
    assert not any(len(a)==len(b)==2 and a[0]<b[0]<a[1]<b[1] for a in P for b in P)
# 2
for R in(2,3,4):
    M=2; top=2*R+3; cnt=Counter(); npc=0
    for r in((2,),(3,)):
        for eps in(1,-1):
            S=gens(r,eps,M); offs=[]
            for c in itertools.product(range(9),repeat=4):
                if sum(c)>8: continue
                th=solve(S,c)
                if all(0<=x<1 for x in th[:-1]) and 0<th[-1]<=1: offs.append(c)
            npc+=len(offs); seen=Counter()
            for c in offs:
                assert 4+sum(c)<=10*M
                st=[tuple(1+x for x in c)]; vis=set(st)
                while st:
                    z=st.pop(); seen[z]+=1
                    for v in S:
                        y=tuple(a+b for a,b in zip(z,v))
                        if max(y)<=top and y not in vis: vis.add(y); st.append(y)
            assert max(seen.values())==1
            cnt.update(seen.keys())
    assert all(z[:2]!=z[2:] for z in cnt)
    fam=2; assert max(cnt.values())<=fam
    J=[z for z in itertools.product(range(R,2*R),repeat=4) if z[:2]!=z[2:]]
    miss=[z for z in J if not cnt[z]]; print('2 R',R,'pieces',npc,'points covered up to',top,':',len(cnt),'max ply',max(cnt.values()),'shell misses with both ratios',len(miss)); assert not miss
# 3
for M,R,nr in((3,3,8),(4,3,8),(5,4,10)):
    seqs=list(itertools.product((2,3),repeat=M-1)); fam=rnd.sample(seqs,min(nr,len(seqs))); G=[(gens(r,e,M)) for r in fam for e in(1,-1)]; mp=0;mi=0
    for it in range(1500):
        shell=it%3>0
        x=[rnd.randint(R,2*R-1) if shell else rnd.randint(1,5*R) for _ in range(M)]; y=[rnd.randint(R,2*R-1) if shell else rnd.randint(1,5*R) for _ in range(M)]
        if it%5==0: y=x[:]
        elif it%2: y=x[:]; y[rnd.randrange(M)]=rnd.randint(R,2*R-1)
        ply=0
        for S in G:
            a=solve(S,[v-1 for v in x+y]); ply+=min(a)>=0 and a[-1]>0
        if x==y: assert ply==0
        else:
            nz=any(psi(r,[p-q for p,q in zip(x,y)])!=0 for r in fam)
            if shell: assert (ply>0)==nz; mi+=not nz
        assert ply<=len(fam); mp=max(mp,ply)
    print('3 M',M,'R',R,'ratio sequences',len(fam),'max ply',mp,'shell points with common zero',mi)
# 4
n4=0
for w in('ab','aab','abb','aabab'):
    n=len(w); K=6
    for f in range(2*n,3*n):
        al=list(w*K); al[f]='a' if al[f]=='b' else 'b'; al=''.join(al)
        for h in range(0,f+1):
            for j in range(f+1,K*n+1):
                L0=j-h
                for l in range(L0%n or n,5*n,n):
                    seg=(w*7)[h%n:h%n+l]; W=al[:h]+seg+al[j:]; m=K+(l-L0)//n
                    assert W==w*m and (l<2*n or m>=2); n4+=1
print('4 Lemma S ok on',n4,'splices')
