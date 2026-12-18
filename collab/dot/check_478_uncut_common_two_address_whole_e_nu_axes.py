#!/usr/bin/env python3
"""Exact arithmetic for the true marked nonzero ν axes in the new #478 chart."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def mod1(x):
    return x % 1


def distance(x,y):
    v=mod1(x-y)
    return min(v,1-v)


rec=spacing=0
for P in [17*19, 31*47, 53*59]:
    primes=[p for p in (17,19,23,31,37,47,53,59,61) if
            P%p==0 or P//3<p*p<P*2]
    for p in primes:
        K=min(p-1,P//(4*p),10)
        if K<1:
            continue
        for sign,eps in product([-1,1],repeat=2):
            digits=[sign*j for j in range(1,K+1) if gcd(j,P)==1]
            for k in digits:
                for v,mu in product((1,2),(-17,-1,0,1,5,23)):
                    nu=p**v*mu
                    x=F(-eps*nu*pow(k,-1,P),P)
                    y=F(eps*sign*nu*pow(P,-1,abs(k)),abs(k))-F(eps*nu,k*P)
                    assert mod1(x)==mod1(y)
                    rec+=1
                for ell in digits:
                    if k==ell:
                        continue
                    x=F(-eps*p*pow(k,-1,P),P)
                    y=F(-eps*p*pow(ell,-1,P),P)
                    assert distance(x,y)>=F(1,abs(k*ell))*(1-F(p*abs(k-ell),P))
                    spacing+=1

trace=gram=0
for p,q in product((5,7,11,13,17),(19*23,31*37,41*43)):
    d=pow(p,-1,q)
    b=(p*d-1)//q
    assert p*d-q*b==1
    rows=[None]
    for j in range(p):
        X=(1,j+b,q,q*j+p*d)
        assert X[0]*X[3]-X[1]*X[2]==1 and X[2]%q==0
        u,v=X[2]%p,X[3]%p
        assert u!=0
        rows.append(v*pow(u,-1,p)%p)
        trace+=1
    assert set(rows)==set(range(p))|{None}
    for lamraw,rho0,shifted in product((F(-3,2),F(0),F(2,3)),repeat=3):
        # lamraw already includes sqrt(p); shifted already equals sqrt(p)*rho(N/p).
        det=(p+1)**2-lamraw**2
        Gi=(F(p+1,det),-lamraw/det)
        assert Gi[0]*shifted+Gi[1]*rho0 == ((p+1)*shifted-lamraw*rho0)/det
        assert Gi[0]*rho0+Gi[1]*shifted == ((p+1)*rho0-lamraw*shifted)/det
        gram+=1

corners=[]
for s,g,c,d in product([147645,147655],[27200,28250],[0,2000],[0,3100]):
    assert 4*s>500000>3*s
    assert g>0 and g<s
    J=F(1000000-c+g-s,2)
    beta=F(3,2)*s   # S^2 / sqrt(p)
    X=g+5*s
    def eu(Q, i, j):
        left=F(max(0,500000-Q),2)
        right=F(max(0,X-Q-i*s),2)
        return 128*(1492+F(s-d-J+beta+left+right+j,2))
    row=(eu(4*s,1,-F(s,2)),eu(3*s,1,-F(s,2)),
         eu(3*s,0,-F(89*s,64)),eu(3*s,0,-s),eu(3*s,1,-F(57*s,64)))
    assert row[1]==row[3] and row[2]==row[4]
    assert max(row)<0 and all(x.denominator==1 for x in row)
    corners.append(row)
assert tuple(max(x[i] for x in corners) for i in range(5))==(
    -8120224,-1570144,-5261519,-1570144,-5261519)
print(rec, "reciprocity;",spacing,"spacing;",trace,"trace cosets;",gram,"Gram slots")
print(len(corners),"corners:",[int(max(x[i] for x in corners)) for i in range(5)],
      "over 128000000")
