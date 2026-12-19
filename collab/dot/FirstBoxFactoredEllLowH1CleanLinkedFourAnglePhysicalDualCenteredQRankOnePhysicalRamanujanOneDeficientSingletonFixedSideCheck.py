#!/usr/bin/env python3
"""Exact corners and signed vertical index for the fixed-side deficient singleton."""
from fractions import Fraction as F
from itertools import product

tests=0
for L,G,z in product(range(2,31),range(1,21),range(-3,4)):
    # Kernel r+z x=0(L), x=0(G): independent triangular basis.
    pts=set()
    for r0,x0 in product(range(L),range(G)):
        key=((r0+z*x0)%L,x0%G)
        assert key not in pts; pts.add(key)
        for a,b in product([-3,0,4],[-2,1,3]):
            r=r0+a*L-b*z*G; x=x0+b*G
            assert ((r+z*x)%L,x%G)==key
            tests+=1
    assert len(pts)==L*G

assert F('.1700')+F('1.200740')-F('1.311965')==F('.058775')
assert F('1.200740')-F('1.311965')+F('.171815')==F('.060590')
assert F('.290050')+F('.300185')-F('.562400')==F('.027835')
for s,expected in [(0,'-.0066075'),(1,'-.0065800')]:
    C=F('.7900')+s*F('.3000')
    assert F('.060590')+(C+F('.290050'))/2 < C-s*F('.300185')
    assert F('1.311965') + C -(4+s)*F('.300185') > 0
    x=F('.1208425')+(C+F('.027835')+F('.171815')-(5+s)*F('.299890'))/4
    assert x==F(expected)<F('-.0054')
print(tests,'signed triangular congruences; exact corners')
