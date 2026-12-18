#!/usr/bin/env python3
"""Anisotropic content-volume and exact correlated corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    records=0
    for U,V,D,L in product((1,2,7,16),(1,2,6,12),(F(1,13),F(3,2),F(80),F(230)),(F(1),F(2),F(5,2),F(11))):
        X=D/L
        Y=min(D/U,X/V)
        assert U*V*Y==D*min(V,U/L)
        pairs=[(u,v) for u in range(-U,U+1) for v in range(1,V+1)
               if 2*abs(u)>U and 2*v>V and v>=2 and gcd(u,v)==1]
        total=sum(2*int(min(D/abs(u),X/v)) for u,v in pairs)
        assert total<=8*D*min(V,U/L)
        records+=1
    cs=(('.28995','.29005'),('.29989','.300185'),('.5624','.5625'),('.2899','.2903'))
    max0=F(-1)
    for z,s,q,B in product(*(tuple(map(F,d)) for d in cs)):
        f=z+s-q
        assert f>=F('.02734')
        for k in (s/2,z+q+s-1):
            L=s-k
            assert L>=F('.14745')
            power=(F('.4532')-L-B-f)/2
            max0=max(max0,power)
    # The independent lower bounds for F and L are not attained together.
    assert max0<=F('-.005745')
    assert F('-.0054')-F('-.005745')==F('.000345')
    print('volume',records,'exact correlated max',max0,'envelope',F('-.005745'))
if __name__=='__main__': main()
