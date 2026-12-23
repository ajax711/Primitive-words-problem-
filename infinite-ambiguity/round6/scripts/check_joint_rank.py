"""Small exact checks for the two combinatorial steps in joint-rank.md."""
from itertools import combinations, product
from math import prod


def check_difference(primes):
    r = prod(primes)
    shifts = [r // p for p in primes]
    pure = [tuple(int(i % p == 0) - int(i % p == 1) for i in range(r))
            for p in primes]
    mixed = [tuple(int(i == k) - int(i == 0) for i in range(r))
             for k in range(1, min(r, 5))]
    directions = pure + mixed
    result = 0
    for bits in product(range(2), repeat=len(directions)):
        x = [sum(bit * 3**j * d[i] for j, (bit, d) in enumerate(zip(bits, directions)))
             for i in range(r)]
        assert sum(x) == 0
        if all(x != x[k:] + x[:k] for k in shifts):
            result += (-1)**sum(bits)
    assert result == (-1)**len(primes)
    return 2**len(directions)


def check_forests(r, h):
    chords = [(i*h+a, j*h+a) for i, j in combinations(range(r), 2)
              for a in range(h)]

    def visit(rest, parts):
        count = 1
        for index, (a, b) in enumerate(rest):
            u, v = parts[a//h], parts[b//h]
            assert u != v, "projected cycle"
            sub = [(c, d) for c, d in rest[index+1:]
                   if len({a,b,c,d}) == 4 and not (a < c < b < d or c < a < d < b)]
            count += visit(sub, [u if x == v else x for x in parts])
        return count
    return visit(chords, list(range(r)))


if __name__ == '__main__':
    print("subset sums", sum(check_difference(ps) for ps in
          ((2,), (3,), (2, 3), (2, 5), (2, 3, 5), (2, 3, 5, 7))))
    print("noncrossing matchings", sum(check_forests(r, h)
          for r in range(2, 8) for h in range(1, 5)))
