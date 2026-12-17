#!/usr/bin/env python3
"""Exact physical primal/ray lock and shifted-coset checks."""
from itertools import product
from math import gcd
from fractions import Fraction as Q

def crt(a,p,b,q):
    return a+p*((b-a)*pow(p,-1,q)%q)

tests=base=nonzero=0
for u,r,rp in ((5,7,11),(5,11,7),(7,13,17)):
    R=r*rp
    for A,z,h in product((1,-2,19),range(-10,11),range(-2,3)):
        zp=z+u*h
        if not z or not zp or gcd(A,u*R)!=1 or gcd(z,u*r)!=1 or gcd(zp,u*rp)!=1:
            continue
        x0=A*pow(z,-1,u)%u
        Y,Yp=(x0*z-A)//u,(x0*zp-A)//u
        ga=crt((-Y*pow(z,-1,r))%r,r,(-Yp*pow(zp,-1,rp))%rp,rp)
        for n0 in range(1,min(u,r,rp)):
            for k0 in (-2,-1,0,1,2):
                mu0=-ga*n0+R*k0
                if gcd(mu0,n0)!=1:
                    continue
                j0=u*mu0-x0*n0
                assert gcd(j0,n0)==1 and j0%u
                assert (z*j0+A*n0)%(u*r)==0 and (zp*j0+A*n0)%(u*rp)==0
                for g,n in ((n0,-mu0),(-n0,mu0),(1,2),(-3,4),(0,0),(2*n0,-2*mu0)):
                    a=(-n-g*Y*pow(z,-1,r))%r
                    ap=(-n-g*Yp*pow(zp,-1,rp))%rp
                    t=g*x0+u*n
                    M=mu0*g+n0*n
                    assert u*M==j0*g+n0*t
                    assert (M+n0*a)%r==0 and (M+n0*ap)%rp==0
                    assert (M-mu0*g)%n0==0
                    if not a and not ap:
                        assert not M%R
                        base+=1
                    if M==0:
                        assert g%n0==0
                        k=g//n0
                        assert n==-k*mu0 and t==-k*j0
                        nonzero+=bool(k)
                    tests+=1
assert nonzero and base
assert Q(".300185")+Q(".0523")-2*Q(".1763")==-Q(".000115")
assert Q(".152735")-Q(".28995")-Q(".1763")==-Q(".313515")
assert 2*Q(".152735")-Q(".28995")-Q(".1763")==-Q(".160780")
print(tests,"exact primal/coset checks;",base,"base points;",nonzero,"nonzero clock multiples")
