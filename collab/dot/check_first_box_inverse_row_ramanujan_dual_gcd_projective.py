#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

rows=[]
for z,s,q in product(map(F,['.28995','.29005']),map(F,['.29989','.300185']),map(F,['.5624','.5625'])):
    h=z+s+q-1
    p=q-s
    rows.append((
       s/2+2*h+(p-z)/2,
       2*h+p/2-3*z/2-s/2,
       F('2.5')*(h-z)+p/2,
       2*h-(z-p)-F('.442'),
       2*s+2*h+z/2,
       F('.728')+2*h-3*z/2-2*s,
       F('.163')+h+z/2-s-F('.161'),
       2*h-3*z/2-s,
       2*s+2*h+z/2-F('.752')-2*F('.161'),
       s+3*h-3*z/2-F('.161')-F('.163')))
mx=tuple(max(r[i] for r in rows) for i in range(len(rows[0])))
assert mx==tuple(map(F,['.441695','-.14854','-.21213','-.164265','1.050865','-.001975','-.000425','-.42979','-.023135','-.000685']))
assert mx[4]-F('1.052')==F('-.001135')
for u,b,a in product((7,11,13),range(1,35),range(-50,51)):
    if gcd(a,b)==1 and a%u:
        c=u*b
        assert gcd(a,c)==1 and gcd(a%c,c)==1
print('primitive projective walls and branch extrema verified',tuple(map(float,mx)))


