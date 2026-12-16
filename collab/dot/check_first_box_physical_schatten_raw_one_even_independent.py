#!/usr/bin/env python3
"""Exact gates for the H-independent odd-principal, one-even-active chart."""
from itertools import product
from fractions import Fraction as F

u,p,q,p2,q2 = 13,17,19,23,29
D1,D2=p*q,p2*q2
r=31
cases=0
for n1,n2 in product(range(-35,36),repeat=2):
    nn=n1*D2-n2*D1
    if nn%r:
        continue
    v=nn//r
    assert (v%D1!=0 and v%D2!=0) == (n1!=0 and n2!=0)
    cases+=1

# Parametrizing t,h,h' exactly by J,H1.
for t,h,h2 in product(range(u),range(-2,3),range(-2,3)):
    H1=u*h-t
    H3=u*h2+t
    J=h+h2
    assert H1+H3==u*J and (-H1)%u==t
    for z in range(u):
        assert (t*z)%u == (-H1*z)%u

for b,T in [(1,D1*p2),(p,q*p2),(q,p*p2)]:
    assert T*b==D1*p2
    for r,d,ncut in product(range(20,42),range(-4,5),range(-3,4)):
        if not d or r%q2==0:
            continue
        frequency=(r*d*pow(T,-1,q2))%q2
        nu=q2*ncut-u*frequency
        assert (T*nu+u*r*d)%q2==0 and nu%q2!=0
        if T*nu+u*r*d==0:
            assert r%p2==0  # p2∤u d
        cases+=1

# v masks imply the claimed active zero-subtraction split.
for v in range(-D1*q2+1,D1*q2):
    lhs=int(v%q2!=0 and v%D1!=0)
    rhs=1-int(v%q2==0)-int(v%D1==0)+int(v%(D1*q2)==0)
    assert lhs==rhs
    if v%(D1*q2)==0:
        assert v==0

verts=list(product([F('.28995'),F('.29005')],[F('.29989'),F('.300185')],
                   [F('.5624'),F('.5625')]))
ratio=[(s-2*(z+s+q-1-F('.0027')),s-z) for z,s,q in verts]
assert tuple(map(max,zip(*ratio)))==(F('.000810'),F('.010235'))
print(cases,"source masks/even CRT gates; exact t parametrization and 16 mixed corners")

