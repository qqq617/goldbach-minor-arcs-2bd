#!/usr/bin/env python3
from fractions import Fraction as F
from math import gcd
from itertools import product
for u,p,q in ((7,11,13),(13,17,19)):
    Q=p*q
    for ell,a0,nu,beta in product(range(1,u),range(u),range(-6,7),range(1,10)):
        if gcd(beta,Q)!=1:continue
        B=nu*beta
        x=(F(B*a0*pow(u*beta,-1,Q),Q)-F(nu*a0,u*Q))
        y=-F(nu*a0*pow(Q,-1,u),u)
        assert (x-y).denominator==1
corners=list(product(map(F,['.28995','.29005']),map(F,['.29989','.300185']),map(F,['.5624','.5625'])))
a=max((z+s+q-1)+(q-s)/2-3*z/2+F('.007') for z,s,q in corners)
assert a==F('-.1441325')
print('weighted long row phase and exact exponent checked',float(a))


