# Audit of derivedfold-A.md. (1) Prop 2(iii): every mechanical sequence s_j = ceil(((j+1)p-th)/q) - ceil((jp-th)/q),
# gcd(p,q)=1, q>=3, th not an integer, has a reflection of Z_q whose mismatch set is one adjacent pair.
# (2) Scope of Prop 1: general two-spike words x = c*1 + (y-c) e_0 + (z-c) e_{n/2} against A's sandwich union.
import importlib.util, sys
from math import ceil, gcd
from fractions import Fraction as F
from collections import Counter
bad=tot=0
for p in range(1,30):
  for q in range(3,30):
    if gcd(p,q)!=1: continue
    for num in range(1,40):
      th=F(num,7)
      if th.denominator==1: continue
      s=[ceil((F((j+1)*p)-th)/q)-ceil((F(j*p)-th)/q) for j in range(q)]
      tot+=1
      if not any(len(M)==2 and (M[1]-M[0])%q in (1,q-1) for M in ([j for j in range(q) if s[j]!=s[(t-j)%q]] for t in range(q))): bad+=1
print('(1) mechanical sequences',tot,'without an adjacent single mismatched pair:',bad)
sys.argv=['x']
spec=importlib.util.spec_from_file_location('DF','round8/scripts/check_derivedfold_A.py'); M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
res=Counter(); miss=set()
for n in range(6,31,2):
  for c in range(0,5):
    for y in range(0,8):
      for z in range(0,8):
        if y==z or y==c or z==c: continue
        x=[c]*n; x[0]=y; x[n//2]=z
        inside=M.in_sandwich(M.word_of_gaps(x)); res[(abs(y-z)%2,inside)]+=1
        if not inside: miss.add((c,y,z))
print('(2) general T words, (|y-z| mod 2, in A sandwich): counts',dict(res))
print('    example uncovered (c,y,z):',sorted(miss)[:8],'... total patterns',len(miss))
# (3) Added 17:2x: the general two-spike family is inside B's dominance certificate DA* (frontier-B, audited):
# the axis i -> h - i (h = n/2) matches every chord except {0, h}; on the half-arc containing the larger spike the
# inequality x_i >= x_{h-i} holds with strictness at that spike. Test DA* directly on every general T vector.
def da_star(x):
    n=len(x)
    for c2 in range(n):
        fixed=[i for i in range(n) if (2*i-c2)%n==0]
        if fixed:
            f=fixed[0]; arc=[]; i=(f+1)%n
            while i not in fixed and len(arc)<(n-1)//2+(0 if len(fixed)==1 else n): arc.append(i); i=(i+1)%n
        else:
            i0=next(i for i in range(n) if (c2-i)%n==(i+1)%n); arc=[(i0+1+k)%n for k in range(n//2)]
        for H in (arc,[(c2-i)%n for i in arc]):
            if all(x[i]<=x[(c2-i)%n] for i in H) and any(x[i]<x[(c2-i)%n] for i in H): return True
    return False
tot=cov=0
for n in range(4,41,2):
  for c in range(0,5):
    for y in range(0,8):
      for z in range(0,8):
        if y==z or y==c or z==c: continue
        x=[c]*n; x[0]=y; x[n//2]=z; tot+=1; cov+=da_star(x)
print('(3) general T vectors n<=40:',tot,'covered by DA*:',cov)
