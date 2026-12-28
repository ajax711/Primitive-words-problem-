# D: uniform WFC(1,1) certificate for all of O1* (any parity of pR). Axis c = 2*i1, where i1 in pZ, i1+1 in RZ.
# Claim: the window-1 pattern (0,0,+) occurs exactly once (at position 2*i1+1), for coprime 3 <= p < R, (p,R) != (3,4).
# Also: A's family U2 (offset lattices) against token-level WFC (computational).
import sys
from math import gcd
def cmpv(v,t):
    q=len(v); return [(v[i]>v[(t-i)%q])-(v[i]<v[(t-i)%q]) for i in range(q)]
bad=[]; tot=0
for p in range(3,40):
    for R in range(p+1,70):
        if gcd(p,R)!=1 or (p,R)==(3,4): continue
        q=p*R; v=[1 if (i%p==0 or i%R==0) else 0 for i in range(q)]
        i1=next(i for i in range(q) if i%p==0 and (i+1)%R==0)
        c=cmpv(v,(2*i1)%q); tot+=1
        pos=[i for i in range(q) if (c[i-1],c[i],c[(i+1)%q])==(0,0,1)]
        if pos!=[(2*i1+1)%q]: bad.append((p,R,pos))
print('O1* axis 2*i1: pairs',tot,'with (0,0,+) count != 1 or misplaced:',len(bad),bad[:3])
q=12; v=[1 if (i%3==0 or i%4==0) else 0 for i in range(q)]
print('(3,4) excluded case: some axis has a count-1 pattern:',any(min(__import__("collections").Counter(tuple(cmpv(v,t)[(i+u)%q] for u in (-1,0,1)) for i in range(q)).values())==1 for t in range(q)))
