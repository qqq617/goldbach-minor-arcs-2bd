#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
ell=Q(".00285")
worst=[None]*6
for z,s,q in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))):
    h=z+s+q-1
    v=(s-z+2*ell,4*ell,2*s-z-2*h,
       s-z-(s+h)/2,-z+4*ell,s-z+ell-h)
    worst=[a if b is None else max(a,b) for a,b in zip(v,worst)]
assert worst==[Q(".015935"), Q(".0114"), Q(".00535"),
               Q("-.216125"), Q("-.27855"), Q("-.13945")]
assert max(worst)<Q(".016")
types=0
# Physical opposite-edge selections and all connected partitions induced
# by the raw near-lift graph on 8 slots.
def parts(n):
    if not n:yield ();return
    for p in parts(n-1):
        yield p+((n-1,),)
        for i,g in enumerate(p):
            yield p[:i]+(g+(n-1,),)+p[i+1:]
def groups(n,es):
    c=[{i} for i in range(n)]
    for i,j in es:
        v=c[i]|c[j]
        for k in v:c[k]=v
    return sorted({tuple(sorted(x)) for x in c})
for p in parts(8):
    es=[(a,b) for g in p for a in g for b in g if a<b and a//2!=b//2]
    if groups(8,es)!=sorted(p):continue
    mark={i for g in p if len(g)>1 for i in g}
    for d0,d1 in product(range(2),repeat=2):
        ce=[(a//2,b//2) for a,b in es]+([(0,2)] if d0 else [])+([(1,3)] if d1 else [])
        comps=groups(4,ce)
        for c in comps:
            r=sum(i//2 in c for i in mark)
            if len(c)>=3:assert r>=2
            if len(c)==2 and r==0:assert c in ((0,2),(1,3))
            if len(c)==2 and r==3:
                assert any(len(g)==3 and all(i//2 in c for i in g) for g in p)
        if len(comps)==2 and all(len(c)==2 for c in comps):
            assert (comps==[(0,2),(1,3)]) or all((a-b)%2 for a,b in comps)
        types+=1
print(types,"exact configuration/intersection classes; rational worst exponents",*[float(t) for t in worst])
