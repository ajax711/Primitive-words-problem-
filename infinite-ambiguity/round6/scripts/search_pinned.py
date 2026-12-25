#!/usr/bin/env python3
"""Random search for pinned long deep predictors (reports/local-detectors.md §1).
Usage: python3 scripts/search_pinned.py SEED TRIALS   (prints grammars with pinned rate >= 0.12 at n=24)."""
import random, sys
src=open("scripts/check_cf_predictor.py").read()
m=type(sys)("m"); exec(src.replace('if __name__ == "__main__":','if False:'), m.__dict__)
def rand_g(V):
    rules=[]
    for A in range(V):
        for _ in range(random.randint(2,4)):
            r=random.random()
            if r<0.45:   # linear  A -> x B y
                x=random.choice(["a","b",""]); y=random.choice(["a","b",""])
                if not x and not y: x=random.choice("ab")
                rules.append((A,[s for s in (x,) if s]+[random.randrange(V)]+[s for s in (y,) if s]))
            elif r<0.75:
                rules.append((A,[random.randrange(V),random.randrange(V)]))
            else:
                rules.append((A,[random.choice("ab")]))
    if not any(len(r)==1 for _,r in rules): rules.append((random.randrange(V),[random.choice("ab")]))
    return rules
def pinned_rate(g,n,W):
    hit=cnt=0
    for _ in range(W):
        w="".join(random.choice("ab") for _ in range(n-1))+"b"
        if not m.is_primitive(w): continue
        cnt+=1
        hit+=m.phase_scan(g,w,pin=0)[2]
    return hit/max(cnt,1)
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
best=[]
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 1500):
    V=random.choice([2,3,4]); rules=rand_g(V)
    try: g=m.to_cnf(rules,0)
    except Exception: continue
    r=pinned_rate(g,24,24)
    if r>=0.12:
        r2=pinned_rate(g,48,40)
        print("trial",trial,"n24 %.2f n48 %.2f"%(r,r2),rules,flush=True)
        if r2>=0.1:
            r3=pinned_rate(g,96,25); print("   n96 %.2f"%r3,flush=True)
print("done")
