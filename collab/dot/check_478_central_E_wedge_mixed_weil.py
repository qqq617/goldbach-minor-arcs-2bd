#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6
base=(146161,147033,147325,499179,60769,147650)
u=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,P) for x,y in zip(base,ds))
    h=a+b+c+pi+eta+s-1; R=2*s-h; f=a+b+c-pi-eta+s
    y=4*s-h+F(3200,P); k=2*s+F(24800,P); kmax=2*s+f
    x=-F(1,4)+5*s+F(3,4)*(y-k)-F(3,2)*F(331000,P)-R/2+F(500,P)-F(14000,P)
    z=-F(1,4)+5*s+y/4-F(3,4)*k+s-R-F(347000,P)+F(500,P)-F(14000,P)
    u.append((x,z,y+kmax-6*s,f-s))
m=tuple(max(v[i] for v in u) for i in range(4));print(m)
assert m[:3]==(F(-4487,4*P),F(-1589,4*P),F(-116676,P))
assert m[3]<-F(10,100)
