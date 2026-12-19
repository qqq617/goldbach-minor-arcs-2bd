#!/usr/bin/env python3
"""Exact simultaneous primitive clocks, three ranks, and weighted rounding."""
from fractions import Fraction as F
from itertools import product
from math import gcd

def cross(v,w):return(v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0])
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def rank3(xs):
    ys=[x for x in xs if any(x)]
    if not ys:return 0
    n=next((cross(ys[0],w) for w in ys if any(cross(ys[0],w))),None)
    if n is None:return 1
    return 3 if any(dot(n,w) for w in ys) else 2
def rank2(xs):
    ys=[x for x in xs if any(x)]
    if not ys:return 0
    return 2 if any(ys[0][0]*w[1]!=ys[0][1]*w[0] for w in ys) else 1

def row(c,nu,m,Y):
    j=-Y+(c*nu+Y)%m
    return range(j,Y+1,m)

ranks=[0,0,0,0]; cases=[0,0,0]; units=nonzero=0
for t,a,b,cy,ck,J,yy,yk in product((7,11,13,17,19),(1,2,3),(1,2,3),(1,2,3,5,6),(1,2,3,5,6),(3,7,12),(2,4,6),(2,4,6)):
    if yy>=t or yk>=t:continue
    L=[(nu,ry,rk) for nu in range(-J,J+1)
       for ry in row(cy,nu,t*a,yy) for rk in row(ck,nu,t*b,yk)]
    assert all(nu or not ry and not rk for nu,ry,rk in L)
    Y=[(nu,ry) for nu,ry,rk in L]; K=[(nu,rk) for nu,ry,rk in L]
    assert len(set(Y))==len(set(K))==len(L)
    r=rank3(L);ranks[r]+=1
    if r>=2:
        p,q=rank2(Y),rank2(K)
        assert max(p,q)==2 and min(p,q)>=1
        if r==3:
            cases[0]+=1
        elif p==q==2:
            yminor=next(abs(u[0]*v[1]-u[1]*v[0]) for u,v in product(Y,repeat=2) if u[0]*v[1]!=u[1]*v[0])
            kminor=next(abs(u[0]*v[1]-u[1]*v[0]) for u,v in product(K,repeat=2) if u[0]*v[1]!=u[1]*v[0])
            assert yminor%(t*a)==0 and kminor%(t*b)==0 and yminor<=2*J*yy and kminor<=2*J*yk
            cases[1]+=1
        else:
            if p==1:
                K,Y=Y,K
                b0,a0,ck0,cy0=a,b,cy,ck
            else:
                b0,a0,ck0,cy0=b,a,ck,cy
            n0,k0=next(v for v in K if v[0]>0)
            g=gcd(n0,k0);n0//=g;k0//=g
            for nu,rk in K:
                assert nu%n0==0 and rk==(nu//n0)*k0
                if nu and gcd(nu,t*b0)==1:
                    assert (k0-ck0*n0)%(t*b0)==0
                    units+=1
            assert all(nu%n0==0 and (ry-cy0*nu)%(t*a0)==0 for nu,ry in Y)
            cases[2]+=1

for c,expect in (('.6700',('-.0409375','-.010925','-.041175')),
                 ('.670110',('-.0409100','-.0108975','-.0411475'))):
    C=F(c);X=C+F('1.350')-8*F('.299890');h=F('.1543425')
    vals=(h-3*F('.1340')/4+X/4,h-3*F('.1340')/4+(X+F('.120050'))/4,
          h-F('.1340')/4+(X+F('.0210')-F('.289950'))/4)
    assert vals==tuple(F(a) for a in expect)
print(ranks,cases,units)
