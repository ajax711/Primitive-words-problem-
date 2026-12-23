"""Finite check of the projection obstruction, not the grammar theorem."""
from itertools import product


def primitive_list(x):
    return all(x != x[:i] * (len(x)//i)
               for i in range(1, len(x)) if len(x) % i == 0)


def check(xs, depth):
    # Both selected gaps must together exceed half of the total.
    assert 2*sum(sorted(xs)[-2:]) < sum(xs)
    count = 1
    if depth:
        for shift, (a, b) in product((0, 1), ((1, 1), (2, 1), (1, 2))):
            y = xs[shift:] + xs[:shift]
            projected = [abs(a*x-b*z) for x, z in zip(y[::2], y[1::2])]
            assert min(projected) > 0
            count += check(projected, depth-1)
    return count


if __name__ == '__main__':
    count = 0
    for phases in ([32**i for i in range(8)],
                   [32**8 + 32**i for i in range(8)]):
        half = [10**6*x + i for i, x in enumerate(phases*8)]
        for defect in range(2*len(half)):
            gaps = half*2
            gaps[defect] += 1
            assert primitive_list(gaps)
            count += check(gaps, 3)
    print(count, 'projection tests passed')
