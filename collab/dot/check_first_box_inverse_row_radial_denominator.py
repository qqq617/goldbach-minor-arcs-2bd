#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

powers=list(product(map(F,['.28995','.29005']),
                    map(F,['.29989','.300185']),
                    map(F,['.5624','.5625'])))
out=[]
for z,s,q in powers:
    p=q-s
    h=z+s+q-1
    a=(p+h)/2-z-s/2
    assert a==q-z/2-s/2-F('.5')
    out.append(a)
mx=max(out)
assert mx==F('-.23242')
assert F('.667')-F('1.5')*F('.29')+mx==F('-.00042')
assert F('1.5')*F('.254')-F('.149')+mx==F('-.00042')

for g,K0,X1 in product(range(1,7),range(-9,10),range(-19,20)):
    if not K0 or not X1 or gcd(K0,X1)!=1:
        continue
    for p in (7,11,13,17):
        assert ((g*K0)%p==0)==(K0%p==0)
        assert ((g*X1)%p==0)==(X1%p==0)
        if K0%p:
            assert (g*X1*pow((g*K0)%p,-1,p)-X1*pow(K0%p,-1,p))%p==0
    u=11
    quadratic=lambda a: 0 if a%u==0 else (1 if pow(a%u,(u-1)//2,u)==1 else -1)
    assert quadratic(g*K0)==quadratic(g)*quadratic(K0)
print('inverse-row radial mixed cutoff verified:', tuple(map(float,(mx,F('-.00042')))))


