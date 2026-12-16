#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import exp, gcd
def bump(z):return exp(-1/(1-z*z)) if abs(z)<1 else 0.
for W,t in product((1.125,2.7,5.5,13.2),(-.3,0,.2,.75,1)):
    denom=lambda y:sum(bump((y+j)/W) for j in range(-40,41))
    assert denom(t)>0
    assert abs(sum(bump((t+j)/W)/denom(t+j) for j in range(-20,21))-1)<1e-13
for u in (7,11,31):
    for g,a,n,lmax,kmax in product((1,2),(1,3),(1,3),(3,5),(4,7)):
        if not a*g*n%u:continue
        r=a*g*n%u
        out=[(l,k) for l in range(-lmax,lmax+1) if l for k in range(1,kmax+1) if (l*k-r)%u==0]
        byproduct={l*k for l,k in out}
        assert len(byproduct)<=1+F(2*lmax*kmax,u)
        assert all(z for z in byproduct)
corners=list(product(map(F,['.28995','.29005']),map(F,['.29989','.300185']),map(F,['.5624','.5625'])))
rows=[]
for z,s,q in corners:
    h=z+s+q-1
    p=q-s
    Y=h+2*s
    f=z-p
    rows.append((
      s+3*h-F('.752')-2*F('.0035'),
      s+3*h-f-F('.752')-F('.0035'),
      3*h-2*z,
      3*h-2*z-f+F('.149'),
      2*s+2*h-F('.752')-2*F('.149'),
      2*s+2*h-f-F('.752')-F('.149'),
      2*h-2*z-s,
      2*h+p-3*z,
      s/2+F('3.5')*h,
      3*h-z-s,
      F('3.5')*h-2*z-s/2,
      2*h-s,
    ))
out=tuple(max(r[i] for r in rows) for i in range(len(rows[0])))
assert out==tuple(map(F,["-.000610","-.024845","-.121895","-.000630",
                         "-.14416","-.022895","-.574815","-.302265",
                         ".684665","-.13203","-.19562",".005285"]))
print('normalized long periodization, congruence product bins and all corners verified',
      tuple(map(float,out)))

from fractions import Fraction as F
from itertools import product
corners=[]
for z,s,q in product(map(F,('.28995','.29005')),map(F,('.29989','.300185')),map(F,('.5624','.5625'))):
    h=z+s+q-1;p=q-s
    L=h+2*s
    corners.append((2*h-s-F('.006'),2*h-s+p-z+F('.0215'),
                    L+2*h-2*z-2*s,F('.902')+2*h+p-3*z-2*s,
                    h+p+L-z-F('.902'),h+2*L-2*F('.902'),
                    L+h-2*z-3*s,L+s+h+p-3*z-3*s))
bounds=tuple(max(col) for col in zip(*corners))
assert bounds[:2]==(F('-.000715'),F('-.00095'))
assert all(x<0 for x in bounds)
print('long representative joint shells:',tuple(map(float,bounds)))
