#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6
ns=(146161,147033,147325,499179,60769,147650)
rows=[]
for ds in product((-5,5), repeat=6):
    a,b,c,pi,eta,s=(F(n+d,P) for n,d in zip(ns,ds))
    h=a+b+c+pi+eta+s-1
    f=a+b+c-pi-eta+s
    R=2*s-h
    y0=2*s+F(144000,P); y1=4*s-h+F(3200,P)
    k0=2*s+F(24800,P); k1=2*s+f
    ff=(1+4*s-y0-k0)/2
    r0=-F(1,2)+4*s-R-F(28000,2*P)+F(500,P)
    rows.append([ff,ff-1,ff+2*s-1,ff+3*s-1,
       4*s-1+F(500,P), r0+max(F(0),F(347000,P)+k1-4*s)/2,
       y1-4*s, k1-4*s, y1-4*s])
out=tuple(max(a[i] for a in rows) for i in range(9))
print(out)
assert out[0]<F(416,1000)
assert out[1]<-F(584,1000)
assert out[2]<-F(288,1000)
assert out[3]<-F(141,1000)
assert out[4]<-F(408,1000)
assert out[5]<-F(28,1000)
assert out[6]<-F(144,1000)
assert out[7]<-F(266,1000)
# Actual phases, f sharing true prime, aliases, signed fixed Hecke divisors.
import math, random
rng=random.Random(478)
for _ in range(4000):
    r,s,r1,t=rng.sample((3,5,7,11,13,17,19),4)
    p=r*s; P0=r*r1; q=p*r1*t
    f=rng.choice((1,2,3,7,r,s,r1,t,r*t,15))
    C=q*f
    ell=rng.choice((1,2,4,8)); n=rng.choice((1,2,4,8,16,25,49))
    while math.gcd(n*ell,q)>1: ell,n=1,2
    x=rng.randrange(C)
    while math.gcd(x,C)>1: x=rng.randrange(C)
    D=rng.randrange(-30,31) or 1
    while math.gcd(D,q)>1: D=rng.randrange(1,31)
    U=D*rng.randrange(1,25)*rng.choice((-1,1))
    h1=rng.randrange(-25,26)
    alpha=(q//p)*h1
    h=alpha*D*pow(ell,-1,p)%p+rng.randrange(-2,3)*p
    beta=(q//P0)*(U*pow(q//P0,-1,P0)%P0)
    xi=n*pow(x,-1,C)-f*alpha+C*rng.randrange(-2,3)
    eta=x+f*beta+C*rng.randrange(-2,3)
    assert (xi*eta-n)%f==0
    kap=(xi*eta-n)//f
    assert kap%t==0 and xi and eta
    fs=D*kap+ell*h*eta
    fr=fs-D*U*xi-f*ell*h*U
    assert fs%s==fr%r==(kap-U*xi)%r1==0
    if kap==0: assert xi*eta==n
    if kap==U*xi: assert xi*(eta-f*U)==n
    if fs==0: assert (D*xi+f*ell*h)*eta==D*n
    if fr==0: assert (D*xi+f*ell*h)*(eta-f*U)==D*n
    assert sum(z==0 for z in (kap,kap-U*xi,fs,fr))<=2
    assert math.gcd(eta-f*beta,p)==1
    for Pstar in (r,s):
        local = [z for z in range(Pstar)
            if (beta*xi-z*eta+f*z*beta-kap)%Pstar==0]
        assert local==[alpha%Pstar]
print("4,000 signed carrier/zero and bad-coordinate tests passed")
