#!/usr/bin/env python3
"""Exact progression and exponent accounting for the clean shared-u and small-X sectors."""
from fractions import Fraction as F
from itertools import product
from math import gcd

cases=0
for p,pow0,v,A,Hdisp,j in product((3,5,7,11),(1,2,3),(1,2,11),
                                  (-11,1,2,13),(1,2,5,7,11),(-2,-1,0,2)):
    u=p**pow0*v
    if gcd(Hdisp,p*u)>1:
        continue
    D=p*u
    root=A*pow(Hdisp,-1,D)%D
    # J_j=J+ju: exact equality p|(H_iJ_j-A)/u with no inversion of u.
    for q in (-2,-1,0,1,2):
        for off in (-1,0,1):
            J=root-j*u+q*D+off
            orig=(Hdisp*(J+j*u)-A)%D==0
            assert orig==((J+j*u-root)%D==0)
            if orig:
                assert (Hdisp*(J+j*u)-A)//u % p==0
            cases+=1

main=[]
minor=[]
zeros=[]
for s,g in product((147645,147655),(27200,28250)):
    U=F(1000000-g-s,2)
    for x in (F(-400000),F(-2000),F(0),U-s):
        y=U-x
        m=max(0,x)
        pcount=2*g+s+2*y+2*m
        geom=-U+(2*s-2*g-y)-4*s
        base=geom+pcount+(x if x<=0 else -x)
        assert base==-s
        main.append(1492+base/2)
        nz1=g+2*s+y-pcount
        nz2=g+3*s-pcount
        assert max(nz1,nz2)<=-g
        zeros.extend((nz1,nz2))
        if x<=-2000:
            base2=geom+(2*g+2*s+2*y)+3*x
            assert base2==2*x
            minor.append(1492+base2/2)
assert 2*max(main)==-144661
assert max(minor)==-508
print(cases,"exact signed progression checks;",
      len(main),"shared-u corners;",len(minor),"small-X kernel corners")
print("native maxima:",2*max(main),"/2000000 and",max(minor),"/1000000")
