#!/usr/bin/env python3
from fractions import Fraction
from math import gcd

inv=lambda a,m: pow(a,-1,m)
checks=0
for ell,u,d in [(15,71,41),(15,41,71),(15,71,11)]:
    g=(u-d)//ell
    for r in (83,89,101):
        for p in (75,77,91,97,105,110,121):
            if gcd(p,u*d*r)!=1:
                continue
            for A in (2,74,154,308,546):
                if gcd(A,u*d*r)!=1:
                    continue
                for k in (-8,-5,-1,1,3,8):
                    native=Fraction(A*k,u*ell*p*r)+Fraction(-A*k*inv(ell*p*r,u),u)+Fraction(A*g*k*inv(u*d*p,r),r)
                    flipped=Fraction(A*k,d*ell*p*r)+Fraction(-A*g*k*inv(u*r,d*p),d*p)
                    assert (native-flipped)%1==0
                    b=gcd(p,A*g*k)
                    m=p//b
                    q0=d*m
                    reduced=Fraction(A*k,d*ell*p*r)+Fraction(-(A*g*k//b)*inv(u*r,q0),q0)
                    assert (native-reduced)%1==0
                    assert gcd(A*g*k//b,q0)==1
                    pg=p//gcd(p,A*g)
                    assert m==pg//gcd(pg,k)
                    checks+=1

z,q,B=map(Fraction,(".29005",".5625",".0023"))
assert 3*z+2*q-2==-Fraction(".004850")
assert 3*z+2*q-2+2*B==-Fraction(".000250")
print(f"{checks} signed artificial reciprocal conductor reductions; exact corners")
