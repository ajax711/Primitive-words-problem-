"""Finite checks for the predictive stack encoding in stack-cost.md."""
from itertools import product


def check(f):
    paths = []
    for q in range(len(f)):
        orbit = []
        while q not in orbit:
            orbit.append(q)
            q = f[q]
        paths.append((orbit, orbit.index(q)))

    def visit(q, start, offset, z, saved, depth):
        path, entry = paths[start]
        assert q == path[offset]
        assert offset <= entry or z
        if not depth:
            return 1
        count = 1
        for new in range(len(f)):
            before = (start, offset, z, saved)
            if new == f[q]:
                s = start
                i = offset + 1 if offset + 1 < len(path) else entry
                h = z + (offset >= entry)
                stack = saved
            else:
                s, i, h = new, 0, 0
                stack = saved + ((start, offset, z),)
            count += visit(new, s, i, h, stack, depth-1)
            # Undo using only the encoded control, zero test and top.
            cycle, first = paths[s]
            if h:
                prev = i-1 if i != first else len(cycle)-1
                after = (s, prev, h-1, stack)
            elif i:
                after = (s, i-1, 0, stack)
            else:
                after = (*stack[-1], stack[:-1])
            assert before == after
        return count
    return sum(visit(q, q, 0, 0, (), 7) for q in range(len(f)))


if __name__ == '__main__':
    print("history prefixes", sum(check(f) for n in range(1, 4)
                                   for f in product(range(n), repeat=n)))
