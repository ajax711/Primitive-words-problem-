#!/usr/bin/env python3
# Agent B wave 8f: G2/G4 (check_grouping-B.py) on C near-6th-powers F6 = z' z' z z z z (two context-preserving swaps), token gap x = 3 + v.
# Run from round8/scripts; about 5 min. Output per |z|: list of (G2, G4) for 4 random z.
import importlib.util, random
spec=importlib.util.spec_from_file_location('G','check_grouping-B.py'); G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
rng=random.Random(3)
def zprime(ell,K=6):
    z=[rng.randint(0,1) for _ in range(ell)]
    p=[rng.randint(0,1) for _ in range(K)]; s=[rng.randint(0,1) for _ in range(K)]
    s1=rng.randint(K,ell//2-K-3); s2=rng.randint(ell//2+K,ell-K-3)
    for st,mid in ((s1,[0,1]),(s2,[1,0])):
        z[st-K:st]=p; z[st:st+2]=mid; z[st+2:st+2+K]=s
    zp=list(z); zp[s1:s1+2]=[1,0]; zp[s2:s2+2]=[0,1]
    return z,zp
for ell in (40,80,160,240,480):
    res=[]
    for _ in range(4):
        z,zp=zprime(ell); v=zp+zp+z+z+z+z; x=[3+t for t in v]
        res.append((G.cert_G2(x),G.cert_G4(x,sum(x))))
    print(ell,res,flush=True)
