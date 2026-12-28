# Audit of grouping-B.md section 9: Prop U1 soundness (exactly one chord with |D| = v, v >= 1, on some axis) on all
# periodic vectors over {0..3} of length <= 10 and random periodic vectors; positive control on random vectors.
import itertools, random
def u1(x,vmax=4):
    n=len(x)
    for c in range(n):
        ch={}
        for i in range(n):
            j=(c-i)%n
            if i<j: d=abs(x[i]-x[j]); ch[d]=ch.get(d,0)+1
        if any(ch.get(v,0)==1 for v in range(1,vmax+1)): return True
    return False
def isprim(x):
    n=len(x); return not any(n%d==0 and all(x[i]==x[(i+d)%n] for i in range(n)) for d in range(1,n))
bad=tested=0
for n in range(2,11):
    for x in itertools.product(range(4),repeat=n):
        if not isprim(x): tested+=1; bad+=u1(x)
random.seed(6)
for _ in range(20000):
    d=random.randint(1,12); k=random.randint(2,5); x=[random.randint(0,6) for _ in range(d)]*k; tested+=1; bad+=u1(x)
acc=sum(u1([random.randint(0,6) for _ in range(random.randint(4,30))]) for _ in range(2000))
print('U1: periodic vectors tested',tested,'accepted',bad,'; positive control random vectors accepted',acc,'/ 2000')
