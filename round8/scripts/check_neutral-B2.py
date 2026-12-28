"""B2 wave 7: exhaustive search for fully neutral 2-block alphabets for g(a,b) = [a = b = 1] in Z_o
(every windowed block contribution independent of the block and of its two mirrored context blocks, at every shift).
Lemma NN says none exist. Usage: python3 check_neutral-B2.py O DMAX"""
import itertools, sys
# Z_o, g(a,b)=[a=b=1]: search X0 != X1 of length d with Gamma(i;Y,Z;s) constant over i,Y,Z for each s
o = int(sys.argv[1]); dmax = int(sys.argv[2])
for d in range(2, dmax+1):
    found = []
    words = [tuple((v >> k) & 1 for k in range(d)) for v in range(2**d)]
    for X0, X1 in itertools.combinations(words, 2):
        B = (X0, X1); ok = True
        for s in range(d):
            vals = set()
            for Y in B:
                for Z in B:
                    W = (Y + Z)[::-1]   # reversed concatenation; window starting at s
                    for X in B:
                        vals.add(sum(X[t] * W[s + t] for t in range(d)) % o)
                    if len(vals) > 1: break
                if len(vals) > 1: break
            if len(vals) > 1: ok = False; break
        if ok: found.append((''.join(map(str,X0)), ''.join(map(str,X1))))
    print(d, len(found), found[:4])
