# Audit of uniform-chords-B.md: soundness of G_CA and G_R on non-primitive words longer than B's exhaustive range.
# Every u^k (u starting with 'a', |u| <= UMAX, k in {2,3,5,7}, |u^k| <= LMAX) must be rejected by both grammars.
import sys, os, itertools, importlib.util
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
from cfg import Parser
def load(name):
    spec=importlib.util.spec_from_file_location(name.replace('-','_'),os.path.join(here,name)); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
CA=load('check_adjacent-chords-B.py'); PR=load('check_prime-chords-B.py')
P1=Parser(CA.G,'S'); P2=Parser(PR.build(),'S')
UMAX=int(sys.argv[1]) if len(sys.argv)>1 else 7; LMAX=int(sys.argv[2]) if len(sys.argv)>2 else 28
tested=bad=0
for L in range(1,UMAX+1):
    for t in itertools.product('ab',repeat=L-1):
        u='a'+''.join(t)
        for k in (2,3,5,7):
            w=u*k
            if len(w)>LMAX: continue
            tested+=1
            if P1.accepts(w) or P2.accepts(w): bad+=1; print('UNSOUND',u,k)
print('non-primitive words tested',tested,'accepted by G_CA or G_R:',bad)
