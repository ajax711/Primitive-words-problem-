"""Finite test of the two-anchor PDA's arithmetic and coverage."""
from itertools import product


def primitive(w):
    return w not in (w+w)[1:-1]


def block(y, j, k):
    return ('^'+y+'$')[k*j:k*(j+1)].ljust(k, '.')


def residual(a, y):
    return a - y.count("b")


def accepts(a, y, b, z, k):
    r, s = residual(a, y), residual(b, z)
    lo = 1
    return any(block(y, r-t, k) != block(z, s-t, k)
               for t in range(min(r,s), lo-1, -1))


def covered(a, y, b, z, k):
    r, s = residual(a, y), residual(b, z)
    if min(r,s) < 1:
        return False
    if r != s:
        return True
    return r > (min(len(y),len(z))+1)//k


def check():
    # Half-length charging admits a misaligned square even with a cap.
    y = 'ab'+'a'+'b'*5
    assert 5 - (len(y)+1)//2 == 1
    assert block(y,0,8) != block('',0,8)
    assert not primitive('a'+'b'*5+y+'ab')
    assert not accepts(5,y,1,'',8)
    count = accepted = forced = 0
    k = 8
    for length in range(2, 16):
        for bits in product('ab', repeat=length-1):
            w = 'a'+''.join(bits)
            starts = [i for i, ch in enumerate(w) if ch == 'a']
            if len(starts) < 2:
                continue
            ok = primitive(w)
            a = starts[1]-1
            for i, cut in enumerate(starts[1:], 1):
                end = starts[i+1] if i+1 < len(starts) else len(w)
                b = end-cut-1
                y, z = w[a+1:cut], w[end:]
                hit = accepts(a,y,b,z,k)
                assert not hit or ok, w
                if covered(a,y,b,z,k):
                    assert hit == ok, w
                    forced += 1
                count += 1
                accepted += hit
    print(count, 'cuts,', accepted, 'accepted,', forced, 'in coverage region')
    tests = 0
    for n in (2,3,5,6,9,15,30):
        y = ''.join('a'+'b'*(64+i) for i in range(n-1))
        a = 4*len(y)
        for defect in range(2*n):
            gaps = [a]+list(range(64,64+n-1))
            x = gaps*2
            x[defect] += 2
            left = ''.join('a'+'b'*v for v in x[1:n])
            right = ''.join('a'+'b'*v for v in x[n+1:])
            assert accepts(x[0],left,x[n],right,k)
            tests += 1
        for j in range(n):
            pos = 1+sum(65+i for i in range(j))
            index = pos//k
            assert set(block(y,index,k)) & {'a','$'}
            assert not set(block(y,index+2,k)) & {'a','$'}
    print(tests, 'defects and', tests//2, 'distinct comparison offsets passed')


def check_pairing():
    cases = 0
    for n in (4, 6, 8):
        v = [5*n*n] + list(range(1, n))
        half = [10**6 + 4*a for a in v]
        for defect in product((-1, 0, 1), repeat=n):
            if not any(defect):
                continue
            gaps = [x+d for x,d in zip(half, defect)] + half
            hits = 0
            for shift in (0, -1):
                pairs = [abs(gaps[i]-gaps[i+1]) for i in range(shift, 2*n+shift, 2)]
                m = n//2
                y = ''.join('a'+'b'*x for x in pairs[1:m])
                z = ''.join('a'+'b'*x for x in pairs[m+1:])
                hits += accepts(pairs[0], y, pairs[m], z, 8)
            assert hits, (n, defect)
            cases += 1
    print(cases, 'comparable-gap perturbations passed')


if __name__ == '__main__':
    check()
    check_pairing()
