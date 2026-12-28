#!/usr/bin/env python3
"""A3 (fold-kernel-A.md sec. 6): overlay chain of a letter fold of a word with runs in {L, L+D} (tokens a^r b).
State Delta = (offset of next left b) - (offset of next right b). Delta<0: left event, Delta += r+1; Delta>0: right event,
Delta -= r+1; Delta=0: (b,b) event, Delta += r_l - r_r; r uniform in {L, L+D}. Prints the closed communicating classes
(recurrent classes) reachable from every start state. Usage: python3 check_overlay-chain_A.py L D"""
import sys
L, D = int(sys.argv[1]), int(sys.argv[2]); B = L + D + 1
S = list(range(-B, B + 1))
def succ(d):
    if d < 0: return {d + L + 1, d + L + D + 1}
    if d > 0: return {d - L - 1, d - L - D - 1}
    return {0, D, -D}
reach = {}
for s in S:
    seen = {s}; st = [s]
    while st:
        u = st.pop()
        for v in succ(u):
            if v not in seen: seen.add(v); st.append(v)
    reach[s] = seen
rec = [s for s in S if all(s in reach[t] for t in reach[s])]
classes = {frozenset(reach[s]) for s in rec}
print("L, D =", L, D, "| recurrent classes:", len(classes), "| sizes:", [len(c) for c in classes],
      "| every start reaches it:", all(any(c <= reach[s] for c in classes) for s in S))
