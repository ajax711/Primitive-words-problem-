#!/usr/bin/env python3
"""Agent B wave 4: obstruction families O1/O2 of uniform-chords-B.md. Part 1: binary words u(p,R)=1_{pZ u RZ} and their block
images (a->ab, b->abb) against the certificate battery; part 2: minimum mismatch count r and class sizes over all axes.
Run from round8/scripts. ~3 min."""
import sys
sys.argv=['x']
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'check_uniform-Fnp-B.py')).read().replace("if __name__ == '__main__':\n    main()",""))
from math import gcd
def u(p,R):
    n=p*R; return ''.join('a' if (i%p==0 or i%R==0) else 'b' for i in range(n))
for p in (2,3,5,7,11,13):
    for R in range(2,40):
        if gcd(p,R)!=1 or R==1: continue
        w=u(p,R)
        if not primitive_word(w): print('nonprim',p,R); continue
        h=[nm for nm,f in CF_CERTS if f(w)]
        # also its gap-word image ab^1 / ab^2
        w2=''.join('ab' if ch=='a' else 'abb' for ch in w)
        h2=[nm for nm,f in CF_CERTS if f(w2)]
        if not h or not h2: print(p,R,len(w),'letter:',h,' blockimage:',h2)
from math import gcd
def stats(x):
    best=None
    for order in gap_axes(x):
        D=[abs(x[i]-x[j]) for i,j in order if x[i]!=x[j]]
        r=len(D)
        if r==0: continue
        cls={}
        for v in D: cls[v]=cls.get(v,0)+1
        key=(r,tuple(sorted(cls.values())))
        if best is None or key<best: best=key
    return best
print('H(p,R) two-valued: min over axes of (r, class sizes)')
for p,R in ((5,6),(5,7),(7,8),(7,9),(11,12),(5,12),(13,14)):
    n=p*R; x=[2 if (i%p==0 or i%R==0) else 1 for i in range(n)]
    print(p,R,stats(x))
print('F(n,p) escapes, p>=5')
for n,p in ((30,5),(42,7),(66,11),(210,7)):
    for u0 in orders():
        prim = (u0[0] != u0[2] or u0[1] != u0[3]) and (u0[0] != u0[1] or u0[2] != u0[3])
        if not prim: continue
        u=tuple(v+1 for v in u0); w=word(Fvec(n,p,u))
        if any(f(w) for _,f in CF_CERTS): continue
        x=Fvec(n,p,u)
        print(n,p,u0,stats(x))
print('u(p,R) binary, its own gap vector g: min (r, class sizes) over axes; also smallest r having two classes')
for p,R in ((5,6),(7,8),(11,12),(11,13),(13,14),(13,17),(17,18),(19,23)):
    n=p*R; A=[i for i in range(n) if i%p==0 or i%R==0]
    g=[(A[(j+1)%len(A)]-A[j])%n for j in range(len(A))]
    best=None; best2=None
    for order in gap_axes(g):
        D=[abs(g[i]-g[j]) for i,j in order if g[i]!=g[j]]
        if not D: continue
        cls={}
        for v in D: cls[v]=cls.get(v,0)+1
        key=(len(D),tuple(sorted(cls.values())))
        if best is None or key<best: best=key
        if len(cls)>1 and (best2 is None or key<best2): best2=key
    print(p,R,'len(g)=',len(g),best,best2)
