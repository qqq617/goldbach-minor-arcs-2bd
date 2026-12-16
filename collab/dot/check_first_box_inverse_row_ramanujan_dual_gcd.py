#!/usr/bin/env python3
from fractions import Fraction as F
from cmath import exp,pi
from itertools import product
from math import gcd

def E(x,q):return exp(2j*pi*(x%q)/q)
u=11
for a in range(1,u):
    for h in range(-2*u,2*u):
        f=sum(((k==a)-1/(u-1))*E(h*k,u) for k in range(1,u))/u
        pred=(E(h*a,u)+1/(u-1))/u if h%u else 0
        assert abs(f-pred)<1e-12
for p,q in ((7,11),(13,17)):
    for a,a1,uu,b in product((1,2,-1),(1,-2,3),(5,19),(-7,-2,1,3)):
        if gcd(uu*b,p*q)!=1:
            continue
        n=(a*q-a1*p)%(p*q)
        h=n*pow(uu*b,-1,p*q)%(p*q)
        assert n and h and gcd(n,p*q)==1
        assert (h*uu*b-n)%(p*q)==0
corners=list(product(map(F,['.28995','.29005']),map(F,['.29989','.300185']),map(F,['.5624','.5625'])))
out=[max(func(z,s,q) for z,s,q in corners) for func in (
    lambda z,s,q:z+s+3*q-2-F('.516'),
    lambda z,s,q:z+2*s+2*q-F('1.5')-F('.516'),
    lambda z,s,q:z+s+3*q-F('2.5'),
    lambda z,s,q: 3*s+(z+s+q-1)+z/2-F('.752')-2*F('.224'),
    lambda z,s,q: 2*(z+s+q-1)-z/2-F('.224'),
)]
assert out==list(map(F,['-.238265','-.00058','-.222265','-.001685','-.063555']))
print('centered k Fourier, α frequencies and dual gcd cut corners verified',tuple(map(float,out)))


