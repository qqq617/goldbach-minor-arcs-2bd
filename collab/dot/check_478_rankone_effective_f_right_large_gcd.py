#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
P=10**6
B=(146161,147033,147325,499179,60769,147650)
rows=[]
for v in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[F(i+j,P) for i,j in zip(B,v)]
    nu=a+b+c; h=nu+pi+e+s-1; fg=nu-pi-e+s
    rows.append(4*s+h-1+F(3,2)*(nu-fg+F(1500-241000,P)))
assert max(rows)==-F(4057,2*P)
print('exact endpoint',max(rows))
count=0
for prime in (2,3,5,7,11):
    # For exponent one, each nonzero phase occurs exactly once: sum = -1.
    for b in range(1,prime):
        assert set((b*pow(x,-1,prime))%prime for x in range(1,prime))==set(range(1,prime))
    for e in (2,3):
        q=prime**e
        for b in (j for j in range(1,min(q,20)) if gcd(j,prime)==1):
            for k in range(0,q,prime):
                for x0 in range(1,q//prime):
                    if gcd(x0,prime)!=1:continue
                    actual={(b*pow(x0+j*q//prime,-1,q)+k*(x0+j*q//prime))%q
                            for j in range(prime)}
                    start=(b*pow(x0,-1,q)+k*x0)%q
                    assert actual=={(start+j*q//prime)%q for j in range(prime)}
                    count+=1
print('cancelling local prime-power groups',count)
for K in range(50):
    for D in range(1,30):
        assert len([k for k in range(-K,K+1) if k and k%D==0])==2*(K//D)
print('signed integer k endpoint with no spurious +1')
