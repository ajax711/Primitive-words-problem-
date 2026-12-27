#!/usr/bin/env python3
"""Audit tests for copygap-B.md, sparsity.md, scout-B2.md. Stdlib, about 35 s. B's and C's scripts were not opened.
 1 Lemma I by an independent determinant (gcd of maximal minors via integer elimination), M<=5, also A={2,3,4} to see the hypothesis matter
 2 sound mismatched pairs by sign: the alternating order; exhaustive for M<=6
 3 two-sided (mirrored) shell cover with all 2^(M-1) ratio words, ply 1 where defined; union with a mirrored random family covers the shell
 4 the sequence count in scout-B2 (B13/O2)"""
import itertools, random
from fractions import Fraction as Fr
from math import gcd
rnd=random.Random(3)
def index(rows,d):
    A=[r[:] for r in rows]; idx=1; r=0
    for c in range(d):
        while True:
            nz=[i for i in range(r,len(A)) if A[i][c]]
            if not nz: return 0
            i=min(nz,key=lambda i:abs(A[i][c])); A[r],A[i]=A[i],A[r]
            done=True
            for i in range(r+1,len(A)):
                q=A[i][c]//A[r][c]; A[i]=[x-q*y for x,y in zip(A[i],A[r])]; done&=A[i][c]==0
            if done: break
        idx*=abs(A[r][c]); r+=1
    return idx
def rowsV(s,t):
    M=len(s)+1; e=lambda d:[d.get(i,0) for i in range(2*M)]
    V=[e({0:1}),e({0:1,M:1})]+[e({l:1,l+1:s[l]}) for l in range(M-1)]+[e({M+l:1,M+l+1:t[l]}) for l in range(M-1)]
    return V,[e({i:1,M+i:1}) for i in range(M)]
n=bad=0
for A in((2,3),(2,3,4)):
    for M in range(2,6 if A==(2,3) else 5):
        for s in itertools.product(A,repeat=M-1):
            for t in itertools.product(A,repeat=M-1):
                V,W=rowsV(s,t); g=index(V+W,2*M); D=[l for l in range(M-1) if s[l]!=t[l]]; f=1
                for l in range(D[-1]+1 if D else 0,M-1): f*=s[l]
                if all(abs(a-b)<=1 for a,b in zip(s,t)): assert g==f; n+=1
                else: bad+=g!=f
print('1 Lemma I ok on',n,'pairs; pairs with some |s_l-t_l|=2 where the formula fails:',bad)
# 2
def T(r,u):
    x=[Fr(u[-1])]
    for l in range(len(u)-2,-1,-1): x.append(u[l]-x[-1]/r[l])
    return x[::-1]                    # T_1..T_M ; cone: T_2..T_M >= 0 (coefficients of the edges), T_1 >= 0
def altern(s,t):
    # exists sign pattern: going down from l=M-1, s_l>=t_l, s_{l-1}<=t_{l-1}, ... or the reverse
    k=len(s); f=lambda e:all(e*(-1)**(k-1-l)*(s[l]-t[l])>=0 for l in range(k)); return f(1) or f(-1)
stat={'sound by alternation':0,'single difference':0,'early and late':0}; other=[0,0]
for M in range(3,7):
    us=[[rnd.randint(8,15) for _ in range(M)] for _ in range(150)]+[[rnd.randint(0,40) for _ in range(M)] for _ in range(1500)]
    # also points on the walls T_{l+1}=0 of the cone
    for s in itertools.product((2,3),repeat=M-1):
        for t in itertools.product((2,3),repeat=M-1):
            if s==t: continue
            sg=set()
            for u in us:
                a=T(s,u); b=T(t,u)
                if min(a)<0 or min(b)<0: continue
                d=a[0]-b[0]; sg.add((d>0)-(d<0))
            two={1,-1}<=sg; D=[l for l in range(M-1) if s[l]!=t[l]]
            if altern(s,t):
                assert not two; stat['sound by alternation']+=1; stat['single difference']+=len(D)==1; stat['early and late']+=D[0]==0 and D[-1]==M-2
            else: other[two]+=1
