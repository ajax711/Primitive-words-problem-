"""Four hidden orders at sign period six. Run from the scripts directory or by path."""
from itertools import permutations, product, combinations
from six_support import tests


def vertices(t):
    return t | {(i+1) % 6 for i in t}


def rescued(supports):
    for p, q, r, s in permutations(supports, 4):
        if (p & q) & (r | s):
            continue
        if len(p & r) != 1 or len(q & s) != 1:
            continue
        excluded = vertices(p & q)
        if any(i != j for i in vertices(p & r) - excluded
                      for j in vertices(q & s) - excluded):
            return True
    return False


def check(todo, supports=()):
    if not todo:
        if not rescued(supports):
            raise AssertionError(supports)
        return 1
    t, *rest = todo
    count = 0
    for i in range(min(4, len(supports)+1)):
        new = list(supports)
        if i == len(new):
            new.append(t)
        else:
            new[i] &= t
        if new[i] and all(a & b for a, b in combinations(new, 2)):
            count += check(rest, new)
    return count


total = 0
for signs in product((-1, 0, 1), repeat=6):
    if min(signs) != -1 or max(signs) != 1 or signs[:3] == signs[3:] or signs[:2]*3 == signs:
        continue
    for sets in tests(signs):
        total += check(sorted(sets, key=len))
print(total, "four-order assignments handled by separate layers")
