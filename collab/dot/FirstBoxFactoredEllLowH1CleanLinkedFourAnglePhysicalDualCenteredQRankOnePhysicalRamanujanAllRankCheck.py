#!/usr/bin/env python3
"""Exact all-rank transverse rows, full grid multiplicity, and clocks."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def mob(n):
    mu=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;mu=-mu
            if n%p==0:return 0
        p+=1
    return -mu if n>1 else mu

def ds(n): return [d for d in range(1,n+1) if n%d==0]
def count_int(x,r): return (x+r).__floor__()-(x-r).__ceil__()+1
def B(f,w): return sum((F(mob(f//a)*a,f) for a in ds(f) if w%a==0),F(0))
def mod(x,n): return x%n

masks=grids=clocks=0
for f in (6,10,15,21,30,42):
    for gu,c,L in product(range(1,16),range(-5,6),range(0,13)):
        if gcd(f,gu)>1:continue
        theta=F(c,3)
        exact=sum((abs(B(f,m*gu-c)) for m in range((theta-L).__ceil__(),(theta+L).__floor__()+1)),F(0))
        upper=F(0)
        for a in ds(f):
            z=c*pow(gu,-1,a)%a
            upper += F(a,f)*count_int((theta-z)/a,F(L,a))
        assert exact<=upper<=len(ds(f))*(1+F(2*L,f))
        masks+=1

for f,q,z,L in product((6,10,15,21,30),(7,11,13),(F(-4,3),F(-1,4),F(0),F(5,8)),(F(0),F(1,3),F(1),F(5,2),F(12),F(21))):
    if gcd(f,q)>1:continue
    for a in ds(f):
        for U in (-2*f,-f,f,2*f):
            if gcd(U,q)>1:continue
            v=U//a
            total=sum(count_int(z+F(j*v,q),L/a) for j in range(q))
            assert total==count_int(q*z,q*L/a)
            assert F(total,q)<=2*L/a+F(1,q)
            grids+=1

for f,t,q,Qp,V,A0,inv in product((6,10,15),(1,2,3,4,7),(7,11),(35,77),(-3,-1,1,3),(-2,1,3),(1,2,3)):
    M=3
    for rho in range(-8,9):
        x=F(rho+A0*M*inv*V,t)
        out=[m for m in range(-25,26) if t*m-A0*M*inv*V==rho]
        assert out==([int(x)] if x.denominator==1 and abs(x)<=25 else [])
        assert len(out)<=1
        if q*V and t*x==A0*M*inv*V:
            assert rho==0
        clocks+=1

for C,s,gm,x,y,w in (('.5550',0,'.5550','-.0067975','-.0162425','-.0309375'),
                      ('.8550',1,'.593525','-.0067700','-.00661125','-.02130625')):
    c=F(C);g=F(gm);S=F('.299890');front=F('.1543425')
    assert front+(c-(4+s)*S)/4==F(x)
    assert front-F('.1340')/4+(g+F('.021')+F('.675')-6*S)/4==F(y)
    assert front-F('.1340')/2+(g+F('.021')+F('1.350')-8*S)/4==F(w)
assert F('.290050')-F('.1340')+F('.075220')-F('.299890')==F('-.068620')
print(masks,grids,clocks)
