# Checks for uniform-moves-C.md Theorem U (family F_dbl). Standard library; runs in about a second.
# Family F_dbl: N = 6j b-runs; a-run vector r_i = L + D*[i = 0 mod 2j] + E*[i = 1 mod 3j]
from math import gcd
from itertools import product
def word(r): return ''.join('a'*x+'b' for x in r)
def is_prim(w):
    n=len(w); return all(w!=w[d:]+w[:d] for d in range(1,n) if n%d==0)
def periods_ok(w,d): n=len(w); return n%d==0 and w==w[d:]+w[:d]
def is_pow(w,p): n=len(w); return n%p==0 and periods_ok(w,n//p)
def cyc_counts(w,k):
    n=len(w); ww=w+w[:k]; c={}
    for t in range(1,k+1):
        for i in range(n):
            f=ww[i:i+t]; c[f]=c.get(f,0)+1
    return c
def vec(j,L,D,E,extra=()):
    N=6*j; r=[L+D*(i%(2*j)==0)+E*(i%(3*j)==1) for i in range(N)]
    for (i,x) in extra: r[i]+=x
    return r
bad=0; tot=0
for j in (1,2,3,4,5):
  for L in (3,4,5):
    for D,E in ((6,12),(12,6),(6,18)):
      r=vec(j,L,D,E); w=word(r); tot+=1
      ok=is_prim(w)
      g=0
      for v in cyc_counts(w,L).values(): g=gcd(g,v)
      ok&= g%6==0
      # NonSq piece pump: add E to runs 1+jZ not already 1 mod 3j -> cube, not square
      w2=word(vec(j,L,D,E,[(i,E) for i in range(6*j) if (i-1)%j==0 and i%(3*j)!=1]))
      ok&= is_pow(w2,3) and not is_pow(w2,2) and not is_prim(w2)
      # NonCube piece pump: add D to runs in jZ not 0 mod 2j -> square, not cube
      w3=word(vec(j,L,D,E,[(i,D) for i in range(6*j) if i%j==0 and i%(2*j)!=0]))
      ok&= is_pow(w3,2) and not is_pow(w3,3) and not is_prim(w3)
      # other primes p | len(w2/w3)? w2 cube is not p-th power for p>=5 unless; check
      for p in range(5,60):
          if all(p%q for q in range(2,p)):
              if is_pow(w2,p) and not is_pow(w2,3): ok=False
      if not ok: bad+=1; print('FAIL',j,L,D,E)
print('F_dbl checks',tot,'fail',bad)

# Identical marks (D = E), j >= 2: same pumps.
bad=tot=0
for j in (2,3,4,5,6,7):
  for L in (3,4):
    for D in (6,12):
      E=D; r=vec(j,L,D,E); w=word(r); tot+=1
      ok=is_prim(w)
      g=0
      for v in cyc_counts(w,L).values(): g=gcd(g,v)
      ok&= g%6==0
      w2=word(vec(j,L,D,E,[(i,E) for i in range(6*j) if (i-1)%j==0 and i%(3*j)!=1]))
      w3=word(vec(j,L,D,E,[(i,D) for i in range(6*j) if i%j==0 and i%(2*j)!=0]))
      ok&= is_pow(w2,3) and not is_pow(w2,2) and not is_pow(w2,9) and is_pow(w3,2) and not is_pow(w3,3) and not is_pow(w3,4)
      if not ok: bad+=1; print('FAIL id',j,L,D)
print('F_id (identical marks) checks',tot,'fail',bad)
