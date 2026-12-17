#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd, pi, sin, cos
from random import Random
ME=10**6
P0=(146161,147033,147325,499179,60769,147650)
m=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi0,eta,s=(F(x+y,ME) for x,y in zip(P0,ds))
    n=a+b+c;q=pi0+eta;h=n+q+s-1;f=n-q+s;r=2*s-h
    gamma=F(326800,ME);aa=F(500,ME)
    m.append((F(5,2)*gamma+6*s-r-1-(1+F(144000,ME)-f)/2+aa,
              F(3,2)*gamma+4*s-r+f-1, 2*s+gamma-1,
              1-q+s+F(1600,ME)-1))
out=tuple(max(v[j] for v in m) for j in range(4))
assert tuple(v*2*ME for v in out)==(-3235,-76224,-755780,-821366),out

def inv(x,n):return pow(x,-1,n) if n>1 else 0
def crt(a,m,b,n):return (a+m*(b-a)*inv(m,n))%(m*n)
def e(x,m):
    y=2*pi*(x%m)/m
    return complex(cos(y),sin(y))

rng=Random(70)
cases=0
for _ in range(150000):
    r,s=rng.sample((5,7,11,13,17,19,23),2)
    p=r*s
    A2,g,d,d3,d1,cA,qb,B1,H=[rng.randrange(1,45) for _ in range(9)]
    th,eps=(rng.choice((-1,1)),rng.choice((-1,1)))
    d1*=d3
    if gcd(A2*g*d*d3*d1*cA*qb*H,p)!=1 or gcd(B1,qb)!=1:continue
    ys=d3*B1
    yr=ys-g*th*cA*d*qb
    if gcd(yr,r)!=1 or gcd(ys,s)!=1:continue
    X=crt(B1,qb,crt(yr*inv(d3,r),r,B1,s),p)
    q=qb*p
    Z=(A2*inv(X,q)+eps*th*d1*inv(d3,p)*d*qb*inv(H,p))%q
    E=rng.choice([v for v in range(1,qb+1) if qb%v==0])
    q1=qb//E
    for u in (Z%(p*q1),Z%(p*q1)-p*q1,Z%(p*q1)+1,0):
        fq=u*B1-A2
        cf=d3*H*u-eps*th*d1*d*qb
        fs=cf*ys-d3*d3*A2*H
        fr=cf*yr-d3*d3*A2*H
        assert (u-Z)%(p*q1)==0 if (fq%q1==0 and fr%r==0 and fs%s==0) else (u-Z)%(p*q1)!=0
        assert not(fr==0 and fs==0)
        if fs==0:assert ys and (d3*d3*A2*H)%ys==0
        if fr==0:assert yr and (d3*d3*A2*H)%yr==0
        cases+=1
    # Literal E-step complete finite transform, real shift belongs to the
    # smooth Fourier hat, not this residue.
    if q<180:
        qp=q//E
        for u in range(min(qp,5)):
            z=sum(e(v*(u-Z),qp) for v in range(qp))
            assert abs(z-(qp if (u-Z)%qp==0 else 0))<1e-8
            cases+=1
assert cases>10_000,cases
print(tuple(v*2*ME for v in out),cases)
