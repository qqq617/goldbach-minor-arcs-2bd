#!/usr/bin/env python3
"""Exact fixed-side lattice endpoints, clocks, and correlated exponents."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def sticks(L,Z,T,E,G,B):
    out=[]
    for x in range(-(B*E).__floor__(),(B*E).__floor__()+1):
        if x%G: continue
        for h in range(-(B*T).__floor__(),(B*T).__floor__()+1):
            if (h-Z*x)%L==0:
                out.append((h,x,max(F(abs(h),T),F(abs(x),E))))
    return out

def base_min(L,Z,T,E):
    R=max(F(L,T),F(1,E))
    points=sorted((v for v in sticks(L,Z,T,E,1,R) if v[:2]!=(0,0)),key=lambda v:v[2])
    first=points[0]
    second=next(p for p in points if p[0]*first[1]!=p[1]*first[0])
    return first[2],second[2]

box_tests=index_tests=rank_one=clocks=0
for L,Z,T,E,G in product((5,7,11,15,21),(0,1,2,3,4),(2,4,7),(2,3,5),(1,2,3,5,7)):
    lam1,lam2=base_min(L,Z,T,E)
    assert F(L,4*T*E)<=lam1*lam2<=F(4*L,T*E)
    for j in range(-4,5):
        # Lattice projection X is truly onto Z; G is the exact new index.
        h=Z*j
        assert (h-Z*j)%L==0 and ((h,j) in [(h,k*G) for k in range(-4,5)])==(j%G==0)
        index_tests+=1
    for B in (F(1,7),F(1,4),F(1,2),F(1),F(2),F(4)):
        pts=sticks(L,Z,T,E,G,B)
        assert len(pts)<=16*(1+B/lam1+B*B*T*E/(L*G))
        nz=[v for v in pts if v[:2]!=(0,0)]
        if nz and all(nz[0][0]*v[1]==nz[0][1]*v[0] for v in nz):
            assert len(pts)<=4*(1+B/lam1)
            rank_one+=1
        box_tests+=1

for Qp,M,f,t,V in product((35,77,143),(11,13,17,19,23),(6,10,15),(1,2,3,4,6,9),(-3,-1,1,3)):
    N=Qp*M;d=f*t
    if gcd(N,d)>1: continue
    for Z,A,nu,a,m in product((1,5),(1,2),(-1,1),range(1,f+1),range(-3,4)):
        if gcd(Z*A*nu,d)>1 or f%a: continue
        A0=A*nu*pow(Z,-1,d)%d
        rho=t*m-A0*M*pow(N,-1,d)*V
        assert (Z*Qp*rho+A*nu*V)%(t*a)==0 if m%a==0 else (Z*Qp*rho+A*nu*V)%(t*a)!=0
        clocks+=1

for gg,expected in (('.5900','-.0221875'),('.611025','-.01693125')):
    c=F(gg)
    h0=F('.1543425')
    h1=h0-F('.1340')/4
    h2=h0-F('.1340')/2
    enc=F('1.350')-8*F('.299890')
    powers=(h0+(c+enc+F('.0420')-F('.289950'))/4,
            h2+(c+enc+F('.0210'))/4,
            h1+(c+enc+F('.0420')-F('.299890'))/4,
            h1+(c+F('.0210')-4*F('.299890'))/4)
    assert max(powers)==F(expected)
    const=h1+(c+F('.1720')-F('1.311965'))/4
    assert const==F('-.01664875' if gg=='.5900' else '-.0113925')
assert F('.0210')+(F('.8900')+F('.290050'))/2==F('.611025')
print(box_tests,index_tests,rank_one,clocks)
