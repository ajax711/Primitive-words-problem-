# Audit of twolattice-A.md sec 2: for F2 = 1_{a+(n/p)Z} + c*1_{b+(n/q)Z} (as gap vectors over (ab*)^n),
# check (1) F2 is primitive (no shift n/r invariance), (2) the explicit witnesses of sec 2 are real mismatches:
# r != p: x[A_k] != x[A_k + n/r] for every A-point A_k; r = p: x[b'] != x[b' + n/p] for every B-point b'.
# (3) the placement claim: some B-point b' with A_k <= b' and b'+n/p <= A_{k+2} (non-wrapping), when q >= p.
import sys, random
def primes(n):
    ps=[];x=n;k=2
    while x>1:
        if x%k==0:
            ps.append(k)
            while x%k==0: x//=k
        k+=1
    return ps
n=int(sys.argv[1]); T=int(sys.argv[2]); random.seed(5)
ps=primes(n); bad=0; tested=0; noplace=0; byp={}
for _ in range(T):
    p,q=random.sample(ps,2); c=random.choice([2,3,5]); a=random.randrange(n); b=random.randrange(n)
    x=[0]*n
    for i in range(a%(n//p),n,n//p): x[i]+=1
    for i in range(b%(n//q),n,n//q): x[i]+=c
    tested+=1
    if any(all(x[i]==x[(i+n//r)%n] for i in range(n)) for r in ps): bad+=1; print('not primitive',p,q,a,b,c); continue
    A=[(a+k*(n//p))%n for k in range(p)]; B=[(b+k*(n//q))%n for k in range(q)]
    for r in ps:
        if r==p:
            if any(x[bb]==x[(bb+n//p)%n] for bb in B): bad+=1; print('p-witness fails',p,q,a,b,c)
        else:
            if any(x[aa]==x[(aa+n//r)%n] for aa in A): bad+=1; print('r-witness fails',r,p,q,a,b,c)
    if q>=p:
        # placement inside some window [A_k, A_k + 2n/p] (linear, no wrap) for at least one k
        ok=False
        for k in range(p-1):
            lo=a+k*(n//p); hi=lo+2*(n//p)
            if hi>=a+n: continue
            for j in range(-q,2*q):
                bb=b+j*(n//q)
                if lo<=bb and bb+n//p<=hi and bb>=a and bb+n//p<a+n: ok=True;break
            if ok: break
        byp.setdefault(p,[0,0]); byp[p][0]+=1; byp[p][1]+=(not ok)
        if not ok: noplace+=1
print('n',n,'tested',tested,'failures',bad,'no-placement',noplace,'by smaller prime p [cases with q>=p, no-placement]:',byp)

# ---- part 2 (repair for p = 2, where the Wrap node [A_k, A_k + 2n/p] has length n and does not exist):
# search for a laminar certificate: one anchor point u of lattice U (A or B) with one chord [u, u +- n/r] per prime
# r != (prime of U's partner lattice), plus one chord for that prime from a point of the other lattice;
# intervals pairwise nested or disjoint (shared endpoints allowed), all inside [0, n-1] (linear word).
def lam(I,J):
    return I[1]<=J[0] or J[1]<=I[0] or (I[0]<=J[0] and J[1]<=I[1]) or (J[0]<=I[0] and I[1]<=J[1])
def chord(u,L,n,fw): 
    v=u+L if fw else u-L
    return (min(u,v),max(u,v)) if 0<=v<=n-1 else None
def search(n,ps,p,q,a,b):
    Apts=list(range(a,n,n//p)); Bpts=list(range(b,n,n//q))
    for U,V,miss in ((Apts,Bpts,p),(Bpts,Apts,q)):   # anchor on U: witnesses all r except 'miss'
        others=[r for r in ps if r!=miss]
        for u in U:
            for dirs in range(1<<len(others)):
                fam=[chord(u,n//r,n,(dirs>>i)&1) for i,r in enumerate(others)]
                if None in fam: continue
                for v in V:
                    for fw in (0,1):
                        c=chord(v,n//miss,n,fw)
                        if c and all(lam(c,f) for f in fam): return True
    return False
if len(sys.argv)>3:
    for n in (30,210,2310):
        ps=primes(n); random.seed(2); tot=fail=0
        for _ in range(int(sys.argv[3])):
            p,q=random.sample(ps,2); a=random.randrange(n//p); b=random.randrange(n//q)
            tot+=1
            if not search(n,ps,p,q,a,b): fail+=1; print('no laminar certificate', n,p,q,a,b)
        print('part2 n',n,'tested',tot,'no certificate',fail)
