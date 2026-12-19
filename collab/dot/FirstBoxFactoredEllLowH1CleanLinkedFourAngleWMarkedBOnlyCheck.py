#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd

p0,p1,p2,q=13,17,19,23
PP=p1*p2;M=q*p0*PP
phase=crt=roots=0
for d,eta,delta,Delta1,Delta2,n in product((5,7,8,9,11),(1,2,3,4,5,9),(1,p0),(-3,-2,1,4),(-4,-1,2,3),range(-23,24)):
    if d%eta or gcd(d*eta*delta*Delta1*Delta2*n,PP)>1:continue
    ep=eta*delta
    k1=n*pow(d*ep*Delta1*p2,-1,p1)%p1
    k2=n*pow(d*ep*Delta2*p1,-1,p2)%p2
    ud=(p2*pow(p2,-1,p1)*pow(Delta1,-1,p1)+p1*pow(p1,-1,p2)*pow(Delta2,-1,p2))%PP
    th=n*pow(ep,-1,PP)*ud%PP
    assert gcd(p0*th,PP)==1
    assert (p0*th*ep*Delta1-p0*n)%p1==0
    assert (p0*th*ep*Delta2-p0*n)%p2==0
    roots+=1
    for w0,y in product((1,d-1),(-7,-2,0,3,5)):
        x0=-w0*pow(d,-1,p0)%p0
        om=(w0+d*x0)//p0
        assert om*p0==w0+d*x0 and 0<om<d
        x=x0+p0*y
        w=w0+d*x
        assert w==p0*(om+d*y) and w and (w%q==0)==((om+d*y)%q==0)
        assert (w*(p2*k1+p1*k2)-th*(p0*y+x0+w0*pow(d,-1,PP)))%PP==0
        phase+=1
    for deltaIE in (1,q,p0,p1,p2):
        for B in (-50,-26,-23,-19,-17,-13,-2,3,13,17,19,23,26,43):
            if B%(eta*deltaIE):continue
            # B-unit expansion is applied after extending the original harmonic.
            marked=F(int(B%p0==0))-1/F(p0)
            if gcd(B,M)==1:assert marked==-1/F(p0)
            crt+=1
sigma,B=F('.300185'),F('.2899')
assert 5*sigma/8-3*B/4==F('-.029809375')
assert F('.0085')/2-F('.29989')/2==F('-.145695')
S,X,L=F(37),F(235),F(7)
ry=(X/S**4)**2*(S**3/X)*S**4*(S*L)**2*(S*L)**2
assert ry/(S*X*L**3)**2==S/(X*L**2)
print(phase,roots,crt,'phase, reduced labels, exact-B gate checks')
