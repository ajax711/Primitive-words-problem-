# Audit note on hfamily-C 4.5: F_m = Q ∩ (a+b)^m equals swap(rev(Q ∩ (ab+)^m)). Brute-force check for small m and runs.
import itertools
def prim(w): return (w+w).find(w,1)==len(w)
sw=str.maketrans('ab','ba'); bad=tot=0
for m in range(1,7):
    for r in itertools.product(range(1,5),repeat=m):
        w=''.join('a'*x+'b' for x in r); u=w[::-1].translate(sw)   # u in (ab+)^m
        assert u.startswith('a') and all(len(t)>0 for t in u.split('a')[1:])
        tot+=1; bad+= prim(w)!=prim(u)
print('m<=6, runs<=4: words',tot,'primitivity mismatches',bad)
