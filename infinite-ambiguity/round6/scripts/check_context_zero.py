"""Finite tests for context-zero.md."""
from itertools import product,combinations


def mult(x,y):
    return sum(1<<(2*i+j) for i in range(2) for j in range(2)
               if any((x>>(2*i+k))&1 and (y>>(2*k+j))&1 for k in range(2)))


def ideals():
    count = 0
    for size in (1,2,3):
        for gen in combinations(range(1,16),size):
            S = set(gen)
            while not (T:={mult(x,y) for x in S for y in S})<=S:
                S.update(T)
            if 0 in S:
                continue
            unit = S|{9}
            ideal = min(({mult(mult(x,g),y) for x,y in product(unit,repeat=2)}
                         for g in S),key=len)
            for e in ideal:
                if mult(e,e)!=e:
                    continue
                assert e&9
                group = {mult(mult(e,t),e) for t in S}
                for t in group:
                    assert any(mult(t,v)==mult(v,t)==e for v in group)
                count += 1
    return count


def rotations():
    n = 0
    for a,b,r,U,C,W in product(range(5),range(5),range(1,4),
                               ('','u'),('','c','cd'),('','w')):
        if not a+b:
            continue
        X = ''.join(chr(65+i) for i in range(r*a))
        Y = ''.join(chr(97+i) for i in range(r*b))
        word = U+X+X+C+Y+Y+W
        m = len(word)
        l = len(U+X)
        h = len(word)-len(Y+W)
        left = (word[l:]+word[:l])*a
        right = (word[h:]+word[:h])*b
        assert left.startswith(X) and left.endswith(X)
        assert right.startswith(Y) and right.endswith(Y)
        for k in range(1,5):
            out = word[:l]+left*k+word[l:h]+right*k+word[h:]
            assert out==word*(1+k*(a+b))
            n += 1
    return n


if __name__ == "__main__":
    print(ideals(),"minimal ideal checks")
    print(rotations(),"power insertions")
