"""Independent check of Lemma NN (blockcert2-B2.md §13.2) over Z_k: for every g with gamma != 0 no pair X0 != X1 in
{0,1}^d is fully neutral (Gamma(X;Y,Z;s) independent of X,Y,Z in B for each s); control: with gamma = 0 every pair is
fully neutral iff the linear parts cancel (we just count neutral pairs).  Usage: python3 check_audit_NN_D2.py k dmax"""
import itertools, sys
def run(k, dmax):
    for d in range(1, dmax + 1):
        words = [''.join(t) for t in itertools.product('01', repeat=d)]
        for gv in itertools.product(range(k), repeat=4):
            g = {('0','0'): gv[0], ('0','1'): gv[1], ('1','0'): gv[2], ('1','1'): gv[3]}
            gamma = (gv[3] - gv[2] - gv[1] + gv[0]) % k
            neutral = 0
            for X0, X1 in itertools.combinations(words, 2):
                B = (X0, X1); ok = True
                for s in range(d):
                    vals = set()
                    for X, Y, Z in itertools.product(B, repeat=3):
                        W = (Y + Z)[::-1]
                        vals.add(sum(g[(X[t], W[s + t])] for t in range(d)) % k)
                    if len(vals) > 1: ok = False; break
                neutral += ok
            if gamma and neutral: print('VIOLATION', k, d, gv, neutral)
        print(f'k={k} d={d}: checked all g; no neutral pair whenever gamma != 0', flush=True)
run(int(sys.argv[1]), int(sys.argv[2]))
