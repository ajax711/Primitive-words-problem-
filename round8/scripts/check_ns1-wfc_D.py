# D: B's residual family NS1 (near-squares of O1 block words, n0 even, |alpha-beta| = 1, k >= 4) against token-level
# WFC(W,R) of wfc-C (Lemma W): an axis where the gcd of the pattern counts <= R is coprime to the token count.
from math import gcd
from collections import Counter
def counts(v,t,W):
    q=len(v); c=[(v[i]>v[(t-i)%q])-(v[i]<v[(t-i)%q]) for i in range(q)]
    return Counter(tuple(c[(i+u)%q] for u in range(-W,W+1)) for i in range(q))
def cert(v,W,R):
    q=len(v)
    for t in range(q):
        g=0
        for cnt in counts(v,t,W).values():
            if cnt<=R: g=gcd(g,cnt)
        if g and gcd(g,q)==1: return True
    return False
res=Counter(); miss=[]
for p in range(2,12):
    for R in range(p+1,16):
        if gcd(p,R)!=1 or (p*R)%2: continue
        for al,be in ((4,5),(5,4),(9,10)):
            for k in (4,6,8,11):
                x=[al if (i%p==0 or i%R==0) else be for i in range(p*R)]
                y=x[:-1]+[x[-1]+k]+x[:-1]+[x[-1]+k+1]
                ok1=cert(y,1,6); ok2=ok1 or cert(y,2,6)
                res[(ok1,ok2)]+=1
                if not ok2: miss.append((p,R,al,be,k))
print('NS1 instances: (WFC(1,6), WFC(1,6) or WFC(2,6)) ->',dict(res),'misses',miss[:6])
