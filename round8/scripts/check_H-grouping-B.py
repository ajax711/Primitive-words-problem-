#!/usr/bin/env python3
# Agent B wave 8e: grouping moves (G2, G4 of check_grouping-B.py) on C/A family H (generator from check_H-positive_A.py, needs numpy),
# token gap vector x = 3 + v. Prints per size: (G2, G4, [(q, min count of a label factor of length <= 4 over rotations)]). Run from round8/scripts; about 10 min.
import importlib.util, random
spec=importlib.util.spec_from_file_location('G','check_grouping-B.py'); G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
spec=importlib.util.spec_from_file_location('H','check_H-positive_A.py'); H=importlib.util.module_from_spec(spec); spec.loader.exec_module(H)
rng=random.Random(7)
def mincount(lam,K=4):
    n=len(lam); ss=lam*3; best=10**9
    for k in range(1,min(K,n)+1):
        c={}
        for i in range(n): f=ss[i:i+k]; c[f]=c.get(f,0)+1
        best=min(best,min(c.values()))
    return best
for m in (600,1200,2400,4800):
    out=[]
    for _ in range(4):
        v=list(H.hword(m,6,rng)); x=[3+t for t in v]; n=len(x)
        res=[]
        for q in (2,3,5,7):
            if n%q: continue
            mc=min(mincount(''.join(G.rel(x[(s+q*i)%n],x[(s+q*i+1)%n]) for i in range(n//q))) for s in range(q))
            res.append((q,mc))
        out.append((G.cert_G2(x),G.cert_G4(x,sum(x)),res))
    print(2*m,out,flush=True)
