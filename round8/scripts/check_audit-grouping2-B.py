# Audit of grouping-B.md section 6 (Prop G'): O1 words (x = alpha on A = pZ u RZ, beta elsewhere) with a prime q <= 7
# dividing n = pR are certified: some q, some cut s with lambda having a unique cyclic factor of length <= 4 and
# (q^2 | n or B_0 != B_1). Independent implementation. Also soundness of G' on random periodic vectors.
import random, itertools
from math import gcd
from collections import Counter
def lam(x,q,s):
    n=len(x); return [ (x[(s+q*i)%n]>x[(s+q*i+1)%n])-(x[(s+q*i)%n]<x[(s+q*i+1)%n]) for i in range(n//q)]
def unique_factor(L):
    m=len(L)
    for k in range(1,5):
        if k>m: break
        c=Counter(tuple(L[(i+j)%m] for j in range(k)) for i in range(m))
        if 1 in c.values(): return True
    return False
def gprime(x,q,s):
    n=len(x)
    if n%q: return False
    if not unique_factor(lam(x,q,s)): return False
    if n%(q*q)==0: return True
    B=[sum(x[i] for i in range(n) if (i-s)%q==t) for t in (0,1)]
    return B[0]!=B[1]
esc=[]; tot=0
for p in range(2,50):
    for R in range(p+1,61):
        if gcd(p,R)!=1: continue
        n=p*R; qs=[q for q in (2,3,5,7) if n%q==0]
        if not qs: continue
        for al,be in ((4,5),(9,2)):
            x=[al if (i%p==0 or i%R==0) else be for i in range(n)]; tot+=1
            if not any(gprime(x,q,s) for q in qs for s in range(q*2) ): esc.append((p,R,al,be))
print("O1 with a prime <= 7 dividing n:",tot,"uncovered by G' (cuts s < 2q):",len(esc),esc[:5])
random.seed(9); bad=acc=0
for _ in range(20000):
    d=random.randint(1,9); k=random.randint(2,4); x=[random.randint(0,3) for _ in range(d)]*k
    for q in (2,3,5):
        for s in range(len(x)):
            if gprime(x,q,s): bad+=1
print("G' soundness: periodic (vector, q, cut) accepted:",bad)
