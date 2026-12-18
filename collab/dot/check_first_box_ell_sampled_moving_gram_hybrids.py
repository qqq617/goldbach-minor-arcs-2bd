#!/usr/bin/env python3
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd, prod
from random import Random

rng=Random(20261218)
P=(13,17,19,23)
m=prod(P)
qs=[q for q in range(4,24) if gcd(q,m)==1]
ds=list(range(2,8))
weight=lambda q,d: (q%5-2)*(d%4-1)
pack=defaultdict(int)
for q,d in product(qs,ds):
    pack[q*d]+=weight(q,d)
c0=c1=0
for a in product((-3,-1,1,3),repeat=4):
    N=sum(x*(m//p) for x,p in zip(a,P))
    assert N!=0 and gcd(N,m)==1
    for v in (1,2,3,5):
        exact=defaultdict(int)
        pooled=defaultdict(int)
        for q,d in product(qs,ds):
            if N%(v*q*d)==0:
                assert gcd(q*d,m)==1
                exact[N//(v*q*d)]+=weight(q,d)
        for Qd,w in pack.items():
            if N%(v*Qd)==0:
                pooled[N//(v*Qd)]+=w
        assert dict(exact)==dict(pooled)
        c0+=1

for _ in range(3500):
    S=rng.randrange(10,70); K=rng.randrange(2,S)
    U=rng.randrange(K+1,4*S+1)
    a=rng.randrange(U,2*U+1); b=rng.randrange(U,2*U+1)
    if gcd(a,b)>1: continue
    j=rng.randrange(1,1+max(1,2*U*K//S))
    g=gcd(a,j)
    count=0
    for p in range(S,2*S+1):
        for x in range(-K,K+1):
            if x==0 or (b*x-p*j)%a: continue
            assert x%g==0
            if abs((b*x-p*j)//a)<=K: count+=1
    assert count <= 16*K*(1+Q(S,U))
    c1+=1

spacing=0
for L in range(2,15):
    for w,wp in product(range(2,10),repeat=2):
        for a,b in product(range(1,4),repeat=2):
            if gcd(a,L*w)>1 or gcd(b,L*wp)>1: continue
            x=Q(a,L*w); y=Q(b,L*wp)
            if x==y: continue
            assert min(abs(x-y),1-abs(x-y))>=Q(1,L*w*wp)
            spacing+=1

poolmax=qmax=actmax=-1
for z,s,q,b in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),
                       map(Q,(".5624",".5625")),map(Q,("0",".0054"))):
    F=z+s-q; H=z+s+q-1
    poolmax=max(poolmax,2*F+3*H-2*s)
    qmax=max(qmax,q-2*z-b/2)
    actmax=max(actmax,q-2*z-b/2+max(0,F-Q(".004"))/2)
assert (poolmax,qmax,actmax)==(Q("-.086695"),Q("-.0174"),Q("-.0055825"))
print(c0,c1,spacing,poolmax,qmax,actmax)
