"""Arithmetic checks for both fixed grammar families in two-sector-example.md."""
from itertools import product
from math import prod


def choices(r, cube):
    return list(product((0, 1), repeat=r//2)) if cube else list(range(r))


def parameters(r, family, choice, cube):
    eps = [0]*r
    if cube:
        w = []
        for j, b in enumerate(choice):
            w.extend((24, 8) if b else (8, 24))
            eps[2*j] = (1+family)*b
    else:
        w = [4]*r
        if family == 0:
            w[choice] = 12
            eps[choice] = 1
    return w, eps


def recover(x, w, eps, end):
    c = [x[-1] - end]
    for i in reversed(range(1, len(w))):
        c.append(x[i] - eps[i] - w[i]*c[-1])
    c.reverse()
    p = x[0] - w[0]*c[0] - eps[0]
    assert min(c) > 0 and p > 0
    assert [p]+c == [x[i]-eps[i]-w[i]*c[i] for i in range(len(w))]+[x[-1]-end]
    return p


def row(w):
    a = [1]
    for v in w:
        a.append(-a[-1]*v)
    return a


def realize(r, cube):
    scale = 8**r*3**(r//2) if cube else 3*4**r
    D = 16*scale if cube else 8*scale
    tail = [40**i for i in reversed(range(r))]
    data = [[D*9*v for v in [peak*40**r]+tail] for peak in (100,70)]*2
    data[0] = data[0].copy()
    data[0][0] += D
    lines = set()
    for a,b in product(choices(r,cube), choices(r,cube) if cube else [0]):
        vals, normal = [], []
        for j,end in enumerate((12,4,0,8) if cube else (6,6,0,12)):
            w,e = parameters(r, j%2, (a,b)[j%2], cube)
            vals.append(recover(data[j], w, e, end))
            normal.extend([v*(1,-1,-1,1)[j] for v in row(w)])
        assert vals[0]-vals[1] == vals[2]-vals[3] > 0
        assert sum(u*v for u,v in zip(normal,sum(data,[]))) == D
        lines.add(tuple(normal))
    assert len(lines) == (2**r if cube else r)
    return len(lines)


def possible(r, family, cube):
    x = [17*i*i+1 for i in range(r+1)]
    for bit in choices(r,cube) if cube or family == 0 else [0]:
        w,e = parameters(r,family,bit,cube)
        yield sum(z*(v-d) for z,v,d in zip(row(w),x,e+[0]))


def violations(cube):
    tested = 0
    for r,l in product((2,4,6,8), repeat=2):
        a,b = list(possible(r,0,cube)),list(possible(l,1,cube))
        for s,h in product((1,2,7), repeat=2):
            rhs = (8**r*3**(r//2)*(4+8*s)+8**l*3**(l//2)*(-4+8*h)
                   if cube else 4**r*(6+12*s)+4**l*(-6+12*h))
            for u,v,w,z in product(a,a,b,b):
                assert u-v-w+z != rhs
                tested += 1
    return tested


if __name__ == '__main__':
    for cube in (False,True):
        print('cube' if cube else 'single', 'lines at r=12:',realize(12,cube),
              'square equations rejected:',violations(cube))
