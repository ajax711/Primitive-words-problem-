#!/usr/bin/env python3
# Agent B, blockcert-B.md §7: fraction of positive words of Lodd.Lodd (S3 fold-product pieces, odd cuts) on random two-block
# alphabets, as d and m grow. Run from round8/scripts; about 3 min.
import importlib.util, random, itertools, sys
spec=importlib.util.spec_from_file_location('Gr','check_blockcert-group-B.py'); Gr=importlib.util.module_from_spec(spec); spec.loader.exec_module(Gr)
rng=random.Random(9)
for d in (6,10,16,24,32):
    for m in (4,6,8):
        fr=[]; allpos=0
        for a in range(12):
            X=''.join(rng.choice('01') for _ in range(d)); Y=X
            while Y==X: Y=''.join(rng.choice('01') for _ in range(d))
            vals=[Gr.inOO(''.join((X,Y)[i] for i in z)) for z in itertools.product(range(2),repeat=m)]
            f=sum(vals)/len(vals); fr.append(f); allpos+= (f==1.0)
        print('d=%d m=%d: mean fraction positive %.3f, min %.3f, B with all positive %d/12'%(d,m,sum(fr)/len(fr),min(fr),allpos),flush=True)
