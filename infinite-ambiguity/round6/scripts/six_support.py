"""Six visible sign sites, three hidden primes. Exhaust the blocker supports."""
from itertools import product, combinations


def tests(s):
    family = set()
    for i in range(6):
        for j in range(i % 2, 6, 2):
            if s[i] != s[(i+3) % 6] and s[i] != s[j]:
                family.add(frozenset((i, (i+3) % 6, j)))
    options = []
    for k in (2, 3):
        options.append([None])
        for i in range(k):
            if s[i] and len(set(s[i::k])) == 1:
                options[-1].append(frozenset(range(i, 6, k)))
                family.add(options[-1][-1])
    for pair in product(*options):
        yield [reduce_test(s,t,pair) for t in family if t not in pair]


def reduce_test(s,t,pair):
    for v in pair:
        if v:
            k=6//len(v)
            t=frozenset(i for i in t if i in v or set(range(i%k,6,k)) <= t)
    # A zero sign forces equality of the two neighboring coefficients.
    return frozenset(i for i in t if
                        (s[i-1] or (i-2) % 6 in t) and
                        (s[(i+1) % 6] or (i+2) % 6 in t))


def cover(todo, supports=()):
    if not todo:
        return True
    t, *rest = todo
    for i in range(min(3, len(supports)+1)):
        new = list(supports)
        if i == len(new):
            new.append(t)
        else:
            new[i] &= t
        if new[i] and all(a & b for a, b in combinations(new, 2)):
            if cover(rest, new):
                return True
    return False


count = 0
for s in product((-1, 0, 1), repeat=6):
    if min(s) != -1 or max(s) != 1 or s[:3] == s[3:] or s[:2]*3 == s:
        continue
    count += 1
    for ts in tests(s):
        if cover(sorted(ts,key=len)):
            raise AssertionError((s,ts))
print(count, "sign lists, no pairwise-intersecting cover")
