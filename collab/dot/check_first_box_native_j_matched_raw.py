#!/usr/bin/env python3
"""Matched raw b,v,w: exact lift/peak algebra and rational corner audit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

ncrt=npeak=nshift=0
for u,r,b,v,w,p,pp in ((5,7,4,13,17,2,3),(7,11,6,13,17,2,5),
                          (11,13,9,25,35,2,7),(7,13,8,15,33,3,5)):
    c=u*r
    M=c*b
    assert gcd(v*w,M)==1 and gcd(p*pp,c)==1
    for X in range(1,c):
        if gcd(X,c)!=1:continue
        xi0=pow(p*X,-1,c)
        for a1,a2 in product(range(-3,4),repeat=2):
            D=a1*w-a2*v
            F0=F(a1*pow(v,-1,M)-a2*pow(w,-1,M),M)
            ex=Counter((F0*(xi0+c*ell))%1 for ell in range(b))
            if D%b==0:
                want=F((D//b)*pow(v*w,-1,c)*xi0,c)%1
                assert ex==Counter({want:b})
            else:
                # A complete nonprincipal character in lifts: equal counts
                # on a coset of a nontrivial subgroup of roots.
                assert len(ex)>1 and len(set(ex.values()))==1
            ncrt+=1
    g=gcd(v,w)
    step=(w//g,v//g)
    by_h={}
    for y,z in product(range(-25,26),repeat=2):
        n=v*y-w*z
        if n%M:continue
        h=n//M
        assert h%g==0
        if h in by_h:
            yy,zz=by_h[h]
            assert (y-yy)%step[0]==0 and (z-zz)%step[1]==0
            assert (y-yy)//step[0]==(z-zz)//step[1]
        by_h[h]=y,z
        npeak+=1
    for x,xp in product(range(1,c),repeat=2):
        if gcd(x*xp,c)!=1:continue
        d=(p*pp*(xp-x))%c
        assert sum(t%c==d for t in range(-c//3,c//3+1))<=1
        nshift+=1

ceil={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    S=r+b; p=b-a; v=S-p; h=n+S+q-1; c=n+r; j=c-ell
    K=h+v-b; A=2*h-b; raw=h+(p-S-b)/2
    actual=j+b-p-2*h
    assert raw+actual/2==(n-ell-b)/2
    for q1,q2 in ((n,r),(r,n)):
        T=K-q1; U=K-q2
        assert K<c and T>0 and U>0 and h+a<v and b<h and c+b-h-v>0
        vals=dict(actual=actual, equality=p+T-c/2,
             zero_q=p+2*T-A-q2/2, zero_qp=p+U-A-q1/2,
             zero_both=p+2*(K-c)-A, omit_one=p-q1,omit_both=p-c)
        vals.update({k+"_W":raw+x/2 for k,x in vals.copy().items()})
        for k,x in vals.items():ceil[k]=max(x,ceil.get(k,-10))
    corners+=1
assert ceil["actual_W"]==F("-.0011075")
assert max(x for k,x in ceil.items() if k.endswith("_W"))<0
print("exact b lift",ncrt,"prime-pair peak lattices",npeak,"unique δ-lifts",nshift)
print("rational corners",corners,{k:str(v) for k,v in ceil.items()})
