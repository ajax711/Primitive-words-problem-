"""Interval circuit for noncrossing mismatch selection, even lengths."""
from itertools import combinations
import sys
from rainbow import primes


def solve(n, binary, export=False):
    assert n%2 == 0
    half = n//2
    ps = list(primes(n))
    full = (1 << (len(ps)-1))-1
    if not export:
        from pysat.solvers import Cadical195
        sat = Cadical195()
    count = 2*n if export and not binary else n

    def new():
        nonlocal count
        count += 1
        return count

    cnf = []
    add = cnf.append if export else sat.add_clause
    edges = {}
    stars = [[] for _ in range(n)]
    for p in ps:
        lines = []
        for i in range(n//p):
            line = list(range(i,n,n//p))
            active = new()
            lines.append(active)
            for x,y in combinations(line,2):
                v = new()
                edges[x,y] = edges[y,x] = v
                add([-v,active])
                if binary:
                    a,b = x+1,y+1
                    for clause in [[a,b,-v],[-a,-b,-v],[a,-b,v],[-a,b,v]]:
                        add(clause)
                elif export:
                    # At most four colors, encoded by two bits per position.
                    a,b = x+1,y+1
                    for j in (0,n):
                        add([v,a+j,-b-j])
                        add([v,-a-j,b+j])
                    for u in (-1,1):
                        for t in (-1,1):
                            add([-v,u*a,u*b,t*(a+n),t*(b+n)])
            for x in line:
                stars[x].append(active)
                add([-active] + [edges[x,y] for y in line if y!=x])
            if not binary:
                for a,b,c in combinations(line,3):
                    x,y,z = edges[a,b],edges[b,c],edges[c,a]
                    for clause in [[-x,y,z],[x,-y,z],[x,y,-z]]:
                        add(clause)
        add(lines)
    add([edges[0,half]])
    if binary:
        add([1])
    elif export:
        assert len(ps) < 10  # reports/relabel.md
        for bit in (1,1+n,half+1,-half-1-n):
            add([bit])
    for s in stars:
        add([-x for x in s])

    # The state is forced true whenever the closed interval contains
    # noncrossing witnesses for each indicated odd prime.
    table = {}
    def get(i,length,mask):
        return table.get((i%n,length,mask))

    for length in range(1,half+1):
        for i in range(n):
            for mask in range(1,full+1):
                key = i,length,mask
                causes = []
                for off in (0,1):
                    old = get(i+off,length-1,mask)
                    if old:
                        causes.append([old])
                # Outermost chord starting at i. The other chords lie
                # inside it or in the remaining interval to its right.
                for k,p in enumerate(ps[1:]):
                    bit = 1<<k
                    if not bit & mask:
                        continue
                    rem = mask^bit
                    for d in range(n//p,length+1,n//p):
                        if not rem and d!=length:
                            continue
                        e = edges[i,(i+d)%n]
                        sub = rem
                        while True:
                            a = get(i,d,sub)
                            b = get(i+d,length-d,rem^sub)
                            if (not sub or a) and (sub==rem or b):
                                causes.append([v for v in (e,a,b) if v])
                            if not sub:
                                break
                            sub = (sub-1)&rem
                if causes:
                    dest = new()
                    table[key] = dest
                    for deps in causes:
                        add([dest]+[-v for v in deps])

    for i in range(half):
        for mask in range(full+1):
            a = get(i,half,mask)
            b = get(i+half,half,full^mask)
            if (not mask or a) and (mask==full or b):
                add([-v for v in (edges[i,i+half],a,b) if v])

    if export:
        print("p cnf",count,len(cnf))
        for c in cnf:
            print(*c,0)
        return
    print(n,binary,count,sat.nof_clauses(),flush=True)
    # Lazy transitivity beyond the individual prime lines.
    rounds = 0
    while sat.solve():
        m = sat.get_model()
        if binary:
            print('SAT', ''.join(str(int(x>0)) for x in m[:n]), flush=True)
            return
        adj = [[] for _ in range(n)]
        for (x,y),v in edges.items():
            if m[v-1]<0:
                adj[x].append(y)
        conflicts = 0
        labels = list(range(n))
        for x in range(n):
            queue = [x]
            prev = {x:None}
            for z in queue:
                labels[z] = min(labels[z],x)
                if z>x and (x,z) in edges and m[edges[x,z]-1]>0:
                    t = z
                    clause = [-edges[x,z]]
                    while t!=x:
                        clause.append(edges[t,prev[t]])
                        t = prev[t]
                    add(clause)
                    conflicts += 1
                for y in adj[z]:
                    if y not in prev:
                        prev[y]=z
                        queue.append(y)
        if not conflicts:
            print('SAT', labels, flush=True)
            return
        rounds += 1
    print(n,'UNSAT',rounds,sat.accum_stats(),flush=True)
    sat.delete()


if __name__ == '__main__':
    for number in sys.argv[2:]:
        solve(int(number),sys.argv[1].startswith('binary'),sys.argv[1].endswith('-cnf'))
