#!/usr/bin/env python3
"""Nonempty radial aperture correlation and all normalized endpoint corners."""
from fractions import Fraction as F
from itertools import product
n=0
for f,E,T,R,U,V in product(range(2,8),range(1,8),range(1,8),range(2,10),range(1,6),range(1,6)):
    # Integer radial aperture lengths, independent for the two actual sides.
    if f*R*U<E*T or f*R*V<E*T:continue
    assert (E*T)**2<=f*f*R*R*U*V
    n+=1
for s,want,mid in [(0,'-.00568625','-.0491425'),(1,'-.00565875','-.0116425')]:
    C=F('.7060')+s*F('.3000')
    area=F('.00025')-F('.289900')/2-(F(1)/8+s*F(1)/4)*F('.299890')+C/4
    m=F('.1543425')+((C+F('.290050'))/2-F('1.311965'))/4
    assert area==F(want)<F('-.0054')
    assert m==F(mid)<F('-.0054')
    assert F('1.311965')+C-(4+s)*F('.300185')>0
    assert -F('.109225')+(C+F('.290050'))/2 < C-s*F('.300185')
print(n,'nonempty paired radial checks; exact correlated area and endpoint corners')
