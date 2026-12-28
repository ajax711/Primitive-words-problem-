#!/usr/bin/env python3
"""Round 8, agent A, wave 3: double shared-gap family vs single anchors. Usage: python3 check_resist_dsg_A.py n trials (n=2310, 60 trials: about 3 min)."""
import sys, random, itertools
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_resist_A import *
def pa(n, p):
    q = 1
    while n % (q*p) == 0: q *= p
    return q
def dsg(n, p1, p2, s1, s2, w):
    x = [0]*n
    for i in range(n):
        x[i] = w[0]*((i - s1) % (n//p1) == 0) + w[1]*((i - s1) % pa(n,p1) == 0) \
             + w[2]*((i - s2) % (n//p2) == 0) + w[3]*((i - s2) % pa(n,p2) == 0)
    return x
n = int(sys.argv[1]); rnd = random.Random(1); B = betaset(n); ps = primes(n)
res = {0:0, 1:0, 2:0}; tot = 0
for trial in range(int(sys.argv[2])):
    p1, p2 = rnd.sample(ps, 2); s1 = 0; s2 = rnd.randrange(n)
    w = [rnd.choice([1,2,3]) for _ in range(4)]
    x = dsg(n, p1, p2, s1, s2, w)
    if not primitive(x): continue
    tot += 1
    for t in (0, 1, 2):
        if cert_C1(x, t, B) is None: res[t] += 1
        else: break
    if cert_C1(x, 2, B) is None: print("resists t=2:", p1, p2, s2, w)
print(n, "double shared-gap vectors:", tot, "resisting t=0,1,2 (cumulative counts of failures):", res)
