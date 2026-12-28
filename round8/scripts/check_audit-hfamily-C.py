# Audit of hfamily-C.md, Theorem V, dominance step. For random block-coded H words (constant-length code), every token
# axis with a mismatch has both orientations on each of its two half-arcs (so DA* dominance fails), and the minimum
# nonzero token-level mismatch count. Also checks the trivial fact the report uses (+ at i <-> - at t-i).
import random
def hword_runs(m,k,L,D,seed):
    r=random.Random(seed); x=[r.randint(0,1) for _ in range(m)]
    i1=m//6; i2=m//2+m//6
    x[i1:i1+2]=[0,1]; x[i2:i2+2]=[1,0]; x[i2-k:i2]=x[i1-k:i1]; x[i2+2:i2+2+k]=x[i1+2:i1+2+k]
    xp=x[:]; xp[i1:i1+2]=[1,0]; xp[i2:i2+2]=[0,1]; v=x+xp
    u=[]
    for b in v: u+= [L+D*b, L+D*(1-b)]
    return u
def half_arcs(n,c2):
    fixed=[i for i in range(n) if (2*i-c2)%n==0]
    if fixed:
        f=fixed[0]; arc=[]; i=(f+1)%n
        while i not in fixed and len(arc)<(n-1)//2+(0 if len(fixed)==1 else n): arc.append(i); i=(i+1)%n
    else:
        i0=next(i for i in range(n) if (c2-i)%n==(i+1)%n); arc=[(i0+1+k)%n for k in range(n//2)]
    return arc,[(c2-i)%n for i in arc]
dom=0; minmis=10**9; axes=0
for seed in range(6):
    u=hword_runs(150,3,10,12,seed); n=len(u)
    for c2 in range(n):
        mis=sum(1 for i in range(n) if u[i]!=u[(c2-i)%n])//2
        if mis==0: continue
        axes+=1; minmis=min(minmis,mis)
        for H in half_arcs(n,c2):
            s=set((u[i]>u[(c2-i)%n])-(u[i]<u[(c2-i)%n]) for i in H)-{0}
            if len(s)<2: dom+=1
print('token axes with mismatches:',axes,'; half-arcs with a single orientation (dominance):',dom,'; min mismatched chords:',minmis)
# Prop FW (hfamily-C 4.2): random y1 (period n/p1), y2 = y1 with e random flips projected... test: build y1 with
# period n/p1 and y2 with period n/p2 close to it; compute min over period-g z of d_H(y1, z) (classwise majority) and
# compare with e * min(p1, p2).
import random as _r
def fw_test(trials=3000):
    bad=0
    for _ in range(trials):
        p1,p2=_r.choice([(2,3),(3,2),(2,5),(3,5),(5,3)]); g=_r.randint(1,4); n=p1*p2*g
        z=[_r.randint(0,1) for _ in range(g)]
        y1=[z[i%g] for i in range(n)]; y2=y1[:]
        # perturb: y1 keeps period n/p1, y2 keeps period n/p2
        for _ in range(_r.randint(0,3)):
            j=_r.randrange(n//p1); val=_r.randint(0,1)
            for t in range(p1): y1[j+t*(n//p1)]=val
        for _ in range(_r.randint(0,3)):
            j=_r.randrange(n//p2); val=_r.randint(0,1)
            for t in range(p2): y2[j+t*(n//p2)]=val
        e=sum(a!=b for a,b in zip(y1,y2))
        best=sum(min(sum(1 for i in range(r,n,g) if y1[i]!=c) for c in (0,1)) for r in range(g))
        if best>e*min(p1,p2): bad+=1
    return bad
print('Prop FW: random cases violating d(y1, period-g) <= e*min(p1,p2):',fw_test())
