#!/usr/bin/env python3
from fractions import Fraction as F
for a in range(-10,21):
    for b in range(-10,a+1):
        assert 3*b-a<=a+b
        assert F(a+b,8)+F(b-a,4)==F(3*b-a,8)
r=(F('.171815')+F('.0020'))/3
for s,z in [(0,'-.00568625'),(1,'-.00565875')]:
    C=F('.7060')+s*F('.3000')
    assert F('.00025')-F('.289900')/2-(F(1)/8+s*F(1)/4)*F('.299890')+C/4==F(z)
    assert F('.1208425')+((C+F('.290050'))/2-F('1.311965')+r)/4<F('-.0306579')
print("exact asymmetric radial and parallel endpoint exponents")

assert F(8,12)+F(1,3)==1 and F(4,12)+F(1,6)==F(1,2)
assert F(3,12)==F(1,4) and -F(1,12)+F(1,12)==0
