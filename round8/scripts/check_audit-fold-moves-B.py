# Audit of fold-moves-B.md. (1) Prop F: independent chord listing for F_dbl on B's axes (c=3, j>=3; c=6, j=2; c=3, j=1):
# number of mismatched chords and |D| of the first two mismatched chords in order from the centre.
# (2) Prop O1(i),(ii): brute force of min mismatched chords over axes c != 0 and existence of dominance (DA* form, both
# orientations, both value orders) for coprime 2 <= p < R <= 23. (3) Cor VC' soundness ingredient: in a periodic vector
# every mismatched chord orbit under the period shift has full size k (random test).
import random
from math import gcd
def chords_from_centre(n,c):
    # chords {i, c-i} ordered by distance from the centre (c/2)
    seen=set(); out=[]
    for t in range(n):
        for i in ((c+1)//2+t, (c//2)-t) if c%2 else ((c//2)+t,):
            i%=n; j=(c-i)%n
            if i!=j and frozenset((i,j)) not in seen: seen.add(frozenset((i,j))); out.append((i,j))
    return out
bad=0
for j in range(1,120):
    for (L,D,E) in ((0,1,2),(1,3,2),(2,5,9),(1,4,1)):
        N=6*j; r=[L+D*(i%(2*j)==0)+E*(i%(3*j)==1) for i in range(N)]
        c=3 if j!=2 else 6
        mis=[abs(r[a]-r[b]) for a,b in chords_from_centre(N,c) if r[a]!=r[b]]
        want=3 if j==1 else 5
        if len(mis)!=want or mis[0]==mis[1] and not (j==1 and mis[1]!=mis[2]): bad+=1; print('PropF',j,L,D,E,mis)
print('(1) Prop F axes: j=1..119 x 4 parameter sets, failures',bad)
def dom(x,c2):
    n=len(x); fixed=[i for i in range(n) if (2*i-c2)%n==0]
    if fixed:
        f=fixed[0]; arc=[]; i=(f+1)%n
        while i not in fixed and len(arc)<(n-1)//2+(0 if len(fixed)==1 else n): arc.append(i); i=(i+1)%n
    else:
        i0=next(i for i in range(n) if (c2-i)%n==(i+1)%n); arc=[(i0+1+k)%n for k in range(n//2)]
    for H in (arc,[(c2-i)%n for i in arc]):
        for s in (1,-1):
            if all(s*x[i]<=s*x[(c2-i)%n] for i in H) and any(s*x[i]<s*x[(c2-i)%n] for i in H): return True
    return False
bad1=0; domcases=set()
for p in range(2,24):
    for R in range(p+1,24):
        if gcd(p,R)!=1: continue
        n=p*R; x=[1 if (i%p==0 or i%R==0) else 0 for i in range(n)]
        rs=[sum(1 for a,b in chords_from_centre(n,c) if x[a]!=x[b]) for c in range(1,n)]
        if min(rs)!=min(p,R)-1 or sum(1 for a,b in chords_from_centre(n,0) if x[a]!=x[b]): bad1+=1; print('O1(i)',p,R,min(rs))
        if any(dom(x,c) for c in range(n)): domcases.add(p)
print('(2) O1(i) failures',bad1,'; p values with some dominance axis:',sorted(domcases))
random.seed(5); bad3=0
for _ in range(3000):
    d=random.randint(1,8); k=random.randint(2,5); v=[random.randint(0,3) for _ in range(d)]; x=v*k; n=d*k; c=random.randrange(n)
    mis={frozenset((a,b)) for a,b in chords_from_centre(n,c) if x[a]!=x[b]}
    for ch in mis:
        orb={frozenset(((a+t*d)%n for a in ch)) for t in range(k)}
        if len(orb)!=k: bad3+=1
print('(3) mismatched chord orbits of size < k:',bad3)
# (4) Prop U2: cyclic count of aa in u(p,R) (a on pZ u RZ) is 2, coprime 2 <= p < R <= 60; and for block images with
# the non-mark value fixed (alpha) and mark value beta unbounded, the count of adjacent tokens both != alpha is 2.
bad4=0
for p in range(2,40):
    for R in range(p+1,61):
        if gcd(p,R)!=1: continue
        n=p*R; A=[(i%p==0 or i%R==0) for i in range(n)]
        if sum(A[i] and A[(i+1)%n] for i in range(n))!=2: bad4+=1
print('(4) U2 c_aa != 2:',bad4,'(adjacent marked tokens = same count, so the fixed-non-mark-value case is regular-detectable)')
