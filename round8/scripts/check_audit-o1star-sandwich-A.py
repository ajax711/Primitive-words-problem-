# Audit of o1star-sandwich-A.md, Prop S: axis t = p-2 (t = 1 for p = 2), window pattern (-s, s, 0) occurs exactly once.
# Independent of A's script: binary mark vector (s = +), coprime 2 <= p < R <= 80, plus both value orders via sign flip.
from math import gcd
def cmpv(v,t):
    q=len(v); return [(v[i]>v[(t-i)%q])-(v[i]<v[(t-i)%q]) for i in range(q)]
bad=[]; tot=0
for p in range(2,41):
    for R in range(p+1,81):
        if gcd(p,R)!=1: continue
        q=p*R
        for flip in (0,1):
            v=[(1 if (i%p==0 or i%R==0) else 0)^flip for i in range(q)]; s=-1 if flip else 1
            t=(p-2)%q if p>=3 else 1
            c=cmpv(v,t); tot+=1
            pos=[i for i in range(q) if (c[i-1],c[i],c[(i+1)%q])==(-s,s,0)]
            if len(pos)!=1: bad.append((p,R,flip,len(pos)))
print('Prop S: instances',tot,'failures',len(bad),bad[:4])
