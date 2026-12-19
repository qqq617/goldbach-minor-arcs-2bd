#!/usr/bin/env python3
"""Check the signed singleton witness congruence and the exact normalized budget."""
from fractions import Fraction as F
from itertools import product
from math import gcd
n=0
for R,e,M,A,ZL,ang,sgn in product(
        [15,35,55], [3,5,7,11],range(2,18),[1,2,7],[1,3,11],[-3,1,2],[-1,1]):
    if R%e or gcd(M,R*A*ZL)>1: continue
    U0=R//e
    gamma=sgn*ZL*R*pow(A,-1,M)%M
    for h,k in product(range(-3,4),range(M)):
        tau=(k*gamma+M//2)%M-M//2
        B=M*h*ang+U0*k
        omega=(B+M*U0//2)%(M*U0)-M*U0//2
        assert (omega-M*h*ang)%U0==0
        assert (ZL*e*omega-sgn*A*tau)%M==0
        assert tau==0 or omega % M!=0
        for z in range(-4,5):
            assert tau==0 or omega-M*h*z!=0
        n+=1
assert F('.0873425')+(F('.040000')-F('.299890'))/2==F('-.0426025')
print(n,'signed singleton checks')
