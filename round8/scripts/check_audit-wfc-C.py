# Audit of wfc-C.md. (1) Lemma W soundness: random periodic vectors, every axis and window <= 2: all pattern counts
# divisible by the exponent. (2) Prop O1*-W at token level (pR odd) and the case pR even (not covered by the proof):
# search all axes, windows W <= 2, for a token-level WFC(W,Rmax) certificate: gcd of all nonzero pattern counts <= Rmax
# (excluding the all-zero pattern? included; it is a legitimate pattern) coprime to q.
import random, sys
from math import gcd
from collections import Counter
def cmpv(v,t):
    q=len(v); return [ (v[i]>v[(t-i)%q])-(v[i]<v[(t-i)%q]) for i in range(q)]
def counts(v,t,W):
    q=len(v); c=cmpv(v,t); return Counter(tuple(c[(i+u)%q] for u in range(-W,W+1)) for i in range(q))
random.seed(1); bad=0
for _ in range(3000):
    d=random.randint(1,7); k=random.randint(2,5); v=[random.randint(0,2) for _ in range(d)]*k; q=len(v)
    for t in range(q):
        for W in (0,1,2):
            if any(cnt%k for cnt in counts(v,t,W).values()): bad+=1
print('(1) Lemma W violations:',bad)
def cert(v,W,Rmax):
    q=len(v)
    for t in range(q):
        g=0
        for P,cnt in counts(v,t,W).items():
            if cnt<=Rmax: g=gcd(g,cnt)
        if g and gcd(g,q)==1: return t
    return None
from math import gcd as G
for parity in ('odd','even'):
    res=Counter()
    for p in range(3,16):
        for R in range(p+1,26):
            if G(p,R)!=1 or ((p*R)%2==1)!=(parity=='odd'): continue
            q=p*R; v=[1 if (i%p==0 or i%R==0) else 0 for i in range(q)]
            res[('W1R2', cert(v,1,2) is not None)]+=1
            res[('W2R6', cert(v,2,6) is not None)]+=1
    print('(2) O1* token level, pR',parity,':',dict(res))
