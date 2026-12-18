from itertools import product


def rotations(z):
    return [z[i:]+z[:i] for i in range(len(z))]


def supports(z):
    for h in product((0,1), repeat=len(z)+1):
        if any(h) and all((a == b if t == 0 else not (a if t<0 else b))
                          for a,b,t in zip(h,h[1:],z)):
            yield h


def six(z):
    return any(h[:3] == h[3:] or all(h[::2]) or all(h[1::2])
               for h in supports(z[:5]))


def short(z,k):
    pools = [list(supports(z[i:i+k-1])) for i in range(0,6,k)]
    return any(all(map(any,zip(*rows))) for rows in product(*pools))


for z in product((-1,0,1),repeat=6):
    if not min(z)<0<max(z): continue
    if z != min(rotations(z)+rotations(tuple(-a for a in z[::-1]))): continue
    if all(six(r) and short(r,3) and short(r,2) for r in rotations(z)):
        print(''.join('=-+'[a] for a in z))
