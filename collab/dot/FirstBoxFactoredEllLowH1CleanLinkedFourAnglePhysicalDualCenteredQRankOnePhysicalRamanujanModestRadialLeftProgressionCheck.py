#!/usr/bin/env python3
"""Finite progression reductions and exact corners for ModestRadialLeftProgression."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

cnt = 0
for f, G, d in product(range(2, 13), range(1, 13), range(1, 181)):
    M = lcm(f, G)
    if d % M:
        continue
    for ell in range(1, d+1):
        if d % ell:
            continue
        red = M // gcd(M, ell)
        assert d//ell % red == 0
        assert lcm(M, ell)//ell == red
        for Z in [1, 7, 11]:
            if gcd(Z,d)>1:
                continue
            for D in [-32, -1, 0, 1, 32]:
                y0 = D * pow(Z, -1, red) % red
                for y in [-50,-11,-1,0,1,11,50]:
                    assert ((Z*y-D) % red==0)==((y-y0)%red==0)
                    if (Z*y-D)%(d//ell)==0:
                        assert (y-y0)%red==0
                    cnt += 1

for s,c,answer in [(0,'.6970','-.00573375'), (1,'.9970','-.00570625')]:
    worst = max(H/2+L-Farch/4+(F(c)+F('.0020')-ET-s*S)/4
        for H,L,Farch,ET,S in product(
            [F('0'),F('.0085')], [F('.147155'),F('.1500925')],
            [F('.027340'),F('.040000')], [F('1.311965'),F('1.3480625')],
            [F('.299890'),F('.300185')]))
    assert worst == F(answer) < F('-.0054')
assert F('.599280')+F('.6970')/2 < 4*F('.299890')
assert F('.599280')+F('.9970')/2-F('.299890') < 3*F('.299890')
print(cnt, "signed progression identities; linked exact exponents")
