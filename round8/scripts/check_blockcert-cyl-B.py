#!/usr/bin/env python3
# Agent B, blockcert-B.md §5: smallest codimension of a block cylinder inside L = Lodd.Lodd (S3 fold-product pieces of odd length,
# cuts at odd positions) and inside its complement, over random binary B, and (extra argument) over EL-structured B.
# Usage (from round8/scripts): python3 check_blockcert-cyl-B.py D MMAX NB SEED [el]   e.g. 6 9 30 4 ; 10 9 20 5 el
import importlib.util, sys, random, itertools
spec=importlib.util.spec_from_file_location('Gr','check_blockcert-group-B.py'); Gr=importlib.util.module_from_spec(spec); spec.loader.exec_module(Gr)
def mincyl(B,m,member):
    words=list(itertools.product(range(len(B)),repeat=m))
    val={z:member(''.join(B[i] for i in z)) for z in words}
    out=[]
    for target in (True,False):
        best=None
        for k in range(m+1):
            for I in itertools.combinations(range(m),k):
                for vals in itertools.product(range(len(B)),repeat=k):
                    if all(val[z]==target for z in words if all(z[I[t]]==vals[t] for t in range(k))): best=k; break
                if best is not None: break
            if best is not None: break
        out.append(best)
    return out
d,MM,NA,seed=map(int,sys.argv[1:5]); rng=random.Random(seed)
for m in range(2,MM+1):
    res=[]
    for a in range(NA):
        X=''.join(rng.choice('01') for _ in range(d)); Y=X
        while Y==X: Y=''.join(rng.choice('01') for _ in range(d))
        res.append(mincyl([X,Y],m,Gr.inOO))
    pos=[r[0] for r in res if r[0] is not None]; neg=[r[1] for r in res if r[1] is not None]
    print('m=%d d=%d: min codim of a cylinder inside L over B: best %s, median %s; inside complement: best %s, median %s'%(m,d,min(pos) if pos else None, sorted(pos)[len(pos)//2] if pos else None, min(neg) if neg else None, sorted(neg)[len(neg)//2] if neg else None),flush=True)
# EL-structured B: common first half H, second halves with equal S3 colours for zip(H,T^R), zip(T,H^R)
if len(sys.argv)>5:
    h=d//2
    for m in range(2,MM+1):
        res=[]
        for a in range(NA):
            H=''.join(rng.choice('01') for _ in range(h)); cls={}
            for T in itertools.product('01',repeat=h):
                T=''.join(T); key=(Gr.prod_fold(H+T[::-1][::-1]) if False else None, )
                g1=Gr.E; g2=Gr.E
                for t in range(h): g1=Gr.mul(g1,Gr.GEN[(H[t],T[::-1][t])]); g2=Gr.mul(g2,Gr.GEN[(T[t],H[::-1][t])])
                cls.setdefault((g1,g2),[]).append(T)
            big=max(cls.values(),key=len)
            if len(big)<2: continue
            T1,T2=rng.sample(big,2)
            res.append(mincyl([H+T1,H+T2],m,Gr.inOO))
        pos=[r[0] for r in res if r[0] is not None]; neg=[r[1] for r in res if r[1] is not None]
        print('EL-B m=%d d=%d: cylinder in L best %s median %s; in complement best %s median %s'%(m,d,min(pos) if pos else None, sorted(pos)[len(pos)//2] if pos else None, min(neg) if neg else None, sorted(neg)[len(neg)//2] if neg else None),flush=True)
