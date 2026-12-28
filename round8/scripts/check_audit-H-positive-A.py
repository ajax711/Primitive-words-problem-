# Audit of H-positive-A.md. (1) Lemma T exponent set: for x = a^i b^j, y = b^j' a^i' with |x| = |y| <= 30, e = d iff
# (i,j,j',i') = s(2,0,1,1)+t(1,1,2,0) or s(1,1,0,2)+t(0,2,1,1) (s,t >= 0 integers). (2) Prop CE3 on random H-type
# words: all cyclic counts of letter factors of length <= K are = 0 mod 3.
import random, itertools
def ed(i,j,jp,ip):
    x='a'*i+'b'*j; yr=('b'*jp+'a'*ip)[::-1]; e=sum(1 for u,v in zip(x,yr) if u==v); return e,len(x)-e
def inE(i,j,jp,ip):
    for s in range(0,31):
        t=j
        if (2*s+t,t,s+2*t,s)==(i,j,jp,ip): return True
    for s in range(0,31):
        t=jp
        if (s,s+2*t,t,2*s+t)==(i,j,jp,ip): return True
    return False
bad=mem=0
for n in range(0,31):
    for i in range(n+1):
        for ip in range(n+1):
            j=n-i; jp=n-ip; e,d=ed(i,j,jp,ip)
            if (e==d)!=inE(i,j,jp,ip): bad+=1
            mem+=(e==d)
print('(1) Lemma T exponent set, |x| <= 30: members',mem,'mismatches',bad)
random.seed(4); badc=0
def cyc_count(w,f):
    n=len(w); ww=w+w[:len(f)-1]; return sum(1 for i in range(n) if ww[i:i+len(f)]==f)
for _ in range(40):
    K=5; m=3*random.randint(8,14); L=3*random.randint(2,3); D=3*random.randint(1,3)
    while True:
        x=[random.randint(0,1) for _ in range(m)]
        i1=random.randint(K,m//2-K-2); i2=random.randint(m//2+K,m-K-2)
        if x[i1:i1+2]==[0,1] and x[i2:i2+2]==[1,0] and x[i1-K:i1]==x[i2-K:i2] and x[i1+2:i1+2+K]==x[i2+2:i2+2+K]: break
        x[i1:i1+2]=[0,1]; x[i2:i2+2]=[1,0]; x[i2-K:i2]=x[i1-K:i1]; x[i2+2:i2+2+K]=x[i1+2:i1+2+K]; break
    xp=x[:]; xp[i1:i1+2]=[1,0]; xp[i2:i2+2]=[0,1]; v=x+xp
    w=''.join('a'*(L+D*b)+'b' for b in v)
    for Lf in range(1,K+1):
        for f in map(''.join,itertools.product('ab',repeat=Lf)):
            if cyc_count(w,f)%3: badc+=1
print('(2) CE3: 40 random words (3 | m, L, D; K = 5), counts not = 0 mod 3:',badc)
