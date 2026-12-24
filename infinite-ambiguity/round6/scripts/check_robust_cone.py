"""Small LP checks of robust-cone sections 2, 4 and 5. Requires SciPy."""
import numpy as np
from scipy.optimize import linprog


def check_subadditivity():
    rng = np.random.default_rng(411)
    checked = 0
    for _ in range(100):
        M = np.zeros((5, 9))
        for j in range(9):
            M[rng.choice(5,2,replace=False),j] = rng.integers(1,7,2)
        y = rng.random(9)
        y /= max(M@y)
        g = rng.normal(size=5)

        def cost(s):
            A = M[:,s]
            result = linprog(-g@A, A_ub=A, b_ub=np.full(5,2.0))
            assert result.success
            return -result.fun-g@(A@y[s])

        a,b,c = cost(slice(4)),cost(slice(4,None)),cost(slice(None))
        assert min(a,b,c)>-1e-8 and c<=a+b+1e-8
        checked += 1
    return checked


def potential(matrix,y,alpha,x):
    # In a one-port chain, the last coordinate is fixed to zero.
    # Dualize the capacity LP inside C. Enumerate signs for -alpha*|g|.
    m,n = matrix.shape
    best = float('inf')
    for mask in range(1<<(m-2)):
        sign = np.array([0]+[1 if (mask>>i)&1 else -1 for i in range(m-2)]+[0])
        obj = np.r_[-matrix@y-alpha*sign,np.full(m,2.)]
        A = np.c_[matrix.T,-matrix.T]
        bounds = [(x,x)]+[(None,None)]*(m-2)+[(0,0)]+[(0,None)]*m
        res = linprog(obj,A_ub=A,b_ub=np.zeros(n),bounds=bounds)
        assert res.success
        best = min(best,res.fun)
    return best


def check_cut():
    rng = np.random.default_rng(13)
    checked = 0
    for _ in range(25):
        # Four links, each with a singleton at the first site.
        M = np.zeros((5,8))
        y = np.zeros(8)
        for i in range(4):
            M[i,2*i] = 1
            M[i:i+2,2*i+1] = rng.integers(1,6,2)
            y[2*i+1] = rng.uniform(.01,.06)
            y[2*i] = 1-M[i]@y
        assert np.all(y[::2]>.2)
        g = rng.normal(size=3)
        f = potential(M,y,.2,g[0])
        bottom = potential(M[2:,4:],y[4:],.2,g[2])
        A = M[:3,:4]
        result = linprog(-g@A,A_ub=A,b_ub=np.full(3,2.))
        assert result.success
        C = -result.fun-g@(A@y[:4])
        assert C+1e-8>=.2*sum(abs(g[1:]))+f-bottom
        assert abs(f)<=2*abs(g[0])+1e-8
        checked += 1
    return checked


def check_layers():
    checked = 0
    for p in (11,13,17,19):
        for a in range(1,5):
            for b in range(5):
                m,j,R = 23,10,64
                s = next(i for i in range(200000,200000+p) if (m+i*(a+b))%p==0)
                t = (m+s*(a+b))//p
                Z = [i%t for i in range(-m+j-b*R,a*R+1)]
                if b:
                    Z += [i%t for i in range(a*(s-R),a*s+j+b*R+1)]
                assert len(set(Z))==len(Z)
                checked += 1
    return checked


if __name__ == "__main__":
    print(check_subadditivity(),"capacity splits")
    print(check_cut(),"dualized cut inequalities")
    print(check_layers(),"orbit neighborhoods")
