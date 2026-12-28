#!/usr/bin/env python3
"""Agent B wave 6: Proposition F of fold-moves-B.md. Every word of C's family F_dbl (uniform-moves-C.md), after the
letter swap a<->b, is certified by C_r (gap level) and has a rotation in L(G_R) (check_prime-chords-B.py, audited).
Also checks the explicit axes of the proof: c = 3 for j >= 3, c = 6 for j = 2. ~5 s."""
import sys, importlib.util
spec=importlib.util.spec_from_file_location('U',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'check_uniform-Fnp-B.py')); U=importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
spec=importlib.util.spec_from_file_location('PC',__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'check_prime-chords-B.py')); PC=importlib.util.module_from_spec(spec); spec.loader.exec_module(PC)
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cfg import Parser
P=Parser(PC.build(),'S')
def swapped(j,L,D,E):
    N=6*j; return ''.join('a'+'b'*(L+D*(i%(2*j)==0)+E*(i%(3*j)==1)) for i in range(N))
bad=0;tot=0
for j in (1,2,3,4,5,6,7,8,10,13):
  for L in (1,2,3):
    for D in range(1,9):
      for E in range(1,9):
        if D==E: continue
        w=swapped(j,L,D,E); tot+=1
        if not U.cert_CR(w): bad+=1; print('nocert',j,L,D,E)
print('predicate C_r on swapped F_dbl:',tot,'missed',bad)
# grammar membership for a sample
ok=0;t=0
for j in (1,2,3,4):
  for (L,D,E) in ((1,1,2),(2,3,1),(1,4,2),(3,2,5)):
    w=swapped(j,L,D,E); t+=1
    if any(P.accepts(w[r:]+w[:r]) for r in range(len(w)) if w[r]=='a'): ok+=1
    else: print('grammar miss',j,L,D,E)
print('G_R contains a rotation:',ok,'/',t)
# explicit axes of the proof
def axis_ok(j, c):
    N = 6 * j
    lab = ['L'] * N
    for i in range(N):
        if i % (2 * j) == 0: lab[i] = 'D'
        if i % (3 * j) == 1: lab[i] = 'E' if lab[i] == 'L' else 'DE'
    mis = []
    # chords of i -> c - i ordered from the centre c/2
    if c % 2 == 1:
        pairs = [((c + 1) // 2 + t, (c - 1) // 2 - t) for t in range(N // 2)]
    else:
        pairs = [(c // 2 + t, c // 2 - t) for t in range(1, N // 2)]
    kinds = [frozenset((lab[i % N], lab[j % N])) for i, j in pairs]
    mis = [(t, k) for t, k in enumerate(kinds) if len(k) == 2]
    return len(mis) == 5 and all('L' in k for _, k in mis) and any(
        b[0] - a[0] == 1 and a[1] != b[1] for a, b in zip(mis, mis[1:]))
print('axis c=6 for j=2:', axis_ok(2, 6), '; axis c=3 for j=3..200:', all(axis_ok(j, 3) for j in range(3, 201)))
