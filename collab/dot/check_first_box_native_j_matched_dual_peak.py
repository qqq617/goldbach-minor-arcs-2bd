#!/usr/bin/env python3
"""Matched dual peak: exact hyperbola/factor identities and rational corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd,isqrt

nh=npair=ndir=0
for u,r,v,w,p,pp in ((7,11,13,17,2,3),(11,13,17,19,3,7),(13,17,20,25,3,7)):
    c=u*r
    s=gcd(v,w)
    A=1
    assert gcd(A*p*pp*v*w,c)==1
    for hh,hp in product(range(-3,4),repeat=2):
        # Simulate arbitrary translates of the peak progressions.
        ys=[hh+j*w//s for j in range(-4,5)]
        yps=[hp+j*w//s for j in range(-4,5)]
        for y,yp in product(ys,yps):
            if gcd(y*yp,c)!=1:
                continue
            X=A*pow(p*v*y,-1,c)%c
            XP=A*pow(pp*v*yp,-1,c)%c
            for t in range(1,c):
                if gcd(t,c)!=1:
                    continue
                assert ((XP-X-t)%c==0)==(
                    ((t*p*v*y+A)*(t*pp*v*yp-A)+A*A)%c==0)
                nh+=1
        for y in ys:
            for z in range(-50,51):
                u0=v*y-w*z
                if u0%c==0:
                    assert (u0//c)%s==0
                    npair+=1

for c in (5*7,7*11,11*13,11*19):
    def center(a):
        return (a+c//2)%c-c//2
    T=isqrt(isqrt(c))
    for a,b in product(range(0,c,3), range(0,c,5)):
        small=next((m for m in range(1,T*T+1)
                    if abs(center(m*a))*T<=c and abs(center(m*b))*T<=c),None)
        assert small is not None
        A=center(small*a)
        B=center(small*b)
        for K in (1,2,3,4):
            if gcd(K,c)!=1:continue
            for i,j in product(range(4),repeat=2):
                if ((i+a)*(j+b)-K)%c:continue
                m0=small*i*j+A*j+B*i
                val=A*B+small*m0
                assert val==(small*i+A)*(small*j+B)
                assert (val-small*small*K)%c==0
                assert val%c!=0
                ndir+=1

ceil={}
corners=0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    S=r+b; p=b-a; v=S-p; h=n+S+q-1; c=n+r; j=c-ell
    L=c+b-v-h
    raw=h+(p-S-b)/2
    assert L < c/4-F(".001") and h+a<v and a+b-v<0
    assert a+b+max(n,r)<v+h
    assert max(n,r)+2*(a+b-v)<0
    e=dict(coprime=a+j+b-p-h-v,one=a+j+b-h-v,both=a+p+h+v-c-b,
           h0=2*a+j+p+2*b-2*v,eq=p-min(n,r)/2,omission=p-min(n,r))
    assert e["both"]==a+h-n
    vals={**e, **{k+"_W":raw+x/2 for k,x in e.items()}}
    vals["hyperbola_gap"]=L-c/4
    for k,x in vals.items():ceil[k]=max(x,ceil.get(k,-10))
    corners+=1
assert ceil["both_W"]==F("-.033515")
assert ceil["one_W"]==F("-.0273575")
assert ceil["h0_W"]==F("-.0223325")
assert ceil["hyperbola_gap"]==F("-.00225")
print("exact peak hyperbolas",nh,"small-gcd identities",npair,
      "squarefree nonzero integer factors",ndir)
print("rational corners",corners,{k:str(v) for k,v in ceil.items()})