print('2 ok:',stat,'; other pairs with both signs seen / not seen in the sample:',other[1],other[0])
# 3
def digits(x):   # C's rule: ratio and digit from the residue; returns ratio word and tau, or None if a coefficient is negative
    lam=0; w=[]
    for l in range(len(x)-1,0,-1):
        v=x[l]-lam
        if v<0: return None
        if v%2: r,d=2,1
        elif v%4==0: r,d=4,0
        else: r,d=4,2
        lam=(v-d)//r; w.append(r)
    return tuple(w[::-1]),lam
def chain(x,r):  # integer chain for a GIVEN ratio word with digits 0..r-1; returns digits and tau
    lam=0; dg=[]
    for l in range(len(x)-1,0,-1):
        v=x[l]-lam
        if v<0: return None
        dg.append(v%r[l-1]); lam=v//r[l-1]
    return tuple(dg),x[0]-lam
for M,R in((3,8),(4,8),(5,40)):
    tot=unc=0; words=set(); left=[]
    it=itertools.product(range(R,2*R),repeat=2*M) if M==3 else (tuple(rnd.randrange(R,2*R) for _ in range(2*M)) for _ in range(60000))
    for z in it:
        x=[a-1 for a in z[:M]]; y=[a-1 for a in z[M:]]
        w,_=digits(x); words.add(w); cx=chain(x,w); cy=chain(y,w)
        assert cx and cy and min(cx[1],cy[1])>=0
        tot+=1
        # piece: basis of word w, x-digits fixed by the rule, y-digits free, v* coefficient = |tau_x-tau_y| > 0
        if cx[1]==cy[1]:
            unc+=1
            if x!=y: left.append((x,y))
        else: assert x!=y
    assert len(words)==2**(M-1)
    print('3 M',M,'R',R,'types',len(words),'points',tot,'without a piece',unc,'of these off the diagonal',len(left))
# 4
def members(M,free):
    c=0
    for a1 in range(1,M+1):
        a=a1; tot=0; j=0
        while True:
            tot+=a+1; j+=1
            if free:
                if tot<=M and a1==1: c+=1
            elif tot==M: c+=1
            if tot>M: break
            a*=2
    return c
v=[members(M,False) for M in range(1,3001)]
print('4 words 2^a1 3 2^a2 3 .. with a_{i+1}=2a_i of length M<=3000: mean %.2f, max %d'%(sum(v)/len(v),max(v)),'; with a_1=1 and a free tail:',[members(M,True) for M in(10,100,1000,3000)])
# 5 integer version of the alternation claim: residue digits 0..r-1, coefficient of v* = eps(tau_s-tau_t), M=4, all diagonal points 0..11
def tau(u,r):
    lam=0
    for l in range(len(u)-1,0,-1):
        v=u[l]-lam
        if v<0: return None
        lam=v//r[l-1]
    return u[0]-lam if u[0]>=lam else None
c=0
for s in itertools.product((2,3),repeat=3):
    for t in itertools.product((2,3),repeat=3):
        if s!=t and altern(s,t):
            sg=set()
            for u in itertools.product(range(12),repeat=4):
                a,b=tau(u,s),tau(u,t)
                if a is not None and b is not None: sg.add((a>b)-(a<b))
            assert not {1,-1}<=sg; c+=1
# non-residue offsets break it for small v*: M=2, s=3, t=2, y-digit 2+2j instead of 0/1
s,t=3,2; both=set()
for dy in range(0,8):
    for u in itertools.product(range(12),repeat=2):
        dx=u[1]%s
        if u[1]>=dy and (u[1]-dy)%t==0:
            a=u[0]-(u[1]-dx)//s; b=u[0]-(u[1]-dy)//t
            if a>=0 and b>=0 and a!=b: both.add((dy<2,a>b))
assert (True,False) not in both and {(False,True),(False,False)}<=both
print('5 residue digits: constant sign on',c,'alternating pairs; with larger offsets both signs occur')
# 6 configurations (u,i), alternately reversed: windows of length l+... that show all 2^l words
for l in (2,3):
    fam=[]
    for u in itertools.product('01',repeat=l):
        w=''
        for i in range(2**l):
            b=''.join(u)+'#'+format(i,'0%db'%l)+'$'; w+=b if i%2==0 else b[::-1]
        fam.append(w)
    need=next(W for W in range(1,len(fam[0])+1) if all(len({w[p:p+W] for w in fam})==2**l for p in range(len(fam[0])-W+1)))
    print('6 l',l,'least window length showing all 2^l patterns everywhere:',need,'block length',2*l+2); assert need<=4*l+4
