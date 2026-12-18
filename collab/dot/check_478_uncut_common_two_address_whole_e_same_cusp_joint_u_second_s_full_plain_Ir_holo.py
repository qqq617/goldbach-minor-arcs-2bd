#!/usr/bin/env python3
"""Exact plain shared-p CRT and impossibility of the h-main zero carrier."""
from fractions import Fraction as F
from itertools import product
from math import gcd
A=103
N=0
for p,r,t1,t2 in ((5,7,11,13),(7,5,11,13),(11,5,7,13)):
    C=r*p
    R=r*r*t2
    for opt,d0,k in product(("beta","zero"),(1,2,3),(-3,-2,-1,1,2,3)):
        Cp=t1*d0
        q=p*Cp
        assert gcd(Cp,p*R)==1
        Tnu=r*t2 if opt=="zero" else t2
        iota=r if opt=="beta" else 1
        assert iota*r*Tnu==R
        for x,z in product(range(1,q),range(-p,p+1)):
            if gcd(x,q)!=1 or gcd(z,C)!=1:continue
            yy=pow(z,-1,C)
            j0=(Cp*yy+r*A*pow(R*x,-1,q))%(r*q)
            ell0=(Tnu*x-Cp*pow(iota*k,-1,p*Tnu))%(q*Tnu)
            for sj,sl in product((-1,0),repeat=2):
                j=j0+sj*r*q
                ell=ell0+sl*q*Tnu
                D=(iota*j*ell-A)//Cp
                assert Cp*D==iota*j*ell-A
                if D==0: assert opt=="zero" and j*ell==A
                V=Cp+iota*k*ell
                assert V%Tnu==0 and V
                U=j*z-Cp
                FF=z*(j+k*D)-V
                assert FF%p==0 and U%r==0
                assert Cp*FF==U*V-z*k*A
                assert Cp*FF%r!=0 and FF
                assert j%r and ell%t2
                N+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
assert max(g-s for s,g in product(S,G))==F("-.119395")
assert max(F(1,2)+(s+g)/2 for s,g in product(S,G))==F(".5879525")
for m,h in ((1,-2),(2,-3)):
    assert 2+m-1-F(3,2)-F(1,2)-1+1+h==-2
print("all signed plain Ir CRT and genuine nonzero F tests",N)
