#!/usr/bin/env python3
"""Small CFG toolkit (stdlib). Grammar: dict nonterminal -> list of tuples of symbols.
Terminals are the strings 'a' and 'b'; every other symbol must be a key of the dict.
recognize(G, start, word): Earley recognizer with nullable completion (Aycock-Horspool fix)."""

def nullable_set(G):
    N = set(); ch = True
    while ch:
        ch = False
        for A, rs in G.items():
            if A in N: continue
            for r in rs:
                if all(s in N for s in r):
                    N.add(A); ch = True; break
    return N

class Parser:
    def __init__(self, G, start):
        self.G = G; self.start = start; self.N = nullable_set(G)
        for A, rs in G.items():
            for r in rs:
                for s in r:
                    assert s in ('a', 'b') or s in G, (A, r, s)
    def accepts(self, w):
        G, N = self.G, self.N
        n = len(w)
        items = [set() for _ in range(n + 1)]
        expect = [dict() for _ in range(n + 1)]
        for k in range(n + 1):
            agenda = []
            def add(it):
                if it not in items[k]:
                    items[k].add(it); agenda.append(it)
            if k == 0:
                for i in range(len(G[self.start])): add((self.start, i, 0, 0))
            else:
                for it in list(items[k]): agenda.append(it)
            predicted = set()
            while agenda:
                it = agenda.pop()
                A, ri, dot, org = it
                rhs = G[A][ri]
                if dot < len(rhs):
                    s = rhs[dot]
                    if s == 'a' or s == 'b':
                        if k < n and w[k] == s:
                            items[k + 1].add((A, ri, dot + 1, org))
                    else:
                        expect[k].setdefault(s, []).append(it)
                        if s not in predicted:
                            predicted.add(s)
                            for j in range(len(G[s])): add((s, j, 0, k))
                        if s in N:
                            add((A, ri, dot + 1, org))
                else:
                    if org == k:
                        if A in N:
                            pass  # handled by nullable shortcut
                        continue
                    for it2 in expect[org].get(A, ()):
                        add((it2[0], it2[1], it2[2] + 1, it2[3]))
        return any(A == self.start and dot == len(G[A][ri]) and org == 0
                   for (A, ri, dot, org) in items[n])

def size(G):
    return sum(len(rs) for rs in G.values()), len(G)

def word_of(x):
    return ''.join('a' + 'b' * v for v in x)

def is_primitive(w):
    n = len(w)
    if n == 0: return False
    return (w + w).find(w, 1) == n
