#!/usr/bin/env python3
"""Gauss with a repeated additive stratum; exact composite and corner tests."""
from math import pi,gcd,isqrt,sqrt
from cmath import exp
from fractions import Fraction as Q
from itertools import product
def e(a,m): return exp(2j*pi*a/m)
def mu(n):
    k=0
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            n//=p
            if n%p==0:return 0
            k+=1
    return (-1)**(k+(n>1))
def div(n):return [i for i in range(1,n+1) if n%i==0]
def chars():
    yield 1,lambda v:1
    for p in (3,5,7):
        squares={i*i%p for i in range(1,p)}
        yield p,lambda v,p=p,squares=squares:(0 if v%p==0 else (1 if v%p in squares else -1))
count=0
for f,ch in chars():
    tau=sum(ch(a)*e(a,f) for a in range(f))
    for k,z in product(range(1,8),range(1,8)):
        b=f*k; R=b*z; phi=sum(gcd(i,b)==1 for i in range(b))
        if b==1: continue
        implemented=[]
        for y in range(R):
            d0=sum(ch(nu)*e(nu*y,b) for nu in range(b) if gcd(nu,b)==1)
            d1=0
            for d in div(b):
                if gcd(d,f)>1:continue
                D=b//(d*f)
                assert (R//D)%f==0 and R%(D*f)==0
                if y%D==0:d1+=tau*mu(d)*ch(d)*D*ch(y//D)
            assert abs(d0-d1)<1e-9
            implemented.append(d1/sqrt(R*phi))
            count+=1
        assert abs(sum(implemented))<1e-10
        assert abs(sum(abs(v)**2 for v in implemented)-1)<1e-10
for u in (5,7,13):
    for x in range(u):
        assert abs(sum(e(j*x,u) for j in range(1,u))/sqrt(u*(u-1))
            -sqrt(u/(u-1))*((x==0)-1/u))<1e-12
for z,s,q in product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185")),map(Q,(".5624",".5625"))):
    h=z+s+q-1
    assert 2*s-z-2*h<=Q(".00535")
    assert z-2*h+2*Q(".0152")<=Q(".01587")
print(count,"repeated-stratum checks plus left rank vector and exact corners passed")
