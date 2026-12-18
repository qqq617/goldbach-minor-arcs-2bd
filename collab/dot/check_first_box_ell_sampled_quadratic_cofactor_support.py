#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

P=(13,17,19); L=prod(P)
rs=(23,29,31,37,41,43,47)
digits=(-3,-2,-1,1,2,3)
Atests=(1,2,3,4,5,6,7,8,9,10,11,12)
ap=0
for h in product(digits,repeat=3):
    B=sum(x*(L//p) for p,x in zip(P,h))
    assert B and gcd(B,L)==1
    for a,u in product(Atests,digits):
        g=gcd(a,B)
        raw=[r for r in rs if (r*B+u*L)%a==0]
        if u%g:
            assert not raw
        else:
            d=a//g
            t=(-u//g*L*pow(B//g,-1,d))%d
            assert raw==[r for r in rs if r%d==t]
        ap+=1

rec=pairs=0
for r,u in product(rs,digits):
    m=r*L
    qd=[(q,D) for q in range(3,14) if gcd(q,m)==1 for D in range(2,7)]
    for h in product(digits,repeat=3):
        N=r*sum(x*(L//p) for p,x in zip(P,h))+u*L
        assert N and gcd(N,m)==1
        for q,D in qd:
            if N%(q*D): continue
            k1=N//(q*D); R=r*k1
            for a in Atests:
                if R%a==0:
                    assert k1%a==0 and N%a==0
                    pairs+=1
            rec+=1

mx=-1
for z,s,q in product(map(F,(".28995",".29005")),map(F,(".29989",".300185")),
                    map(F,(".5624",".5625"))):
    H=z+s+q-1
    for w,s0 in ((F(".084"),F(0)),(F(".044"),F(".020")),
                  (F(".004"),F(".040"))):
        assert w+2*s0==F(".084")
        mx=max(mx,2*H-z-w/4-s0/2)
assert mx==F("-.00558")
print(ap,rec,pairs,mx)
