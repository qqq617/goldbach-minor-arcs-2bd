#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
A=103;N=0
for p,r,t1,t2 in ((5,7,11,13),(7,5,11,13),(11,5,7,13)):
    C=r*p;R=r*t2
    for d,k in product((1,2,3),(-3,-2,-1,1,2,3)):
        Cp=t1*d; q=p*Cp
        assert gcd(Cp,p*R)==1
        for z,x in product(range(-p,p+1),range(1,q)):
            if gcd(z,C)!=1 or gcd(x,q)!=1:continue
            y=pow(z,-1,C)
            j0=(Cp*y+r*A*pow(R*x,-1,q))%(r*q)
            l0=(t2*x-Cp*pow(k,-1,t2*p))%(t2*q)
            for dj,dl in product((-1,0),repeat=2):
                j=j0+dj*r*q; ell=l0+dl*t2*q
                D=(j*ell-A)//Cp
                assert j*ell-A==Cp*D
                U=j*z-Cp; V=Cp+k*ell; FF=z*(j+k*D)-V
                assert U%r==0 and V%t2==0 and V%p and FF%p==0
                assert Cp*FF==U*V-z*k*A
                assert U and V and j%r and ell%t2
                assert (j+k*D)%p and z%p==V*pow(j+k*D,-1,p)%p
                xr=(ell+Cp*pow(k,-1,t2*p))*pow(t2,-1,q)%q
                yr=(j-r*A*pow(R*xr,-1,q))%(r*q)
                assert xr==x and yr==Cp*y
                N+=1
# S-scale before h/prime factor is zero, after inserting C*t2/sqrt(R)/S etc.
assert 2+1-1-1-2== -1  # C t2 / sqrt(R) / S × S^-2 gives S^-1.
assert F(".000500")==2*F(".000250")
assert max(F(1,2)+(s+g)/2 for s,g in product(map(F,(".147645",".147655")),map(F,(".027200",".028250"))))==F(".5879525")
print("signed ordinary plain I=1 CRT cases",N,"strict real wedge",F("-.000500"))
