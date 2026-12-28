#!/usr/bin/env python3
# Agent B wave 8b: Prop. G' coverage of O1 order types (alpha>beta and alpha<beta) for all coprime p<R<=80 with a prime q<=7 dividing n. Run from round8/scripts. 2 s.
import importlib.util
from math import gcd
spec=importlib.util.spec_from_file_location('G','check_grouping-B.py'); G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
tot=fail=0; fails=[]
for p in range(2,81):
  for R in range(p+1,81):
    if gcd(p,R)!=1: continue
    n=p*R
    for gt in (True,False):
      x=[(2 if gt else 1) if (i%p==0 or i%R==0) else (1 if gt else 2) for i in range(n)]
      if not any(n%q==0 for q in (2,3,5,7)): continue
      tot+=1
      if not G.cert_G2(x): fail+=1; fails.append((p,R,gt))
print('O1 types with some q<=7 | n, p<R<=80:',tot,'not covered by G2:',fail,fails[:5])
