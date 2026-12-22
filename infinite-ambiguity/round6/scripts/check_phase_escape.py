"""Finite check using actual binary rotations, independent of the gap proof."""
from itertools import product


def primitive(w):
    return w not in (w + w)[1:-1]


def encode(w):
    return ''.join('a' + 'b' * (10 + (x == 'b')) for x in w)


def rotate(w, t):
    h = encode(w)
    return h[t+1:] + h[:t+1]


def recover(h):
    assert h.startswith('a')
    out = ''
    state = 0
    for run in h.split('a')[1:]:
        gap = len(run)
        if gap in (10, 11):
            if not state:
                out += 'ab'[gap-10]
        elif gap in (3, 4):
            assert state == 0
            state = 1
        elif gap in (15, 16):
            assert state == 1
            state = 2
        else:
            assert state == 2 and gap in (12, 13)
            state = 0
            out += 'ab'[gap-12]
    assert state == 0
    return out


def words(n):
    for k in range(1, n+1):
        for letters in product('ab', repeat=k):
            yield ''.join(letters)


def check():
    targets = list(words(2))
    choices = ['b']
    for u, v in product(targets, repeat=2):
        for t in (4, 8):
            assert rotate(u, t) + rotate(v, t) == rotate(u+v, t)
        choices.append(rotate(u, 8) + 'b' + rotate(v, 4))
    count = 0
    for w in filter(primitive, words(3)):
        for replacements in product(choices, repeat=len(w)):
            h = ''.join('ab' + r + encode(x)[3:] for x, r in zip(w, replacements))
            assert recover(h) == w and primitive(h), (w, h)
            count += 1
    print(count, 'cases passed')


if __name__ == '__main__':
    check()
