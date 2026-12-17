#!/usr/bin/env python3
"""Exact opposite-cluster phase identities and correction-union gates."""
from fractions import Fraction as F
from itertools import product

u,p,q,p2,q2,p3,q3,p4,q4=13,17,19,23,29,31,37,41,43
D,D2,D3,D4=p*q,p2*q2,p3*q3,p4*q4
def z(n,d,m):
    return F(n*pow(d,-1,m)%m,m)

cases=0
for t,h,h3,d,d3,r,w in product(range(4),range(-1,2),range(-1,2),range(1,3),
                               range(1,3),[13,17,31,47],range(-2,3)):
    H1=u*h-t
    H3=u*h3+t
    v=-w*D*D2*pow(D3*D4,-1,u)%u
    uterm=z(r*t*w,D3*D4,u)
    for ell,T,Z in [(p,D2*q,H1),(q,D2*p,H1+u*d)]:
        left=z(r*v*Z,u*T,ell)
        assert (left+uterm-z(r*v*Z,T,u*ell)).denominator==1
    for ell,T,Z in [(p3,D4*q3,H3),(q3,D4*p3,H3+u*d3)]:
        right=z(r*w*Z,u*T,ell)
        assert (right+uterm-z(r*w*Z,T,u*ell)).denominator==1
        if r*Z%(u*ell)==0:
            assert (r*Z)%ell==0
    cases+=1

for x,y,z0 in product([0,1],repeat=3):
    assert int(bool(x or y or z0))==x+y+z0-x*y-x*z0-y*z0+x*y*z0

for r in range(1,17*31):
    assert not(r%17==0 and r%31==0)

verts=list(product([F('.28995'),F('.29005')],[F('.29989'),F('.300185')],
                   [F('.5624'),F('.5625')]))
assert max(z+2*s+2*q-2 for z,s,q in verts)==F('.015420')
assert max(3*z+2*q-2+F('.00010') for z,s,q in verts)==F('-.00475')
assert min(s-z-F('.00275') for z,s,q in verts)==F('.00709')
print(cases,"exact two-cluster phase reroutes, heavy unions, and scale corners")

