"""B2 wave 7: saturation of one-sided exists-cut group folds, L = E . Sigma*, where
E = {u : prod_{t < |u|/2} g(u_t, u_{|u|-1-t}) in T} (S3-valued, T = one element; |u| >= cmin).
For a block alphabet B, the words in B* with NO prefix witness form a prefix-closed set W.
If W is finite (depth K), L is constant (positive) on B^m for m > K, with certificates of 0 blocks.
If W is infinite, positives need late witnesses (fold of the whole prefix), and certificates can be large.
We compute the depth of W up to a cap, for random blocks and for the run alphabet B_*.
Classes: finite (constant positive beyond depth K), all-negative (no witness up to cap: constant negative so far),
mixed (W infinite up to cap but some words positive: the problematic case).
Usage: python3 check_exists-cut-B2.py TRIALS D CAP SEED CMIN_BLOCKS"""
import sys, random, itertools
P = list(itertools.permutations(range(3)))
def mul(p, q): return tuple(q[p[i]] for i in range(3))
def has_witness_ending(w, g, T, lo, hi, cmin):
    for c in range(max(lo, cmin), hi + 1):
        x = (0, 1, 2)
        for t in range(c // 2):
            x = mul(x, g[(w[t], w[c - 1 - t])])
        if x in T: return True
    return False
def depth(B, g, T, cap, cmin):
    frontier = ['']; k = 0
    while frontier and k < cap:
        new = []
        for u in frontier:
            for X in B:
                v = u + X
                if not has_witness_ending(v, g, T, len(u) + 1, len(v), cmin): new.append(v)
        frontier = new; k += 1
        if len(frontier) > 4000:
            return (k, 'all-negative' if len(frontier) == len(B) ** k else 'mixed-wide')
    if not frontier: return (k, 'finite')
    return (k, 'all-negative' if len(frontier) == len(B) ** k else 'mixed-cap')
def main():
    trials, D, cap, seed, cminb = map(int, sys.argv[1:6]); rng = random.Random(seed)
    stats = {'rand': {}, 'run': {}}
    for tr in range(trials):
        g = {(x, y): rng.choice(P) for x in '01' for y in '01'}
        T = {rng.choice(P)}
        Br = [''.join(rng.choice('01') for _ in range(D)) for _ in range(2)]
        Bs = ['0' * D, '0' * 2 + '1' * 6 + '0' * (D - 8)]
        for name, B in (('rand', Br), ('run', Bs)):
            k, kind = depth(B, g, T, cap, cminb * D)
            stats[name][kind] = stats[name].get(kind, 0) + 1
    print('classes per alphabet:', stats)
main()
