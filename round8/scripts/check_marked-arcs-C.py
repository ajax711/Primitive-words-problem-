# Equal-length blocks (length L), single active column c: block i has letter v[i] at offset c, all else equal.
# Certificate: one arc per prime p|m between blocks i, i+m/p (either cyclic direction) with v[i]!=v[i+m/p],
# left- or right-aligned; arcs must be pairwise compatible (disjoint up to shared mismatch letters, or nested
# inside the other's free middle) and some block boundary must lie outside all extents.
import itertools, sys
def primes(m):
    ps=[];x=m;k=2
    while x>1:
        if x%k==0:
            ps.append(k)
            while x%k==0: x//=k
        k+=1
    return ps
def arcs(v,p,L,c):
    m=len(v); k=m//p; N=m*L; out=[]
    for i in range(m):
        for (u,w) in ((i,(i+k)%m),((i+k)%m,i)):
            if v[u]==v[w]: continue
            su=u*L; sw=su+((w-u)%m)*L   # unrolled start of w after u
            # left-aligned: extent [su, sw+c], middle [su+c, sw-1], letters {su+c, sw+c}
            out.append((su, sw+c, su+c, sw-1, (su+c, sw+c)))
            # right-aligned: extent [su+c, sw+L-1], middle [su+L, sw+c], letters {su+c, sw+c}
            out.append((su+c, sw+L-1, su+L, sw+c, (su+c, sw+c)))
    return out
def compatible(A,B,N):
    # try all relative unrollings of B by multiples of N
    for sh in (-N,0,N):
        b=(B[0]+sh,B[1]+sh,B[2]+sh,B[3]+sh,tuple(x+sh for x in B[4]))
        for X,Y in ((A,b),(b,A)):
            # Y inside X's middle
            if X[2]<=Y[0] and Y[1]<=X[3]: return True
        # disjoint, or overlapping only in one position that is a mismatch letter of both
        lo=max(A[0],b[0]); hi=min(A[1],b[1])
        if hi<lo: 
            if A[1]-A[0]+b[1]-b[0]+2<=N: return True
        elif hi==lo and lo in A[4] and lo in b[4]:
            if A[1]-A[0]+b[1]-b[0]+1<=N: return True
    return False
def boundary_free(arcsel,m,L):
    N=m*L
    for t in range(m):
        x=t*L  # cut between position x-1 and x
        ok=True
        for a in arcsel:
            # extent covers [a0,a1]; cut inside if a0 < x' <= a1 for some unrolling x'
            for sh in (-N,0,N):
                if a[0] < x+sh <= a[1]: ok=False;break
            if not ok: break
        if ok: return True
    return False
def covered(v,L,c):
    m=len(v); ps=primes(m)
    A=[arcs(v,p,L,c) for p in ps]
    if any(not a for a in A): return None
    for combo in itertools.product(*A):
        if all(compatible(combo[i],combo[j],m*L) for i in range(len(combo)) for j in range(i+1,len(combo))):
            if boundary_free(combo,m,L): return combo
    return None
def prim(v):
    m=len(v); return not any(all(v[i]==v[(i+m//p)%m] for i in range(m)) for p in primes(m))
if __name__=='__main__' and sys.argv[1]!='multi':
    m=int(sys.argv[1]); L=int(sys.argv[2])
    seen=set(); tot=bad=0
    for v in itertools.product((0,1),repeat=m):
        k=min(v[r:]+v[:r] for r in range(m))
        if k in seen: continue
        seen.add(k)
        if not prim(v): continue
        for c in range(L):
            tot+=1
            if covered(v,L,c) is None:
                bad+=1
                if bad<=6: print('UNCOVERED v=',''.join(map(str,v)),'c=',c)
    print('m',m,'L',L,'cases',tot,'uncovered',bad)

# ---- multi-column random test (mixed columns), appended driver ----
# Usage: python3 check_marked-arcs-C.py M L            (exhaustive single column, all primitive v up to rotation)
#        python3 check_marked-arcs-C.py multi M L T     (T random multi-column mixed tuples)
# Runtime: seconds for M <= 12 exhaustive; M = 30 random in under a second.
def _covered_multi(cols,L):
    m=len(cols[0]); ps=primes(m); A=[]
    for p in ps:
        lst=[]
        for c,v in enumerate(cols): lst+=arcs(v,p,L,c)
        if not lst: return None
        A.append(lst)
    for combo in itertools.product(*A):
        if all(compatible(combo[i],combo[j],m*L) for i in range(len(combo)) for j in range(i+1,len(combo))):
            if boundary_free(combo,m,L): return combo
    return None
if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='multi':
    import random
    from math import gcd
    m=int(sys.argv[2]); L=int(sys.argv[3]); T=int(sys.argv[4]); random.seed(3)
    ps=primes(m); tot=bad=0
    inv=lambda v,s: all(v[i]==v[(i+s)%m] for i in range(m))
    for t in range(T):
        cols=[]
        for c in range(L):
            p=random.choice(ps+[None])
            if p is None: cols.append(tuple([random.randint(0,1)]*m)); continue
            g=m
            for q in ps:
                if q!=p: g=gcd(g,m//q)
            core=[random.randint(0,1) for _ in range(g)]
            v=[core[i%g] for i in range(m)]
            if random.random()<0.5:
                for _ in range(random.randint(1,2)): v[random.randrange(m)]^=1
            cols.append(tuple(v))
        if not all(any(not inv(v,m//p) for v in cols) for p in ps): continue
        tot+=1
        if _covered_multi(cols,L) is None: bad+=1
    print('multi m',m,'L',L,'cases',tot,'uncovered',bad)
