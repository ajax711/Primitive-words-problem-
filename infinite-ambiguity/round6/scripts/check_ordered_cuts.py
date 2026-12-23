"""Enumerate the switch orders, including ignored seams, in ordered-cuts.md."""
from itertools import permutations, product

cases = blocked = successful_orders = 0
for d in product(range(-3, 4), repeat=3):
    for treated in product((False, True), repeat=3):
        cases += 1
        good = 0
        for order in permutations(range(3)):
            seen = set()
            for step in range(4):
                switched = set(order[:step])
                # Seam i joins part i-1 to part i.
                excess = [((i-1) % 3 in switched) * v - (i in switched) * v
                          for i, v in enumerate(d)]
                if any(t and x > 0 for t, x in zip(treated, excess)):
                    break
                seen.update(i for i, x in enumerate(excess) if x < 0 and treated[i])
            else:
                assert seen == {i for i in range(3) if treated[i] and d[i]}
                good += 1
        assert (good == 0) == (all(treated) and (min(d) > 0 or max(d) < 0))
        blocked += good == 0
        successful_orders += good
print(cases, "cases,", blocked, "cycles,", successful_orders, "legal orders")
