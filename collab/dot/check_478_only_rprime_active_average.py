#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
P=10**6
base=(146161,147033,147325,499179,60769,147650)
rows=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,P) for x,y in zip(base,ds))
    h=a+b+c+pi+eta+s-1; f=a+b+c-pi-eta+s
    Y=4*s-h+F(3200,P)
    k=2*s+F(24800,P)
    for d in (F(0),F(97000,P)):
        rows.append((d+f-s,-F(1,2)+3*s+F(500,P)+max(F(0),Y-d-3*s)/2,
             F(1000,P)+2*s-d-k))
worst=tuple(max(x[i] for x in rows) for i in range(3));print(worst)
assert worst[0]<-F(22,1000) and worst[1]<-F(55,1000) and worst[2]<0
ct=0
for s,r,rp in ((13,17,19),(17,11,13),(19,17,11)):
    p=r*rp
    for uu,CC in product((1,2,3,5,7,11,13),repeat=2):
        U=s*uu
        if gcd(CC,s)!=1 or gcd(U,p)!=1:continue
        for la in range(1-s,s):
            if la==0:continue
            h0=CC*la*pow(U,-1,p)%p
            for h in (h0-p,h0,h0+p):
                carrier=U*h-CC*la
                assert carrier and carrier%r==carrier%rp==0
                assert (h-CC*la*pow(U,-1,p))%p==0
                ct+=1
print(ct)
assert ct>5000

