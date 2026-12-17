#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6
base=(146161,147033,147325,499179,60769,147650)
gammas={(1,0):F(1),(1,1):F(3,2),(0,0):F(3,2),(0,1):F(2)}
old={g:[] for g in gammas}; new=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,P) for x,y in zip(base,ds))
    h=a+b+c+pi+eta+s-1; f=a+b+c-pi-eta+s
    y=4*s-h+F(3200,P); km=2*s+F(24800,P); kp=2*s+f
    R=2*s-h
    for (i,j),gam in gammas.items():
        x=max(F(0),(3-j)*s-km,(j-i)*s+y+kp-4*s)/2
        z=max(F(0),(1-i)*s+y-4*s)/2
        old[i,j].append(-F(1,2)+(4-gam)*s-F(28000,2*P)+F(500,P)+x+z)
    core=-F(1,2)+3*s-F(28000,2*P)+F(500,P)
    dl=F(118000,P)
    new.append((
        core+max(F(0),2*s-km,y+kp-5*s)/2,
        -F(1,2)+3*s+F(500,P),
        core+max(F(0),s-dl-km,y+kp-3*s-dl)/2+max(-R,-dl,2*(h-s)-dl)/2,
        dl+f-s))
oo=tuple(max(old[i]) for i in gammas)
nn=tuple(max(z[i] for z in new) for i in range(4))
print(oo,nn)
assert oo==tuple(F(x,2*P) for x in (-18215,-110091,-107333,-107333))
assert nn==tuple(F(x,2*P) for x in (-110091,-113070,-49837,-2808))
