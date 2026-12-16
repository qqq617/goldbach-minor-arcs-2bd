#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
for p in (5,7,11,29):
    C=F(3)
    finite=[C*((x==0)-F(1,p+1)) for x in range(p)]
    infinity=-C/F(p+1)
    assert sum(finite)+infinity==0
    assert sum(x*x for x in finite+[infinity])/(p+1)<=C*C/p
    for x in range(p):
        m=C*((x==0)-F(1,p))
        assert m-finite[x]==-C/F(p*(p+1))
corners=list(product(map(F,['.28995','.29005']),map(F,['.29989','.300185']),map(F,['.5624','.5625'])))
v=max(F('2.5')*z+F('3.5')*s+F('3.5')*q-3 for z,s,q in corners)
w=max(F('1.5')*z+F('1.5')*s+F('3.5')*q-3 for z,s,q in corners)
assert (v,w,v-F('.745'))==tuple(map(F,['.7445225','-.1458975','-.0004775']))
print('true projective axis mean and dense branch corners verified', float(v),float(w))


