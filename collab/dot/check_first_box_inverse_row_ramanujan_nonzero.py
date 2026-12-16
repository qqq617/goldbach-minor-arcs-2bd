#!/usr/bin/env python3
from fractions import Fraction as F
from cmath import exp, pi
from itertools import product
from math import gcd

def mu(n):
    m, k, q = n, 0, 2
    while q*q<=m:
        if m%q==0:
            m//=q;k+=1
            if m%q==0:return 0
        q+=1
    return (-1)**(k+(m>1))

def E(a,n):return exp(2j*pi*((a%n)/n))

qps=(5,7,11,13)
Q=5*7*11*13
for b in range(2,55):
    if gcd(b,Q)!=1:continue
    for a in [(1,2,3,4),(2,-1,1,3),(-1,-2,1,2)]:
        B=sum(sign*t*(Q//p) for sign,t,p in zip((1,-1,1,-1),a,qps))
        lhs=sum(E(x*B,b) for x in range(1,b+1) if gcd(x,b)==1)
        full=0j
        nonzero=0j
        for d in range(1,b+1):
            if b%d:continue
            invs=[pow(p,-1,d) if d>1 else 0 for p in qps]
            s=sum(sign*t*j for sign,t,j in zip((1,-1,1,-1),a,invs))
            full+=mu(b//d)*sum(E(x*s,d) for x in range(d))
            nonzero+=mu(b//d)*sum(E(x*s,d) for x in range(1,d))
            for v in qps:
                iv=pow(v,-1,d) if d>1 else 0
                for m,x,sign in product(range(-4,5),range(1,d),(1,-1)):
                    k=(d*m-sign*x*iv)*v
                    assert k and k%v==0 and (k+sign*x)%d==0
        assert abs(lhs-full)<1e-9 and abs(lhs-nonzero)<1e-9

p, s = 7, 1.37+0.8j
chi = E(2,5)
sumtag=sum((chi*p**(-s))**k for k in range(23))
assert abs(sumtag-(1-chi*p**(-s))**(-1))<1e-13

corners=product(map(F,['.28995','.29005']),
                map(F,['.29989','.300185']),
                map(F,['.5624','.5625']))
exps=[]
for z,s,q in corners:
    h=z+s+q-1
    exps.append(((q-s)/2-3*z/2, z+h-2*s,z+2*h-2*s))
x=tuple(max(row[i] for row in exps) for i in range(3))
assert x[0]==F('-.30362') and x[1]<0 and x[2]<0
assert x[0]+F('1.5')*F('.301')-F('.149')==F('-.00112')
assert x[0]+F('.303')==F('-.00062')
print('inverse-row exact nonzero Ramanujan packets, Euler tags and corners verified',
      tuple(map(float,x)))


