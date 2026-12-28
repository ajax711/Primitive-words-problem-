#!/usr/bin/env python3
"""Checks for round8/reports/r6-cover-C.md (standard library only).

Cover Lemma (length form): for z = (z_0..z_5), nonempty words over {a,b},
primitive tuple (not square-pattern, not cube-pattern) implies
  (i) length vector l not in V2 u V3, or
  (ii) some S with lcp(z_S,z_{S+3}) + lcs(z_S,z_{S+2}) < |z_S|   [N(S,+2)], or
  (iii) some S with lcp(z_S,z_{S-2}) + lcs(z_S,z_{S+3}) < |z_S|  [N(S,-2)].
Part 1: exhaustive over abstract tuples with block lengths <= L1 (default 3).
Part 2: all words of R6 = (a(ab+)+)^6 up to length L2 (default 30): primitive <=> (i) or (ii) or (iii),
        and (ii)/(iii) agree with the original r6.md mismatch-set definitions (slack 0).
Part 3: random stress on the hard length classes V2 and V3 (blocks = mutations of one word).
Runtime: about 30 seconds with defaults on one core.
"""
import itertools, random, sys

def lcp(x, y):
    k = 0
    while k < len(x) and k < len(y) and x[k] == y[k]: k += 1
    return k
def lcs(x, y):
    k = 0
    while k < len(x) and k < len(y) and x[-1-k] == y[-1-k]: k += 1
    return k
def per(v):
    return (v[0]==v[3] and v[1]==v[4] and v[2]==v[5]) or (v[0]==v[2]==v[4] and v[1]==v[3]==v[5])
def Ncert(z):
    for S in range(6):
        if lcp(z[S], z[(S+3)%6]) + lcs(z[S], z[(S+2)%6]) < len(z[S]): return True
        if lcp(z[S], z[(S-2)%6]) + lcs(z[S], z[(S+3)%6]) < len(z[S]): return True
    return False
def covered(z):
    return (not per([len(x) for x in z])) or Ncert(z)
# original r6.md definitions (cover3lib.py), slack 0
def startmis(S,X):
    r=[t for t in range(min(len(S),len(X))) if S[t]!=X[t]]
    if len(X)<len(S): r.append(len(X))
    return r
def endmis(S,X):
    d=len(X)-len(S); r=[t for t in range(len(S)) if 0<=t+d<len(X) and S[t]!=X[t+d]]
    if len(X)<len(S): r.append(len(S)-len(X)-1)
    return r
def Ncert_r6(z):
    for S in range(6):
        A=startmis(z[S],z[(S+3)%6]); B=endmis(z[S],z[(S+2)%6])
        if A and B and min(A)<=max(B): return True
        C=startmis(z[S],z[(S-2)%6]); D=endmis(z[S],z[(S+3)%6])
        if C and D and min(C)<=max(D): return True
    return False
def is_primitive(w):
    n=len(w)
    return all(w[:d]*(n//d)!=w for d in range(1,n) if n%d==0)

def part1(L):
    words=[''.join(p) for k in range(1,L+1) for p in itertools.product('ab',repeat=k)]
    tot=bad=0
    for z in itertools.product(words, repeat=6):
        if per(z): continue
        tot+=1
        if not covered(z):
            bad+=1
            if bad<=5: print('  UNCOVERED', z)
        if Ncert(z)!=Ncert_r6(z): print('  DEFINITION MISMATCH', z); return
    print('part1: block length <= %d: %d primitive tuples, %d uncovered' % (L, tot, bad))

def dwords(L):
    res=[]
    def gen(w):
        if len(w)>L: return
        if len(w)>1: res.append(w)
        k=1
        while len(w)+1+k<=L:
            gen(w+'a'+'b'*k); k+=1
    gen('a'); return res
def part2(L):
    D=dwords(L-15)  # each of the 6 blocks has length >= 3
    byl={}
    for x in D: byl.setdefault(len(x),[]).append(x)
    lens=sorted(byl)
    tot=bad=mism=0
    def rec(prefix, rem):
        nonlocal tot,bad,mism
        if len(prefix)==6:
            z=tuple(prefix); w=''.join(z); tot+=1
            p=is_primitive(w)
            if p != covered(z): bad+=1; print('  MISMATCH', z, p)
            if Ncert(z)!=Ncert_r6(z): mism+=1
            return
        need=3*(5-len(prefix))
        for l in lens:
            if l+need>rem: break
            for x in byl[l]: rec(prefix+[x], rem-l)
    rec([], L)
    print('part2: R6 words of length <= %d: %d words, %d primitivity/cover mismatches, %d definition mismatches' % (L, tot, bad, mism))

def mutate(x, rng):
    x=list(x)
    for _ in range(rng.randint(0,2)):
        op=rng.random(); i=rng.randrange(len(x)+1)
        if op<0.4 and len(x)>1: del x[min(i,len(x)-1)]
        elif op<0.8: x.insert(i, rng.choice('ab'))
        else:
            if x: j=min(i,len(x)-1); x[j]='a' if x[j]=='b' else 'b'
    return ''.join(x) if x else 'a'
def part3(trials, seed=1):
    rng=random.Random(seed); tot=bad=0
    for _ in range(trials):
        base=''.join(rng.choice('ab') for _ in range(rng.randint(2,14)))
        z=[mutate(base,rng) for _ in range(6)]
        mode=rng.random()
        if mode<0.5:   # force V3 lengths: truncate/pad partners to equal length
            for S in range(3):
                L=len(z[S]); y=z[S+3]
                z[S+3]=(y+base*3)[:L]
        else:          # force V2 lengths
            for c in (0,1):
                L=len(z[c])
                for S in (c+2,c+4): z[S]=(z[S]+base*3)[:L]
        z=tuple(z)
        if per(z): continue
        tot+=1
        if not covered(z):
            bad+=1; print('  UNCOVERED', z)
    print('part3: %d random primitive tuples with V2/V3 lengths, %d uncovered' % (tot, bad))

if __name__=='__main__':
    L1=int(sys.argv[1]) if len(sys.argv)>1 else 3
    L2=int(sys.argv[2]) if len(sys.argv)>2 else 30
    T=int(sys.argv[3]) if len(sys.argv)>3 else 300000
    part1(L1); part2(L2); part3(T)
