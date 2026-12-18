#!/usr/bin/env python3
"""Exact pair CRT, resultant, sign/zero tests, and the matched h-square ratio."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

r,s,t1,t2=13,17,19,23
D,P=r*t1,s*t2
B,C=t1*t2,r*s
L=D*P
rng=Random(7401)

def true_copy(A,u,match=None):
    for _ in range(2000):
        H=rng.randrange(1,1000) if match is None else match+u*rng.randrange(-15,16)
        k=rng.choice((-5,-3,-1,1,2,3))
        if gcd(H,D*u)!=1 or gcd(H+k*u,P*u)!=1:
            continue
        y=(H+D*u*(k*pow(D,-1,P)%P))%(L*u)
        assert y%(D*u)==H%(D*u) and y%(P*u)==(H+k*u)%(P*u)
        assert gcd(y,L*u)==1
        yy=pow(y,-1,L*u)
        J=(A*yy)%(B*u) + B*u*rng.randrange(-2,3)
        if J==0:
            continue
        assert (J-A*yy)%(B*u)==0
        bb=((J-A*yy)//u)%C
        return H,k,J,bb
    raise AssertionError

matched=distinct=0
for q in range(800):
    u=rng.choice((11,25,29,49,97))
    A=rng.choice((2,8,11,30,55,70))
    assert gcd(u,L)==gcd(A,L)==1
    H,k,J,b=true_copy(A,u)
    H2,k2,J2,b2=true_copy(A,u,H%u if q%2==0 else None)
    same=(H-H2)%u==0
    matched+=int(same)
    distinct+=int(not same)
    j=(-b+b2)%C
    Z=J-J2+u*j
    rho=[]
    val=[]
    for i,p,tp in ((0,r,t1),(1,s,t2)):
        x=H+i*u*k
        y=H2+i*u*k2
        assert (x*J-A)%(u*tp)==0 and (y*J2-A)%(u*tp)==0
        Q=x*y
        nn=Z*Q-A*(y-x)
        assert nn%u==0
        M=nn//u
        assert M%p==0 and (M-j*Q)%tp==0
        if M==0:
            assert (Z*x-A)*(Z*y+A)==-A*A
            if Z!=0: assert ((Z*x-A)+A)%Z==0
        rho.append(Q)
        val.append(M)
    R0=k*H2*(H2+u*k2)-k2*H*(H+u*k)
    assert rho[0]*val[1]-rho[1]*val[0]==A*R0
    assert rho[0]*(val[1]-j*rho[1])-rho[1]*(val[0]-j*rho[0])==A*R0
    if same:
        assert Z%u==0
    else:
        assert Z!=0 or gcd(A,u)!=1
    if R0==0:
        assert (val[0]==0)==(val[1]==0)
assert matched and distinct

out1=[]; out2=[]
for s,g in product((147645,147655),(27200,28250)):
    u=F(1000000-g-s,2)
    out1.append(8*(1492+F(2*s-u,4)))
    out2.append(8*(1492+F(3*s-2*g-u,4)))
assert max(out2)==-36079 and max(out1)<max(out2)
assert all(x.denominator==1 and x<0 for x in out1+out2)
print(matched, "matched and", distinct, "unmatched exact CRT pairs; native max",
      max(out2),"/8000000.")
