#!/usr/bin/env python3
"""Finite audit of primitive-ray unit/phase bookkeeping, Fourier sign and corners."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

rays=terms=orientations=0
for u,r,rp in ((5,7,11),(5,11,7),(7,13,17)):
    R=r*rp
    for A,z,h in product((1,-2,19),range(-10,11),range(-3,4)):
        zp=z+u*h
        if not z or not zp or gcd(A,u*R)!=1 or gcd(z,u*r)!=1 or gcd(zp,u*rp)!=1:
            continue
        x0=A*pow(z,-1,u)%u
        for j0,n0 in product(range(-15,16),range(1,min(u,r,rp))):
            if gcd(j0,n0)!=1:
                continue
            matched=(j0+x0*n0)%u==0
            for d in range(-35,36):
                J,nu=d*j0,d*n0
                assert ((J+x0*nu)%u==0)==(matched or d%u==0)
                if not d:
                    assert not J and not nu
                    continue
                if nu%u:
                    assert ((J+x0*nu)%u==0)==matched
                if nu%r and nu%rp:
                    assert ((z*J+A*nu)%r==0)==((z*j0+A*n0)%r==0)
                    assert ((zp*J+A*nu)%rp==0)==((zp*j0+A*n0)%rp==0)
                if matched:
                    assert j0%u and (z*j0+A*n0)%u==0
                terms+=1
            rays+=1
    for n0 in range(1,min(u,r,rp)):
        for ap in (-13,0,17):
            vals = {Q((-n0*a*pow(rp,-1,r))%r,r)+Q((n0*ap*pow(r,-1,rp))%rp,rp)
                    for a in range(r)}
            assert len({v%1 for v in vals})==r
    for sign in (-1,1):
        for j0,n0 in product(range(-12,13),range(1,9)):
            for s,t in product((Q(sign,2),Q(2*sign)),(Q(1,2),Q(2))):
                if sign*j0>=0:
                    assert 3*j0*s+10*n0*t>0
                orientations+=1
assert Q(".300185")+Q(".0523")-2*Q(".1763")==-Q(".000115")
assert Q(".300185")-Q(".28995")-Q(".1763")==-Q(".166065")
assert Q(".29005")+2*Q(".300185")-1==-Q(".109580")
print(rays,"primitive/checker tuples;",terms,"integer multiples;",orientations,"signed support checks")
