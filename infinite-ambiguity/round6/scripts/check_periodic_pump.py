"""Finite tests for the orbit argument and signed-lattice lifting."""
from itertools import product
from math import gcd


def check_orbits():
    count = 0
    for m in range(2, 11):
        for p in (2,3,5,7):
            if m % p:
                continue
            r = m//p
            choices = [v for v in product((-1,0,1), repeat=p) if not sum(v)]
            for orbits in product(choices, repeat=r):
                g = sum(zip(*orbits), ())
                if not any(g):
                    continue
                for q in range(1,m+1):
                    if gcd(p,q)>1:
                        continue
                    bad = [i%r for i in range(m) if g[i]!=g[(i+q)%m]]
                    assert len(bad) != len(set(bad))
                    count += 1
    return count


def check_lift():
    # Use equal pairs 0,1 and 2,3 with p=2, plus large columns 1,2 and 3,0.
    # For p=2 the alternating row is not a separator (its orbit sums are ±2).
    count = 0
    for a,b,c,d in product(range(1,5), repeat=4):
        L = 2*a*b*c*d
        for z in product(range(-2,1),repeat=4):
            # Additional singleton increments at all four vertices.
            # Signed solution has singleton coefficients z and all F zero.
            extra = [L if t<0 else 0 for t in z]
            x,y,u,v = extra
            # Find signed edge coefficients so the projected vector vanishes.
            # In projection edge 01 gives (1,1), edge 12 gives (-1,1).
            da = (u-x+v-y)//(2*a)
            db = (v-y-u+x)//(2*b)
            assert all(t+e>=0 for t,e in zip(z,extra))
            s = 1+abs(da)+abs(db)
            mult = [da+s*L//a,db+s*L//b,s*L//c,s*L//d]
            assert min(mult)>=0
            edges = [i*j for i,j in zip(mult,(a,b,c,d))]
            word = [extra[i]+edges[i-1]+edges[i] for i in range(4)]
            assert word[:2]==word[2:]
            count += 1
    return count


if __name__ == '__main__':
    print(check_orbits(), "nonzero zero-sum orbit cases")
    print(check_lift(), "signed lifts")
