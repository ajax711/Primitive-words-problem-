# D: A's family U2 (offset lattices, o1star-A.md section 5) against token- and letter-level WFC (wfc-C.md). Uses check_audit-wfc-C.py helpers.
exec(open('round8/scripts/check_audit-wfc-C.py').read().split("random.seed(1)")[0])
from collections import Counter
from math import gcd
def cert(v,W,Rmax):
    q=len(v)
    for t in range(q):
        g=0
        for P,cnt in counts(v,t,W).items():
            if cnt<=Rmax: g=gcd(g,cnt)
        if g and gcd(g,q)==1: return True
    return False
res=Counter()
import random
random.seed(3)
for p,q in ((5,7),(7,5),(5,11),(7,11),(11,13),(7,13)):
  for N in (3,4,5,6):
    for r in random.sample(range(1,N*min(p,q)),min(4,N*min(p,q)-1)):
      n=p*q*N
      if (2*r)%N==0: continue
      M=sorted(set(range(0,n,n//p))|set((r+t*(n//q))%n for t in range(q)))
      if len(M)!=p+q: continue
      gaps=[(M[(j+1)%len(M)]-M[j])%n for j in range(len(M))]
      letters=[1 if i in set(M) else 0 for i in range(n)]
      res[('tokenW1R6',cert(gaps,1,6))]+=1
      res[('tokenW2R6',cert(gaps,2,6))]+=1
      if n<=1200: res[('letterW1R6',cert(letters,1,6))]+=1
print(dict(res))
