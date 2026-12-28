# Audit of paritysign-A.md: D's own implementation of the PS predicate on token vectors r (w = prod a^{r_i} b).
# (1) soundness: every proper power v^k (random token vectors, values 0..3, |v| <= 12, k in 2..6) is rejected;
# exhaustive: all token vectors over {0,1,2} of length n <= 12 that are proper powers are rejected.
# (2) Prop F: F_dbl token vectors for 2 <= j <= 30 are accepted, on the axes named in the report.
import itertools, random
def chords(n,c):
    out=[]
    if c%2:
        if n%2: return None
        for m in range(n//2): out.append((m,((c-1)//2-m)%n,((c+1)//2+m)%n))
    else:
        for m in range(1,(n+1)//2 if n%2 else n//2):
            out.append((m,(c//2-m)%n,(c//2+m)%n))
    return out
def ps_axis(r,c):
    n=len(r); ch=chords(n,c)
    if ch is None: return False
    mis=[(m,(1 if r[l]>r[rr] else -1)) for m,l,rr in ch if r[l]!=r[rr]]
    if len(mis) not in (1,2,4): return False
    if n%2: return True
    h=n//2
    if not ((h%2==0 and c%2==1) or (h%2==1 and c%2==0)): return False
    cnt=lambda p,s: sum(1 for m,sg in mis if m%2==p and sg==s)
    return any(cnt(0,s)!=cnt(1,-s) for s in (1,-1))
def ps(r): return any(ps_axis(r,c) for c in range(2*len(r)) if c<len(r)) or any(ps_axis(r,c) for c in range(len(r)))
def ispow(r):
    n=len(r); return any(n%d==0 and d<n and all(r[i]==r[(i+d)%n] for i in range(n)) for d in range(1,n))
bad=tested=0
for n in range(2,13):
    for r in itertools.product(range(3),repeat=n):
        if ispow(r):
            tested+=1
            if ps(r): bad+=1; print('UNSOUND',r)
random.seed(8)
for _ in range(20000):
    v=[random.randint(0,3) for _ in range(random.randint(1,12))]; k=random.randint(2,6); r=v*k
    tested+=1
    if ps(r): bad+=1; print('UNSOUND',v,k)
print('(1) proper powers tested',tested,'accepted by PS',bad)
miss=0; tot=0
for j in range(2,31):
    for (L,D,E) in ((1,2,5),(3,7,4),(2,9,1)):
        r=[L+D*(i%(2*j)==0)+E*(i%(3*j)==1) for i in range(6*j)]
        c=4*j+1 if j%2==0 else j+1
        tot+=1
        if not ps_axis(r,c): miss+=1; print('Prop F fails',j,L,D,E)
print('(2) F_dbl on the named axes:',tot,'tested, failures',miss)
