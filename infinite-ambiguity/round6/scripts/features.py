"""[computational] Print a TSV certificate for each R4 residual and two sample obstructions."""
from collections import Counter
from pathlib import Path

R4 = Path(__file__).resolve().parents[2] / "claude_round4-5_2026-11-18/scripts/builder3"


def primitive(v):
    return bool(v) and v not in (v + v)[1:-1]


def walk(w):
    s = [0]
    for c in w:
        s.append(s[-1] + (1 if c == 'a' else -1))
    return s


def certificates(w):
    s = walk(w)
    assert s[-1] == 0
    for side, h in [('min', min(s)), ('max', max(s))]:
        cuts = [i for i, t in enumerate(s[:-1]) if t == h]
        sizes = [(b-a)//2 for a, b in zip(cuts, cuts[1:] + [len(w)+cuts[0]])]
        assert sum(sizes)*2 == len(w)
        colors = ''.join(str(m % 7) for m in sizes)
        if len(colors) <= 7 and primitive(colors):
            yield len(colors), side, cuts[0], colors


def sample(d, j):
    k, H = 5, 18
    body = 'ab'*j + 'aabb' + 'ab'*(k-j)
    return 'a'*(H+d) + 'b' + body + 'aaa' + 'b'*(H-1) + 'abbbb'


def first_passages(w):
    s = walk(w)
    assert max(s[:-1]) < s[-1]
    i = 0
    for level in range(1, s[-1]+1):
        j = s.index(level)
        yield w[i:j]
        i = j


def illustrate(d):
    w = sample(d, 0)*10 + sample(d, 1)
    assert primitive(w)
    if d == 0:
        assert not list(certificates(w))
        for h in [min(walk(w)), max(walk(w))]:
            assert walk(w)[:-1].count(h) == 11
    else:
        for v in [w, w[::-1]]:
            s = walk(v)
            cut = s.index(max(s))
            pieces = list(first_passages(v[cut:]+v[:cut]))
            types = ''.join(p[:2] for p in pieces)
            assert len(pieces) == 11*d
            assert types == ''.join(p[:2] for p in pieces[:d])*11


if __name__ == '__main__':
    print("word\tcut_kind\tcut_0based\tcolors_mod_7")
    stats = Counter()
    seen = set()
    for n, expected in [(26, 2), (28, 60)]:
        words = (R4 / f'miss_{n}.txt').read_text().splitlines()
        assert len(words) == expected
        for word in words:
            assert len(word) == n and primitive(word)
            canonical = min(word[i:]+word[:i] for i in range(n))
            assert canonical not in seen
            seen.add(canonical)
            r, side, cut, colors = min(certificates(word))
            stats[r] += 1
            print(word, side, cut, colors, sep='\t')
    assert stats == {1:28, 2:18, 3:4, 4:4, 5:2, 7:6}
    illustrate(0)
    illustrate(2)
