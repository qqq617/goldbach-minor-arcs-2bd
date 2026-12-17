#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6
base=(146161,147033,147325,499179,60769,147650)
vv=[]
for ds in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,P) for x,y in zip(base,ds))
    n=a+b+c; q=pi+eta; h=n+q+s-1; f=n-q+s
    R=2*s-h; ymin=2*s+F(144000,P)
    y=4*s-h+F(3200,P); k=2*s+f; kl=2*s+F(24800,P)
    d=F(160000,P)
    core=3*s+q-1
    assert core==-F(1,2)+4*s-R/2-f/2
    vv.append((core-F(3000,P),h-d,y-d-2*s,
               F(226200,P)+f-2*s,y+k-F(180000,P)-4*s,
               y-d-4*s, 2*s-d-kl+F(1000,P),
               (1+y-kl)/2+2*s-1-d))
m=tuple(max(z[j] for z in vv) for j in range(len(vv[0])));print(m)
assert m[0]==-F(77,P)
assert m[1]<-F(11,1000) and m[2]<=-F(9587,P)
assert m[3]<-F(4,100) and m[4]==-F(1366,P)
assert m[5]<0 and m[6]<0 and m[7]<-F(30,100)

