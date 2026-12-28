# Audit of o1star-A.md section 5 (A's family U2: n = p q N, A = (n/p)Z, B = r + (n/q)Z, 2r != 0 mod N).
# Checks: min over all reflections of mismatched chords >= min(p,q) - 2; primitivity of u; plus the minimum observed.
from math import gcd
bad=0; prim_bad=0; tot=0; slack=[]
for p in (5,7,11,13):
  for q in (5,7,11,13):
    if p==q: continue
    for N in range(3,8):
      for r in range(1,N*min(p,q)):
        n=p*q*N
        if (2*r)%N==0: continue
        M=set(range(0,n,n//p))|set((r+t*(n//q))%n for t in range(q))
        if len(M)!=p+q: continue
        tot+=1
        mins=min(len(M-{(c-i)%n for i in M}) for c in range(n))
        slack.append(mins-(min(p,q)-2))
        if mins<min(p,q)-2: bad+=1
        if any(all(((i+d)%n in M) for i in M) for d in range(1,n)): prim_bad+=1
print('instances',tot,'violations of r >= min(p,q)-2:',bad,'; non-primitive:',prim_bad,'; min slack',min(slack))
