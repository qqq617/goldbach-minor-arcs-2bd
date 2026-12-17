#!/usr/bin/env python3
"""Exact finite phase, congruence, zero-branch and corner audit."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

tests=zeros=double_zero=0
for u,r,rp in ((5,7,11),(5,11,7),(7,13,17)):
    R=r*rp
    for A,z,h in product((-19,-3,1,2,19),range(-12,13),range(-3,4)):
        zp=z+u*h
        if not z or not zp or gcd(A,u*R)!=1:
            continue
        if gcd(z,u*r)!=1 or gcd(zp,u*rp)!=1:
            continue
        x0=A*pow(z,-1,u)%u
        Y=(x0*z-A)//u
        Yp=(x0*zp-A)//u
        assert x0*z-A==u*Y and x0*zp-A==u*Yp
        assert Y*zp-Yp*z==-A*h
        for g,n in ((1,2),(-2,3),(3,-8)):
            t=g*x0+u*n
            if not g%u:
                continue
            assert (t*z-A*g)%u==0 and (t*zp-A*g)%u==0
            for c,cp in ((0,0),(3,5),(1,2),(r-1,rp-1)):
                a=(c*pow(u,-1,r))%r
                ap=(cp*pow(u,-1,rp))%rp
                raw=Q(a*(t-A*g*pow(z,-1,r)),r)-Q(ap*(t-A*g*pow(zp,-1,rp)),rp)
                reduced=Q(c*(n+g*Y*pow(z,-1,r)),r)-Q(cp*(n+g*Yp*pow(zp,-1,rp)),rp)
                assert (raw-reduced).denominator==1
                mu=-c*rp*Y*pow(z,-1,r)+cp*r*Yp*pow(zp,-1,rp)
                nu=-c*rp+cp*r
                assert (reduced+Q(mu*g+nu*n,R)).denominator==1
                assert c%r==(-nu*pow(rp,-1,r))%r
                assert cp%rp==(nu*pow(r,-1,rp))%rp
                for a1,b1 in ((0,0),(1,-2),(-3,4)):
                    m1,n1=mu+a1*R,nu+b1*R
                    J=u*m1-x0*n1
                    assert (z*J+A*n1)%r==0 and (zp*J+A*n1)%rp==0
                    assert Q(m1*g+n1*n,R)==Q(J*g+n1*t,u*R)
                    tests+=1
        for nu in range(-12,13):
            if not nu:
                continue
            for J0 in (-A*nu//z,-A*nu//zp):
                if z*J0+A*nu==0 or zp*J0+A*nu==0:
                    zeros+=1
                    assert (z*J0+A*nu==0 and A*nu%z==0) or (zp*J0+A*nu==0 and A*nu%zp==0)
                    if z*J0+A*nu==zp*J0+A*nu==0:
                        assert h==0
                        double_zero+=1
corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))))
assert max(z-q+Q(".2722") for z,s,q in corners)==-Q(".000150")
assert max(z+s-1 for z,s,q in corners)==-Q(".409765")
assert max(2*z+2*s+q-2 for z,s,q in corners)==-Q(".257030")
assert zeros and double_zero
print(tests,"exact Fourier and lock checks;",zeros,"single-or-double zero cases;",double_zero,"double zeros")
