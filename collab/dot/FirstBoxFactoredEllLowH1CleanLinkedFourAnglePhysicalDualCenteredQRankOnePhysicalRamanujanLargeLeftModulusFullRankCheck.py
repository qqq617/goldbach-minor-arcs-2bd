#!/usr/bin/env python3
"""Check affine output lattice indices and exact margins."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

n3 = n2 = 0
for u,m in product(range(1,11),range(1,11)):
    l=lcm(u,m)
    for fz,gamma,c in product([-13,-1,0,2,15],range(m),range(m)):
        if gcd(gamma,m)!=1:
            continue
        # Period box: for each signed xi, exactly l/u r and l/m y.
        exact = 0
        for x in range(-l//2,-l//2+l):
            r0=(-fz*x)%u
            y0=(x-c)*pow(gamma,-1,m)%m
            assert (r0+fz*x)%u==0 and (x-gamma*y0-c)%m==0
            exact += (l//u)*(l//m)
        assert exact==l**3//(u*m)
        n3+=1
for m in range(1,29):
    for xi,gamma,c in product(range(-3,4),range(m),[0,1,m-1]):
        if gcd(gamma,m)!=1:
            continue
        targets=0
        for j in range(-m//2,-m//2+m):
            y=(xi*j-c)*pow(gamma,-1,m)%m
            assert (xi*j-gamma*y-c)%m==0
            targets+=1
        assert targets==m
        n2+=1
assert F('.599280')-F('.1340')-2*F('.299890')<0
assert F('.290050')-F('.450925')<0
for s,c,target in [(0,'.6970','-.00573375'),(1,'.9970','-.00570625')]:
    x = F('.1543425')-F('.027340')/4 + (
        F(c)+F('.0020')-F('1.311965')-s*F('.299890'))/4
    assert x==F(target)<F('-.0054')
print(n3,n2,'affine index records; exact margins')
