"""Independent check of Lemma A (blockcert2-B2.md §9.1): in a finite aperiodic monoid with minimal ideal K,
a m c = a c for all a, c in K, m in M. Monoids: transition monoids of random complete DFAs (3-5 states, 2-4 letters);
aperiodic = x^k = x^(k+1) for all x. Control: non-aperiodic monoids (expected failures).
Usage: python3 check_audit_lemmaA_D2.py TRIALS SEED (stdlib)"""
import random, sys
def monoid(gens, q):
    idt = tuple(range(q)); M = {idt}; fr = [idt]
    while fr:
        x = fr.pop(); 
        for g in gens:
            y = tuple(g[x[i]] for i in range(q))
            if y not in M: M.add(y); fr.append(y)
    return M
def mul(x, y): return tuple(y[x[i]] for i in range(len(x)))
def aperiodic(M):
    for x in M:
        p = x; seen = [x]
        for _ in range(len(M) + 1):
            n = mul(p, x)
            if n == p: break
            p = n
        else: return False
    return True
def min_ideal(M):
    # elements of minimal rank form the minimal ideal of a transformation monoid
    r = min(len(set(x)) for x in M); return [x for x in M if len(set(x)) == r]
def run(T, seed):
    rng = random.Random(seed); ap = nap = fa = fn = 0
    for _ in range(T):
        q = rng.randint(3, 5); k = rng.randint(2, 4)
        gens = [tuple(rng.randrange(q) for _ in range(q)) for _ in range(k)]
        M = monoid(gens, q)
        if len(M) > 400: continue
        K = min_ideal(M); A = aperiodic(M)
        bad = any(mul(mul(a, m), c) != mul(a, c) for a in K for c in K for m in rng.sample(sorted(M), min(30, len(M))))
        if A: ap += 1; fa += bad
        else: nap += 1; fn += bad
    print(f'aperiodic monoids {ap}: violations {fa}; non-aperiodic (control) {nap}: with failures {fn}')
A = sys.argv[1:] + [None] * 2
run(int(A[0] or 400), int(A[1] or 1))
