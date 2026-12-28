#!/usr/bin/env python3
# A3 (linear-H-A.md sec. 3): axes t where the fold sign sequence cmp^t of an H word has a proper period; expected: only t* = s1+s2+1. Needs numpy and check_H-positive_A.py. ~3 s.
import numpy as np, random, importlib.util
spec=importlib.util.spec_from_file_location("h",__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"check_H-positive_A.py")); h=importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
rng=random.Random(3)
for m in (60,200,400):
  for trial in range(3):
    # regenerate with known sites
    K=6; x=[rng.randint(0,1) for _ in range(m)]; p=[rng.randint(0,1) for _ in range(K)]; s=[rng.randint(0,1) for _ in range(K)]
    s1=rng.randint(K,m//2-K-3); s2=rng.randint(m//2+K,m-K-3)
    for st,mid in ((s1,[0,1]),(s2,[1,0])): x[st-K:st]=p; x[st:st+2]=mid; x[st+2:st+2+K]=s
    xp=list(x); xp[s1:s1+2]=[1,0]; xp[s2:s2+2]=[0,1]; v=np.array(x+xp); n=2*m; idx=np.arange(n)
    divs=[d for d in range(1,n) if n%d==0]; per=[]
    for t in range(n):
        c=np.sign(v-v[(t-idx)%n])
        ds=[d for d in divs if np.array_equal(c,np.roll(c,d))]
        if ds: per.append((t,min(ds)))
    print(2*m, "t*=",(s1+s2+1)%n, "axes with periodic cmp:", per)
