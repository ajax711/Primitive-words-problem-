"""Small exact checks for the examples and rank lemma in prime-controls.md."""
from fractions import Fraction
from itertools import product


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i in sorted(basis):
            if v[i]:
                v = [x - v[i]*y for x,y in zip(v,basis[i])]
        if any(v):
            i = next(i for i,x in enumerate(v) if x)
            basis[i] = [x/v[i] for x in v]
    return len(basis)


def cube():
    # Project prime coordinates to two values each. Rows have opposite values
    # at the two ends of each edge in their own direction.
    rows = []
    for dim in range(3):
        choices = []
        for vs in product((-1,0,1), repeat=3):
            values = (1,) + vs
            row = []
            for point in product((0,1), repeat=3):
                a, b = point[:dim] + point[dim+1:]
                row.append((-1)**point[dim] * values[2*a+b])
            choices.append(row)
        rows.append(choices)
    seen = {}
    for matrix in product(*rows):
        d = rank(matrix)
        s = sum(any(col) for col in zip(*matrix))
        assert s**d >= 2**3 and s >= 4
        seen[d] = min(seen.get(d,8),s)
    print(27**3, 'three-direction systems, min support by rank:', seen)


def example():
    primes = (2,3,5,7,11)
    b = 4*3*5*7*11
    rows = []
    for p in primes:
        v = [0]*b
        v[0],v[1],v[b//p],v[b//p+1] = 1,-1,-1,1
        assert all(sum(v[i::b//p]) == 0 for i in range(b//p))
        assert all(v[i]+v[i+1] == 0 for i in range(0,b,2))
        rows.append(v)
    assert rank(rows) == len(primes)
    assert sum(any(col) for col in zip(*rows)) == 2*(len(primes)+1)
    print('Five-prime equal-pair example passed')


if __name__ == '__main__':
    cube()
    example()
