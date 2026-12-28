"""Independent check of Theorem EL (blockcert-B.md §2): random NFAs over pair letters (outside-in fold, centre
relation for odd length), common first half H, second halves coloured by (mu(zip(H,T^R)), mu(zip(T,H^R)));
all z in B^m (m <= MMAX, 3 blocks of the largest class) must have equal membership.  Control: blocks with the
same H but different colours.  Usage: python3 check_audit_EL_D2.py TRIALS H MMAX SEED (stdlib)"""
import random, sys, itertools
def run(trials, h, MMAX, seed):
    rng = random.Random(seed); nonconst = ctrl = ctrl_n = 0
    for _ in range(trials):
        q = rng.randint(2, 5)
        delta = {(s, x, y): frozenset(t for t in range(q) if rng.random() < 0.35) for s in range(q) for x in '01' for y in '01'}
        S = frozenset(s for s in range(q) if rng.random() < 0.5) or frozenset([0])
        F = frozenset(s for s in range(q) if rng.random() < 0.5)
        Cen = {(s, c) for s in range(q) for c in '01' if rng.random() < 0.5}
        def member(w):
            cur = S; n = len(w)
            for i in range(n // 2):
                cur = frozenset(t for s in cur for t in delta[(s, w[i], w[n - 1 - i])])
            if n % 2 == 0: return bool(cur & F)
            return any((s, w[n // 2]) in Cen for s in cur)
        def mu(pairs):  # relation as frozenset of (s,t)
            rel = {(s, s) for s in range(q)}
            for (x, y) in pairs:
                rel = {(s, u) for (s, t) in rel for u in delta[(t, x, y)]}
            return frozenset(rel)
        H = ''.join(rng.choice('01') for _ in range(h))
        cls = {}
        for T in itertools.product('01', repeat=h):
            T = ''.join(T)
            key = (mu(zip(H, T[::-1])), mu(zip(T, H[::-1])))
            cls.setdefault(key, []).append(T)
        big = max(cls.values(), key=len)
        if len(big) < 2: continue
        B = [H + T for T in big[:3]]
        for m in range(1, MMAX + 1):
            vals = {member(''.join(z)) for z in itertools.product(B, repeat=m)}
            if len(vals) > 1: nonconst += 1
        keys = list(cls)
        if len(keys) >= 2:
            B2 = [H + cls[keys[0]][0], H + cls[keys[1]][0]]
            ctrl_n += 1
            if any(len({member(''.join(z)) for z in itertools.product(B2, repeat=m)}) > 1 for m in range(1, MMAX + 1)): ctrl += 1
    print(f'non-constant (B, m) cases: {nonconst}; control non-constant: {ctrl}/{ctrl_n}')
A = sys.argv[1:] + [None] * 4
run(int(A[0] or 200), int(A[1] or 6), int(A[2] or 6), int(A[3] or 1))
