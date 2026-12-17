#!/usr/bin/env python3
"""Pure two-odd additive chart: finite identities only."""
from fractions import Fraction as F
from itertools import product

u,p,q,p2,q2,p3,q3,p4,q4=13,17,19,23,29,31,37,41,43
D,D2,D3,D4=p*q,p2*q2,p3*q3,p4*q4
def z(n,d,m):
    return F(n*pow(d,-1,m)%m,m)

tests=0
for t,h,d,s,r in product(range(u),range(-2,3),range(1,4),range(-2,3),[13,47,53]):
    H=u*h-t
    Z=next(Y for Y in range(H,H+u*p*q,u*p) if (Y-H-u*d)%q==0)
    w=s
    v0=(-w*D*D2*pow(D3*D4,-1,u))%u
    for v in [v0,v0+u,v0-u]:
        local=(z(r*v*H,u*D2*q,p)+z(r*v*(H+u*d),u*D2*p,q)
               +z(r*t*w,D3*D4,u))
        merge=z(r*v*Z,D2,u*D)
        assert (local-merge).denominator==1
    C=(Z*pow(D2,-1,u*D))%(u*D)
    for k in [-1,0,1,2]:
        nu=D*k-r*C
        post=z(k*v0,1,u)
        shared=z(-w*(D2*nu+r*H),D3*D4,u)
        assert (post-shared).denominator==1
        assert (D2*nu+r*H)%p==0
        assert (D2*nu+r*(H+u*d))%q==0
        assert (D2*nu+r*H)!=(D2*nu+r*(H+u*d))
        tests+=1

H,H0,S,N,M=map(F,[".152735",".150035",".300185",".28995",".152785"])
for a,b,c,d in product([H,H0],repeat=4):
    L1,M1,L2,M2=max(a,b),min(a,b),max(c,d),min(c,d)
    Lmin,Lmax=min(L1,L2),max(L1,L2)
    pref=M1+M2+Lmin-3*S
    dh=2*S-M1-Lmin
    act=pref+dh+S+(2*S+Lmax-M-N)+(M-M2)
    spec=pref+dh+S+(2*S+Lmax-M)
    assert act==2*S+Lmax-N
    assert spec==2*S+Lmax+M2-M
    assert act<=2*S+H-N and spec<=2*S+2*H-M
assert max(z+2*s+2*q-2+F(".00005")
        for z,s,q in product([F(".28995"),F(".29005")],
                             [F(".29989"),F(".300185")],
                             [F(".5624"),F(".5625")]))==F(".015470")
print(tests,"exact merged phases and shared ν gates, with mixed budgets")

