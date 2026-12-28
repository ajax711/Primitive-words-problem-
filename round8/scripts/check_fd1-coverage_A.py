#!/usr/bin/env python3
# A3: FD1 (some letter axis, two window-1 pattern counts differing by 1) on all Lyndon words of length <= N. Usage: python3 check_fd1-coverage_A.py 18 (~1 min). Needs numpy and check_H-positive_A.py in the same directory.
import numpy as np, itertools, sys, importlib.util
spec=importlib.util.spec_from_file_location("h",__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"check_H-positive_A.py")); h=importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
def lyndon(n):
    w=[-1]; 
    while w:
        w[-1]+=1; m=len(w)
        if n%m==0 and m==n: yield tuple(w)
        while len(w)<n: w.append(w[len(w)-m])
        while w and w[-1]==1: w.pop()
for n in range(2,int(sys.argv[1])+1):
    tot=0; miss=[]
    for w in lyndon(n):
        tot+=1
        if not h.fd1(h.foldcounts(np.array(w,dtype=np.int64))): miss.append(''.join('ab'[c] for c in w))
    print(n,tot,"not in FD1:",len(miss),miss[:6])
