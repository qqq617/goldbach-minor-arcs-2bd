#!/usr/bin/env python3
"""Exact CRT, projection, and corner checks for the r-centered native J Gram."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def ph(x):
    return x % 1


def crt(xu, xbr, u, br):
    return (xu*br*pow(br,-1,u)+xbr*u*pow(u,-1,br)) % (u*br)


nj = nc = np = nrow = 0
for u,r,b,p in ((5,7,4,2),(7,11,6,3),(11,13,9,5),(7,13,8,5),(11,19,12,7)):
    br=b*r
    M=u*br
    vs=[i for i in range(1,2*b+5) if gcd(i,M)==1]
    ds=set()
    for v,w,a1,a2 in product(vs,vs,range(-2,3),range(-2,3)):
        n=a1*w-a2*v
        D=(a1*pow(v,-1,M)-a2*pow(w,-1,M))%M
        ds.add(D)
        for gam in range(r):
            want=n%b==0 and (D*pow(p,-1,r)*pow(b,-1,r)-gam)%r==0
            assert want == ((D-b*p*gam)%br==0)
            nj+=1
    for z in range(1,u):
        seen=Counter()
        for om in range(br):
            xi=crt(r*z*pow(p,-1,u),u*om,u,br)
            eta=p*xi%r
            seen[eta]+=1
            assert xi%u!=0 and (eta==0)==(xi%r==0)
            for D in sorted(ds)[:37]:
                for gam in (0,1,r-1):
                    left=F(z*D*pow(p*b,-1,u),u)+F(om*(D-b*p*gam),br)
                    right=F(xi*D,M)-F(gam*eta*pow(u,-1,r),r)
                    assert ph(left)==ph(right)
                    nc+=1
            # Orthogonality of the complete gamma mean.
            kernel=Counter((eta*gam*pow(u,-1,r))%r for gam in range(r))
            assert kernel==(Counter({0:r}) if eta==0 else Counter(range(r)))
            np+=1
        assert set(seen.values())=={b} and len(seen)==r
    for ss in range(r):
        allrow=Counter((gam*pow(x,-1,r)+ss*x)%r
                       for gam in range(r) for x in range(1,r))
        assert allrow==Counter({i:r-1 for i in range(r)})
        nrow+=1

best={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    ss=r+b
    p=b-a
    v=ss-p
    h=n+ss+q-1
    f=n-ell
    c0=n+r
    C=c0+b
    j=c0-ell
    d=3*v+h-b
    raw=h+(p-ss-b)/2
    Ebase=3*c0+p+2*v+2*h
    ET=j+2*p+max(2*C,b+3*v+h)+2*v+2*h
    assert b+3*v+h<2*C and ET-Ebase==p+2*b-ell
    vals=dict(shape=b+3*v+h-2*C,
        raw_zero=h+b-v-ell, energy=ET-Ebase,
        W=raw+(ET-Ebase)/2)
    for k,x in vals.items():
        best[k]=max(x,best.get(k,-1))
    corners+=1
assert best["W"]==F("-.002265")
assert best["energy"]==F("-.012315")
assert best["raw_zero"]==F("-.252265")
assert best["shape"]==F("-.08922")
print("joint delta",nj,"CRT phases",nc,"gamma means and lift counts",np,
      "Kloosterman row sums",nrow)
print("rational corners",corners,{k:str(v) for k,v in best.items()})
