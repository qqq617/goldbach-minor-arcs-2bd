#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
n=0
for d,a,A,B,C,k,u,v in product(range(2,20),range(1,10),[-5,1,3],[1,7],[-5,2,11],[-2,-1,1,2],[-2,0,1],[-2,0,3]):
    if d%a or gcd(d,k*u)>1 or gcd(d,A*B)>1:continue
    # Once true nu=k*u is a d unit, divide the common ray multiplier
    # at d/a, not at a guessed fixed modulus.
    z=B*v-A*C*u
    assert ((k*z)%(d//a)==0)==(z%(d//a)==0)
    n+=1
for s,expect in [(0,'-.00579750'),(1,'-.00577000')]:
    C=F('.7060')+s*F('.3000')
    assert F('.1208425')+(C-F('.0130')-(4+s)*F('.299890'))/4==F(expect)
    assert F('.1543425')+((C+F('.290050'))/2-F('1.311965')-F('.0130'))/4<F('-.0054')
assert -F('.289900')/2-F('.299890')/8-F('.1340')/4+((F('1.0060')+F('.290050'))/2+F('.171815')-F('.0130'))/4==F('-.01422625')
assert F('.1340')+4*F('.299890')-F('1.3480625')+F('.0280')>F('.0130')
print(n,'primitive ray divisibility checks; exact signed-sector corners')
