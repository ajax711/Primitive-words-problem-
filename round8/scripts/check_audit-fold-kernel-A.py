# Audit of fold-kernel-A.md: chord sequence of w^k (k odd) on axis t, read from the fixed point t/2 (t even) or from
# the gap (t odd), equals (s c2 sbar c1)^((k-1)/2) s with A's definitions; random token vectors, n even.
import random
def chords(u,t):
    N=len(u)
    if t%2==0:
        f=t//2; return [(u[(f+j)%N],u[(f-j)%N]) for j in range(1,N//2)], u[f%N], u[(f+N//2)%N]
    f=(t+1)//2; return [(u[(f+j)%N],u[(f-1-j)%N]) for j in range(0,N//2)], None, None
random.seed(3); bad=0; tests=0
for _ in range(3000):
    n=2*random.randint(2,12); w=[random.randint(0,3) for _ in range(n)]; t=random.randrange(n); k=2*random.randint(1,3)+1
    s,f1,f2=chords(w,t); S,g1,g2=chords(w*k,t)
    sbar=[(b,a) for (a,b) in reversed(s)]
    block=s+[(f2,f2)]+sbar+[(f1,f1)] if t%2==0 else s+sbar
    want=block*((k-1)//2)+s
    tests+=1; bad+= (S!=want) or (t%2==0 and (g1,g2)!=(f1,f2))
print('chord sequence of odd powers (incl. both fixed tokens): tests',tests,'mismatches',bad)
