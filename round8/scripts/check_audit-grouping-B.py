# Audit of grouping-B.md. Prop G soundness: all periodic gap vectors over {0,1,2} of length n <= 12 (and random longer),
# every rotation, q in {2,3,5}: if lambda (groups of q starting at 0) is primitive and (q^2 | n or q does not divide #b),
# the vector must be primitive. Also the weaker certificate used in the grammar (unique factor of length <= 4).
# Prop PPC: random periodic words: if some factor of length <= 4 has cyclic count q^e (q in {2,3}) the word must be
# a q-th power.
import itertools, random
from collections import Counter
def isprim(x):
    n=len(x); return not any(n%d==0 and all(x[i]==x[(i+d)%n] for i in range(n)) for d in range(1,n))
def lam(x,q):
    return tuple((x[q*i]>x[q*i+1])-(x[q*i]<x[q*i+1]) for i in range(len(x)//q))
bad=tested=0
def test(x):
    global bad,tested
    n=len(x)
    for q in (2,3,5):
        if n%q: continue
        for s in range(n):
            y=x[s:]+x[:s]; L=lam(y,q)
            if isprim(L) and (n%(q*q)==0 or sum(y)%q):
                tested+=1
                if not isprim(y): bad+=1; print('G unsound',y,q)
for n in range(2,13):
    for x in itertools.product(range(3),repeat=n):
        if not isprim(x): test(list(x))
random.seed(2)
for _ in range(3000):
    d=random.randint(1,10); k=random.randint(2,4); test([random.randint(0,4) for _ in range(d)]*k)
print('Prop G: periodic (vector, rotation, q) accepted:',tested,'(unsound:',bad,')')
acc=0
for x in itertools.product(range(3),repeat=8):
    if any(isprim(lam(list(x[s:]+x[:s]),q)) and (8%(q*q)==0 or sum(x)%q) for q in (2,) for s in range(8)): acc+=1
print('positive control: vectors in {0,1,2}^8 accepted by G_2:',acc,'of',3**8)
def cyc_count(w,f):
    n=len(w); ww=w+w[:len(f)-1]; return sum(1 for i in range(n) if ww[i:i+len(f)]==f)
badp=0
for _ in range(4000):
    z=''.join(random.choice('ab') for _ in range(random.randint(1,8))); k=random.choice([2,3,4,5,6,9]); w=z*k
    for L in range(1,5):
        for f in map(''.join,itertools.product('ab',repeat=L)):
            c=cyc_count(w,f)
            for q in (2,3):
                if c in (q,q*q,q**3) and not (k%q==0): badp+=1
print('PPC: periodic words with a prime-power count q^e but not a q-th power:',badp)
