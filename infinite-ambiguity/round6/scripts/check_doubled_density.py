"""Finite combinatorial checks for doubled-density.md."""
from itertools import combinations, product


def periods():
    count = 0
    for n in range(1,10):
        for y in product((1,2),repeat=n):
            x = list(y+y)
            x[0] += 1
            assert not any(x==x[i:]+x[:i] for i in range(1,len(x)))
            count += 1
    return count


def reduction():
    count = 0
    for n in range(2,7):
        m = 2*n
        sets = [set(c) for size in range(1,5)
                for c in combinations(range(m),size)]
        for a,b in combinations(sets,2):
            if a&b:
                continue
            labels = [i in a for i in sorted(a|b)]
            if sum(x!=y for x,y in zip(labels,labels[1:]+labels[:1]))>2:
                continue
            assert len({x%n for x in a})==len(a) or len({x%n for x in b})==len(b)
            count += 1
    return count


def port():
    # alpha=delta/8. Scale by 16T, allowing a port replacement of 2T.
    count = 0
    for delta in range(1,25):
        for neg in range(1,65):
            pos = 64-neg
            for port_mass in range(5):
                if 800*(pos-neg+2*port_mass) >= delta*64:
                    continue
                bound = pos*(1600-7*delta)-neg*(1600+7*delta)+port_mass*3200
                assert bound < -4*delta*64
                count += 1
    return count


if __name__ == "__main__":
    print(periods(),"primitive lists")
    print(reduction(),"nonalternating pairs")
    print(port(),"endpoint inequalities")
