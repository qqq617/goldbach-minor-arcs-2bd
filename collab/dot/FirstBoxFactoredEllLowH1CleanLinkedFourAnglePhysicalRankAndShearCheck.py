#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
from math import gcd
crt=sh=rank=nu=0
q,p0,p1,p2=11,13,17,19
P=p0*p1*p2;M=q*P
for d,dz,D0,D1 in product((5,7,8,9,16,25,35),(1,2,3,4,5,7),(-3,-1,1,2),(-2,1,3,4)):
    if d%dz or D0==D1:continue
    az=d//dz
    for p,delta in ((p0,D0),(p1,D1)):
        gam=d*delta*pow(p,-1,q)%q
        K,rem=divmod(p*gam-d*delta,q)
        assert not rem and gam
        for a,l in product(range(-20,21),(-3,-1,1,4)):
            c=q*az*a+d*l*delta
            assert (c%p==0)==((q*a+dz*l*delta)%p==0)==((az*a-l*K)%p==0)
            sh+=1
    for l in range(-9,10):
        r0=-dz*l*D0*pow(q,-1,p0)%p0;r1=-dz*l*D1*pow(q,-1,p1)%p1
        a=r0+p0*((r1-r0)*pow(p0,-1,p1)%p1)
        assert (q*a+dz*l*D0)%p0==0 and (q*a+dz*l*D1)%p1==0
        crt+=1
    for t,u,v in product(range(1,7),(-5,-1,1,3),(-5,-1,1,4)):
        a,l=t*u,t*v
        if gcd(t,p0*p1)>1 or gcd(u,v)>1:continue
        assert (((q*a+dz*l*D0)%p0==0) and ((q*a+dz*l*D1)%p1==0))==(((q*u+dz*v*D0)%p0==0) and ((q*u+dz*v*D1)%p1==0))
        if gcd(l,M)==1:
            for y in (-5,-3,0,2,5):
                Z,Ah=23,29
                c=Z*M*y+Ah*l
                assert c
                if c%d==0:assert (y+Ah*l*pow(Z*M,-1,dz))%dz==0
                nu+=1
        rank+=1
assert F('.0085')/2-F('.027340')/2==F('-.009420')
assert F('.0085')/2-F('.0200')/2==F('-.005750')
assert 3*F('.300185')/4-F('.2899')+F('.1180')/2==F('-.00576125')
print(sh,crt,rank,nu,'shear, lattice/CRT, primitive, ν checks')
