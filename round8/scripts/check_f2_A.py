#!/usr/bin/env python3
"""Round 8, agent A, wave 4: two-lattice family F2, x = 1_{a+(n/p)Z} + c*1_{b+(n/q)Z}, against the flat class W(t)
of check_conjW_A.py. Usage (from the repo root): python3 round8/scripts/check_f2_A.py 2310 7 11 4  (about 2 min)."""
import sys, random
sys.path.insert(0, 'round8/scripts')
import check_conjW_A as W
from check_conjW_A import certW, primes, primitive
n = int(sys.argv[1]); p = int(sys.argv[2]); q = int(sys.argv[3]); rnd = random.Random(3)
for trial in range(int(sys.argv[4])):
    a = 0; b = rnd.randrange(n); c = rnd.choice([2, 3])
    x = [int(i % (n // p) == a % (n // p)) + c * int(i % (n // q) == b % (n // q)) for i in range(n)]
    if not primitive(x): continue
    res = [certW(x, t) is not None for t in (0, 1, 2, 3)]
    print("b =", b, "c =", c, "W(t) for t=0..3:", res, flush=True)
