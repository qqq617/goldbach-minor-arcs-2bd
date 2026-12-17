#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
import random
P=10**6
B=(146161,147033,147325,499179,60769,147650)
rows=[]
for eps in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=[F(n+j,P) for n,j in zip(B,eps)]
    nu=a+b+c; h=nu+pi+eta+s-1; f=nu-pi-eta+s
    rows.append((nu-f, 2*s+h+nu-1+F(111500,P),h-F(2000,P),2*s+h+F(2000,P)))
out=(min(r[0] for r in rows),max(r[1] for r in rows),min(r[2] for r in rows),max(r[3] for r in rows))
assert out==(F(412283,P),-F(4509,P),F(146087,P),F(445457,P))
print(out)
R=random.Random(478)
for _ in range(1000):
    r,s,rp,t=R.sample((3,5,7,11,13),4); p=r*s; Q=rp*t
    M=R.randrange(p,4*p); H=R.randrange(1,p)
    ell=R.randrange(-H,H+1)
    if gcd(ell,p)!=1:continue
    js=[j for j in range((-M-ell*Q)//p,(M-ell*Q)//p+2) if abs(ell*Q+j*p)<=M and gcd(j,Q)==1]
    assert len(js)<=2*M//p+2
    for j in js:
        gamma=ell*Q+j*p
        assert gamma and gcd(gamma,p*Q)==1
        A=R.randrange(2,100)
        m=R.randrange(1,12)
        d=gcd(m,abs(A*gamma)); ng=abs(A*gamma)
        Ds={a for v in range(1,isqrt(ng)+1) if ng%v==0 for a in (v,ng//v)}
        actual={f for f in range(1,130) if f//gcd(f,A*gamma)==m}
        allowed={m*a for a in Ds if m*a<130}
        assert actual<=allowed
print('compact signed gamma and effective conductor exact divisor recovery')
