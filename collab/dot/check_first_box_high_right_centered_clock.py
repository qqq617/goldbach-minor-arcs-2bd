#!/usr/bin/env python3
"""Finite arithmetic, Poisson support/sign and corner checks for centered clocks."""
from itertools import product
from fractions import Fraction as Q
from math import gcd
import cmath

tests=zeros=center_tests=0
for u,r in ((5,7),(5,11),(7,13)):
    for A,n,j in product((1,-2,19),range(1,u),range(-50,51)):
        if not j or gcd(j,u)!=1 or gcd(j,n)!=1 or gcd(A,u*r)!=1:
            continue
        z0=(-A*n*pow(j,-1,u))%u
        assert 0<z0<u
        q0=(z0*j+A*n)//u
        for b in range(-18,19):
            z=z0+u*b
            assert z*j+A*n==u*(j*b+q0)
            if not (j*b+q0)%r:
                assert j%r and z%r
            if not (j*b+q0):
                assert (-A*n)%j==0
                zeros+=1
            tests+=1
    # Exact Poisson RHS uses only m with m*r/K in the given compact cap.
    # This finite support audit is independent of the numerator lift.
    for K in (Q(1,8),Q(1,4),Q(1,2),Q(1)):
        for m in range(-20,21):
            x=m*r/K
            assert not (Q(1,2)<=abs(x)<=2)
            center_tests+=1
    # Normalization/sign analog on a finite DFT with no zero dual slot:
    for z0 in range(1,u):
        ngrid=r*5
        a={2:1+2j,3:-2+.1j,ngrid-2:.5-.75j}
        vals=[sum(v*cmath.exp(2j*cmath.pi*k*(b+z0/u)/ngrid)
                  for k,v in a.items()) for b in range(ngrid)]
        assert abs(sum(vals))<1e-9
assert zeros
corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))))
assert max(Q(".4096")+z+s-1 for z,s,q in corners)==-Q(".000165")
assert max(Q(".1196")+2*z+s-1 for z,s,q in corners)==-Q(".000115")
assert max(2*z+s-1 for z,s,q in corners)==-Q(".119715")
assert max(2*z+s+q-2 for z,s,q in corners)==-Q(".557215")
print(tests,"clock divisor cases;",zeros,"zero forms;",center_tests,"Poisson support cases")
