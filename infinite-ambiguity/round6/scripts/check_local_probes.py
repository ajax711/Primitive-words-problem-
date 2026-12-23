"""Small checks for alternating-cut.md and concrete local probes."""
from itertools import product, accumulate


def primitive(xs):
    return not any(xs == xs[:i]*(len(xs)//i)
                   for i in range(1,len(xs)) if len(xs)%i == 0)


def prefix(xs, strict=False):
    """Some rotation ends on the opposite side from all proper prefixes."""
    if not sum(xs):
        return False
    sign = 1 if sum(xs) > 0 else -1
    for i in range(len(xs)):
        y = xs[i:] + xs[:i]
        if all(sign*a < (0 if strict else 1) for a in accumulate(y[:-1])):
            return True
    return False


def alternating(xs):
    for shift in range(2):
        y = xs[shift:] + xs[:shift]
        if prefix([a-b for a,b in zip(y[::2], y[1::2])], strict=True):
            return True
    return False


def checks():
    tested = hits = 0
    for r in range(1,6):
        for xs in product(range(3), repeat=2*r):
            tested += 1
            if alternating(xs):
                hits += 1
                assert primitive(xs)
    print(tested, 'lists,', hits, 'accepted, no powers')

    near = 0
    for r in (1,3,5,7,9):
        q = [16 * (2**i + 2**r) for i in range(r)]
        for index, change in product(range(2*r), (-1,1)):
            x = q*2
            x[index] += change
            assert alternating(x)
            near += 1
    print(near, 'alternating near-square checks passed')

    # If maxima split by more than the constant drift, a telescoping
    # probe can indeed distinguish the near-square. Move the perturbation.
    root = [10, 4, 3, 5, 6, 8, 2, 1]
    square = [1000*x for x in root]*2
    gradient = lambda x: [x[(i+1)%len(x)]-a+1 for i,a in enumerate(x)]
    assert not prefix(gradient(square))
    exposed = square.copy()
    exposed[0] += 100
    exposed[2] -= 100
    assert primitive(exposed) and prefix(gradient(exposed))
    hidden = square.copy()
    hidden[4] += 100
    hidden[2] -= 100
    assert primitive(hidden) and not prefix(gradient(hidden))
    print('Constant drift distinguishes exposed and hidden perturbations')


if __name__ == '__main__':
    checks()
