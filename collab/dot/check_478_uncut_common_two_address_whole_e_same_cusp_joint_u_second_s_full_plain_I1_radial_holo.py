#!/usr/bin/env python3
"""Exact 2π-scaled radial center and strict cutoff gains."""
from fractions import Fraction as F
from itertools import product
N=0
for r,t2,p in ((5,7,11),(7,11,5),(13,5,7)):
    R=r*t2
    for A,K,V,Cp,j,ell in product((77,143,197),(13,41),(9,38),(11,17,61),(-12,7,13),(-11,9,17)):
        q=p*Cp
        # Every coefficient is divided by 2*pi before taking its square.
        b2=F(4*A*K*V,q*q*R)
        lam=F(j*K,r*q); mu=F(ell*V,t2*q)
        assert b2-4*lam*mu==F(4*K*V,q*q*R)*(A-j*ell)
        assert (b2-4*lam*mu)/b2==1-F(j*ell,A)
        assert (r*q)*(t2*q)*F(A*K*V,p*p*R*Cp*Cp)/(K*V)==A
        N+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
Lmax=max(F(1,2)+(s+g)/2 for s,g in product(S,G))
assert Lmax==F(".5879525")
assert Lmax-1<F("-.412")
assert F(".000500")==2*F(".000250")
print("exact radial arithmetic cases",N,"strict windows",-F(".000500"))
