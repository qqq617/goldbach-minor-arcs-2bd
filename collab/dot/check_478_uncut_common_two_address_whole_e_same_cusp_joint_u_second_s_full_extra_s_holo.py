#!/usr/bin/env python3
"""Exact shared-p CRT and repeated-power lifts in the extra-s s-full option."""
from fractions import Fraction as F
from itertools import product
from math import gcd
N=U=0
A=103
for p,r,t1,t2 in ((5,7,11,13),(7,5,11,13),(11,5,7,13)):
  C=r*p
  for i,opt,e in ((i,opt,e) for (i,opt), e in product(((0,"free"),(1,"beta"),(1,"zero")),(1,2,3))):
    I=r**i
    Tnu=r*t2 if opt=="zero" else t2
    iota=r if opt=="beta" else 1
    R=r*I*t2
    assert iota*r*Tnu==R
    Cp=p**e*t1; q=p*Cp
    assert gcd(q,R)==1
    assert len({Cp*y%(r*q) for y in range(C)})==C
    for k in (-3,-2,-1,1,2,3):
      xx=list(range(1,min(60,q)))+[q-1,q//2]
      for x,z in product(xx,range(-p,p+1)):
        if gcd(x,q)!=1 or gcd(z,C)!=1:continue
        yy=pow(z,-1,C)
        j=(Cp*yy+r*A*pow(R*x,-1,q))%(r*q)
        ell=(Tnu*x-Cp*pow(iota*k,-1,p*Tnu))%(q*Tnu)
        assert j%p and ell%p
        D=(iota*j*ell-A)//Cp
        assert Cp*D==iota*j*ell-A
        assert (Cp+iota*k*ell)%Tnu==0 and Cp+iota*k*ell!=0
        assert (z*(j+k*D)-Cp-iota*k*ell)%p==0
        assert (j*z-Cp)%r==0 and j*z!=Cp
        assert (Cp+iota*k*ell)%p!=0
        assert (j+k*D)%p!=0
        Z=(Cp+iota*k*ell)*pow(j+k*D,-1,p)%p
        assert z%p==Z
        # The literal h=0 unit address is recovered from the same shared
        # period and must be unique even when q has higher p-exponent.
        xread=(ell+Cp*pow(iota*k,-1,p*Tnu))*pow(Tnu,-1,q)%q
        assert xread==x
        yread=(j-r*A*pow(R*xread,-1,q))%(r*q)
        assert yread%Cp==0 and yread//Cp==yy
        N+=1
    U+=1
S=tuple(map(F,(".147645",".147655")))
G=tuple(map(F,(".027200",".028250")))
assert max(g-s for s,g in product(S,G))==F("-.119395")
assert max(F(1,2)+(s+g)/2 for s,g in product(S,G))==F(".5879525")
# S powers: old compensated scalar C*Tnu/(p sqrt(R) sqrt(I)*S)
# then new extra p and h/readback factor makes exponent -2.
for i,m,h in ((0,1,-3),(1,1,-2),(1,2,-3)):
    assert 2+m-1-(1+F(i,2))-F(i,2)-1+1+h==-2
print("shared-p configurations",U,"finite signed CRT cases",N)
