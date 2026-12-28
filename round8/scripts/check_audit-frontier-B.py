# Audit of frontier-B.md. (1) Lemma DA*: exhaustive over vectors in {0,1,2}^n, n <= 10, every axis c and both
# half-arcs H: if x_i <= x_{c-i} on H with strict somewhere, x must be primitive. (2) Lemma P2: random words.
import itertools, random
def prim(x):
    n=len(x); return not any(n%d==0 and all(x[i]==x[(i+d)%n] for i in range(n)) for d in range(1,n))
def halves(n,c2):
    # reflection i -> c2 - i (mod n); return the two open arcs between fixed points, or two maximal chord-end sets
    fixed=[i for i in range(n) if (2*i-c2)%n==0]
    if fixed:
        f=fixed[0]; arc=[]; i=(f+1)%n
        while i not in fixed and len(arc)<(n-1)//2 + (0 if len(fixed)==1 else n): arc.append(i); i=(i+1)%n
        return [arc,[(c2-i)%n for i in arc]]
    # no fixed points: chord ends i with i in a consecutive block of n/2 starting at the chord {i0, c2-i0}
    i0=next(i for i in range(n) if (c2-i)%n==(i+1)%n)
    arc=[(i0+1+k)%n for k in range(n//2)]
    return [arc,[(c2-i)%n for i in arc]]
viol=checked=0
for n in range(2,11):
    for x in itertools.product(range(3),repeat=n):
        for c2 in range(n):
            for H in halves(n,c2):
                if all(x[i]<=x[(c2-i)%n] for i in H) and any(x[i]<x[(c2-i)%n] for i in H):
                    checked+=1
                    if not prim(x): viol+=1; print('DA* violated',x,c2,H)
print('(1) DA*: certified (vector, axis, half) triples',checked,'non-primitive among them',viol)
random.seed(4); bad=0
def runs(w):
    r=[]; 
    for ch in w:
        if r and r[-1][0]==ch: r[-1][1]+=1
        else: r.append([ch,1])
    return r
def primw(w): return (w+w).find(w,1)==len(w)
for _ in range(20000):
    n=random.randint(2,24); w=''.join(random.choice('ab') for _ in range(n))
    if random.random()<0.3: k=random.randint(2,4); w=w[:max(1,n//k)]*k
    if 'a' not in w or 'b' not in w: continue
    i=next(j for j in range(len(w)) if w[j]=='a' and w[j-1]=='b'); v=w[i:]+w[:i]
    R=runs(v); P=tuple((R[2*j][1],R[2*j+1][1]) for j in range(len(R)//2))
    if primw(w)!=prim(P): bad+=1; print('P2 fails',w)
print('(2) P2: random words (30% powers), mismatches',bad)
