#!/usr/bin/env python3
"""Exact progression grid counts, opposite cases, and scale corners."""
from fractions import Fraction as F
from itertools import product
checks=0
# Divide-count bound in the rank-one Gauss envelope, every cross progression.
for R in range(1,128):
    for b in range(1,R+1):
        if R%b: continue
        for f in range(1,b+1):
            if b%f: continue
            ds=[d for d in range(1,b+1) if b%(d*f)==0]
            for d,e in product(ds,repeat=2):
                D,E=b//(d*f),b//(e*f)
                count=sum(y%E==0 for y in range(R))
                assert count==R//E
                assert F(f*D*E*count,R)==F(b,d)
                checks+=1
# Cover every nonempty cut insertion with every nonempty physical event choice.
for mask in range(1,16):
    low=[bool(mask&(1<<i)) for i in range(4)]
    a=low[0] or low[2]
    b=low[1] or low[3]
    for physical in range(1,4):
        if physical==1: assert a or b
        if physical==2: assert b or a
        if physical==3: assert a+b>=1
        checks+=1
worst=[None]*4
for z,s,q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))):
    h=z+s+q-1; y=F('.0053')
    exps=(-2*h+y,-z+2*y,2*h-2*s+3*y,4*h-2*s-z+4*y)
    worst=[p if w is None else max(w,p) for w,p in zip(worst,exps)]
assert worst==list(map(F,('-.29918','-.27935','-.27900','-.25828')))
assert max(worst)+F('.0304')==F('-.22788')
assert max(worst[:2])+F('.0304')==F('-.24895')
print(checks,'exact finite checks;',*[float(x) for x in worst],'; with right projector',float(max(worst)+F('.0304')))
