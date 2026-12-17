#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6
base=(146161,147033,147325,499179,60769,147650)
rows=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,P) for x,y in zip(base,ds))
    h=a+b+c+pi+eta+s-1
    y=4*s-h+F(3200,P); k=2*s+F(24800,P)
    rows.append(-F(1,4)+5*s+F(3,4)*(y-k)-F(3,2)*F(390000,P)+F(500,P))
print(max(rows))
assert max(rows)<-F(20,10000)
