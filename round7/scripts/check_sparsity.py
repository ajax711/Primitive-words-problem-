#!/usr/bin/env python3
"""Checks for round7/reports/sparsity.md (standard library, a few seconds).
Chain pieces with ratios in {2,4} and offset digits chosen by residue (v odd -> (2,1), v = 0 mod 4 -> (4,0), v = 2 mod 4 -> (4,2)).
 A  one side: every x in a shell has exactly one (ratio word, offset) chain representation, and many words occur
 B  both sides (mirrored chains need the same word): how often x and y share their word
"""
import itertools
def rep(x):
    """descending division with remainder digits: returns the unique ratio word and digits, or None"""
    M = len(x); lam = 0; word = []; dig = []
    for l in range(M-1, 0, -1):
        v = x[l]-lam
        if v < 0: return None
        r, d = (2, 1) if v % 2 else ((4, 0) if v % 4 == 0 else (4, 2))
        word.append(r); dig.append(d); lam = (v-d)//r
    if x[0]-lam < 0: return None
    return tuple(word[::-1]), tuple(dig[::-1])
for M, R in ((3, 8), (4, 8), (5, 6)):
    pts = list(itertools.product(range(R, 2*R), repeat=M))
    reps = {x: rep(x) for x in pts}
    assert all(r is not None for r in reps.values())
    words = {r[0] for r in reps.values()}
    same = sum(reps[x][0] == reps[y][0] for x in pts for y in pts if x != y)
    tot = len(pts)*(len(pts)-1)
    print(f"M={M} shell [{R},{2*R}): every x has exactly one representation; {len(words)} of {2**(M-1)} ratio words occur; "
          f"pairs x != y with the same word: {same}/{tot} = {same/tot:.3f}")
print("ALL CHECKS PASSED")
