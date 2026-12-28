# Audit of windows-A.md Prop WI (i): for n with sum_p (n/p + D_p) <= n, every primitive x in W_n (random
# integer combinations of p-invariant vectors, plus sparse ones) has an unequal chord {i, i+n/p_t} with i in the
# fixed window W_t = [B_t, B_t + D_{p_t}). Usage: python3 check_audit-windows-A.py n trials
import sys, random
def primes(n):
    ps=[];x=n;k=2
    while x>1:
        if x%k==0:
            ps.append(k)
            while x%k==0: x//=k
        k+=1
    return ps
n=int(sys.argv[1]); T=int(sys.argv[2]); random.seed(11); ps=primes(n)
D={p:sum(1 for k in range(n) if any(k%q==0 for q in ps if q!=p)) for p in ps}
tot=sum(n//p+D[p] for p in ps); print('n',n,'primes',ps,'D',D,'sum',tot,'<= n' if tot<=n else '> n (hypothesis fails)')
B=[0]
for p in ps: B.append(B[-1]+D[p]+n//p)
bad=prim=0
for _ in range(T):
    x=[0]*n
    for p in ps:
        per=n//p
        if random.random()<0.5: base=[random.randint(0,2) for _ in range(per)]
        else:
            base=[0]*per
            for _ in range(random.randint(1,2)): base[random.randrange(per)]=random.randint(1,3)
        for i in range(n): x[i]+=base[i%per]
    if any(all(x[i]==x[(i+n//p)%n] for i in range(n)) for p in ps): continue
    prim+=1
    for t,p in enumerate(ps):
        if not any(x[i]!=x[i+n//p] for i in range(B[t],B[t]+D[p])): bad+=1; print('window fails',p); break
print('primitive W_n vectors',prim,'window failures',bad)
