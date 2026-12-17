#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
import math
P=10**6
B=(146161,147033,147325,499179,60769,147650)
T=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(v+w,P) for v,w in zip(B,ds))
    h=a+b+c+pi+eta+s-1; i=2*s-h
    fs=(1+4*s-(2*s+F(144000,P))-(2*s+F(24800,P)))/2
    T.append((h-s,i,fs,fs-F(1,2)))
arch=(min(z[0] for z in T),min(z[1] for z in T),max(z[2] for z in T),max(z[3] for z in T))
assert arch[0]==F(442,P) and arch[1]>F(147,1000) and arch[2]==F(1039,2500)
assert arch[3]==-F(211,2500)
print(arch)
# Verify all gcd implications and residue densities on exact primitive matrices.
checks=0
for w in (1,2,3,5):
    for f in range(1,22):
        for xi in range(-15,16):
            if not xi:continue
            for y in range(-10,11):
                if not y:continue
                for k in range(-3,4):
                    if not k:continue
                    n=w*xi*y-f*k
                    if not n:continue
                    assert n%math.gcd(xi,k)==n%math.gcd(y,k)==0
                    b=math.gcd(xi,y)
                    g=math.gcd(b*b,f)
                    assert n%g==0
                    if b*b//g>1:
                        assert k% (b*b//g)==(-n//g)*pow(f//g,-1,b*b//g)%(b*b//g)
                    checks+=1
print(checks,'integer gcd/residue checks')
