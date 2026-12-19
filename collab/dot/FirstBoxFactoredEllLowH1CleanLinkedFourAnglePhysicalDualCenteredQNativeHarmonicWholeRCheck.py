#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
n=0
for d,P,e,a,A,ZL,Z,nu,j,v in product(
        [15,21,25,35],[11,13,17],[19,23],[1,3,5],[1,2],[1,4],
        [-3,0,4],[-2,-1,1,2],[-2,1],[0,1]):
    if d%a or a>=d or gcd(a,P)>1 or gcd(A*ZL*nu*P*e,d)>1: continue
    f=a
    x=P*(A*nu*pow(ZL*P*e,-1,d)%d)+d*j*f*pow(a,-1,P)*Z-d*P*v
    assert (ZL*e*x-A*nu)%d==0 and gcd(x,d)==1
    assert (a*x-d*j*f*Z)%P==0 and a*x-d*j*f*Z!=0
    n+=1
assert F('.599280')<2*F('.299890')
assert F('.00425')+F('.1500925')-(F('.1340')+F('.299890'))/2==F('-.0626025')
assert F('.300185')+F('.1500925')/2-F('.289900')-F('.299890')/2==F('-.06461375')
print(n,"one-harmonic exact two-Poisson carrier records; actual powers")
