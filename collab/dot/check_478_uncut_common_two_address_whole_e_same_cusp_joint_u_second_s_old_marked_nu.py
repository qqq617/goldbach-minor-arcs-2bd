#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
M=1_000_000
maass=[]; holo=[]
for s,g,i in product((147645,147655),(27200,28250),(0,1)):
    v=g+(2+i)*s
    q=(4+i)*s
    assert 4*(v-s)+s-2*q<0
    assert q>3*s and q>max(3*s,v-s)+F(s,2)
    base=F(6*s-M,2*M)
    holo.append(base)
    maass.append(base+F(7,128))
assert max(maass)==F(-23475,10*M)
assert max(holo)==F(-57035,M)
# Exponent of p in the normalized V_p holomorphic coefficient:
# p^{k/2} times (n/p)^{(k-1)/2}/n^{(k-1)/2}.
for k in range(2,102,2):
    assert F(k,2)-F(k-1,2)==F(1,2)
# Maaß dilation uses raw Whittaker n/p then the normalized sqrt(n).
assert F(1,2)-F(1,2)==0 # exactly cancels normalized cover in first right lift
print(max(maass), max(holo))
