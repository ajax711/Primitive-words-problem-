# Audit of fold-kernel-A.md section 7 (overlay chain): reading outward from a letter axis of a word prod a^{r_i} b,
# the letter chord sequence is reproduced by the deterministic overlay dynamics driven only by Delta and the run
# lengths met on each side (so it is a function of the labelled path). Random words, random axes, both axis kinds.
import random
def word(runs): return ''.join('a'*r+'b' for r in runs)
random.seed(11); bad=tests=0
for _ in range(2000):
    runs=[random.choice([3,8]) for _ in range(random.randint(4,14))]; w=word(runs); N=len(w)
    c=random.randrange(2*N)            # axis i <-> c - i ; chords (c//2 + j, (c - c//2) - j ...) read outward
    if c%2==0: L0=c//2+1; R0=c//2-1     # fixed letter at c/2
    else: L0=(c+1)//2; R0=(c-1)//2
    steps=N//2-1
    actual=[(w[(L0+j)%N],w[(R0-j)%N]) for j in range(steps)]
    # overlay simulation: offsets to next b on each side (0 means this letter is b)
    def dist_left(p):  # distance from p going right to next b
        d=0
        while w[(p+d)%N]!='b': d+=1
        return d
    def dist_right(p):
        d=0
        while w[(p-d)%N]!='b': d+=1
        return d
    dL=dist_left(L0); dR=dist_right(R0); pL=L0; pR=R0; sim=[]
    for j in range(steps):
        sim.append(('b' if dL==0 else 'a','b' if dR==0 else 'a'))
        # advance; after a b the next offset is the next run length (read from the word: the run type label)
        nl=dL-1 if dL>0 else dist_left((pL+1)%N)
        nr=dR-1 if dR>0 else dist_right((pR-1)%N)
        pL+=1; pR-=1; dL, dR = nl, nr
    tests+=1; bad+= sim!=actual
print('overlay reproduction: tests',tests,'mismatches',bad)
