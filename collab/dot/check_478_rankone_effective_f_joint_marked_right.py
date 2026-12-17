#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
P=10**6
B=(146161,147033,147325,499179,60769,147650)
out=[]
for v in product((-5,5),repeat=6):
    a,b,c,pi,e,s=[F(i+j,P) for i,j in zip(B,v)]
    nu=a+b+c; h=nu+pi+e+s-1; fg=nu-pi-e+s
    x=nu-fg+F(1500-223000,P)
    out.append((4*s+h-1-fg+F(287000,P),2*s+h+nu-1-fg+F(97500,P),
                4*s+h-1-fg+F(1000,P)+F(3,2)*x,
                2*s+h+nu-1-fg+F(2500,P)+F(1,2)*x))
assert tuple(map(max,zip(*out)))==tuple(F(x,2*P) for x in (-4928,-93480,-4519,-92677))
print('exact corners:',tuple(map(max,zip(*out))))
tests=0
for r,rp in ((5,7),(7,11),(11,13),(13,17)):
    R=r*rp
    for D in range(1,2*R):
        d=gcd(D,R); Q=R//d
        if Q==1:continue
        for B in (1,2,-3,4,11):
            if gcd(B,R)!=1:continue
            for j in range(-Q,Q+1):
                assert F(B*D*j,R)%1==F(B*(D//d)*j,Q)%1
            residues=[B*(D//d)*j%Q for j in range(Q)]
            assert set(residues)==set(range(Q)) and residues.count(0)==1
        for cap in (D-1,D,D+1,17,28,101):
            assert sum(1 for k in range(-cap,cap+1) if k and k%D==0)==2*(cap//D)
        tests+=1
print('true reduced periods with zero residues and signed endpoints:',tests)
