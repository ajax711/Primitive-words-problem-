"""Finite checks for the prefix-sum construction in diameter-splice.md."""
from itertools import accumulate, product


def primitive(gaps):
    word = ''.join('a' + 'b' * x for x in gaps)
    return word not in (word + word)[1:-1]


def examples(n):
    tails = list(product(range(1, 4), repeat=n - 1))
    for y in tails:
        prefix = set(accumulate(y, initial=0))
        for d in range(1, sum(y)):
            if d in prefix:
                continue
            for z in tails:
                for e in accumulate(z, initial=0):
                    for t in (1, 2):
                        yield (t+d, *y, t+e, *z)


if __name__ == '__main__':
    for n in (2, 4):
        count = 0
        for gaps in examples(n):
            assert primitive(gaps), gaps
            count += 1
        print(n, count)
    cube = (3, 2) * 3
    assert cube in examples(3) and not primitive(cube)
    print('Odd exponent escape:', cube)
