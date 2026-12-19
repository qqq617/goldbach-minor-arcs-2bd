#!/usr/bin/env python3
"""Exact primitive, radial, Poisson-conductor, and corner checks."""
from math import gcd
from fractions import Fraction as F
from itertools import product

nr=nd=ns=nc=0
for f,Q in ((6,35),(10,21),(15,77),(21,55)):
    for z,r0,xi in product(range(-4,5),range(-20,21),range(1,13)):
        if gcd(r0,xi)!=1 or gcd(xi,Q)!=1: continue
        if (r0+f*xi*z)%Q: continue
        for k in range(-4,5):
            assert (gcd(k*r0,f)==1)==(gcd(k,f)==1 and gcd(r0,f)==1)
            if k:
                H=-k*r0; U=f*k*xi
                assert (H-z*U)%Q==0 and U%f==0
                assert H*xi+(U//f)*r0==0
            nr+=1
        for H,U0 in product(range(-4,5),repeat=2):
            if (H-z*f*U0)%Q: continue
            det=-H*xi-U0*r0
            assert det%Q==0
            if abs(det)<Q: assert det==0
            nd+=1
    for z,r0,xi in product(range(-4,5),range(-20,21),range(1,13)):
        if gcd(r0,xi)!=1 or r0+f*xi*z: continue
        assert xi==1 and r0==-f*z and gcd(r0,f)>1
        ns+=1

for f in (6,10,15,21,30):
    for t in range(1,45):
        d=f*t
        for b in range(1,d+1):
            if d%b or any(b%(p*p)==0 for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43)): continue
            u=gcd(b,f);v=b//u
            assert t%v==0 and gcd(v,f)==1
            R=(f//u)*(t//v)
            assert d//b==R
            for n in (-3,-1,1,2):
                assert (F(b*n,d)-F(n,R))%1==0
                nc+=1

front=F('.08533125')
nonrad=F('1.200740')-F('1.311965')-F('.1340')-2*F('.0210')
assert nonrad==F('-.287225') and front+nonrad/2==F('-.05828125')
assert front-(F('.1340')+F('.0210')+F('.027340'))/2==F('-.00583875')
print(nr,nd,ns,nc,float(nonrad))
