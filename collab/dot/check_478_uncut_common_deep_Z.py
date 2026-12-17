#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
P=10**6
B=(146161,147033,147325,499179,60769,147650)
v=[]
for eps in product((-5,5),repeat=6):
 a,b,c,pi,e,s=[F(x+y,P) for x,y in zip(B,eps)]
 nu=a+b+c; h=nu+pi+e+s-1; fg=nu-pi-e+s
 v.append((h-F(12000,P),2*s-fg-F(1000,P),3*s+pi+e-1+F(500,P)))
b=(min(vv[0] for vv in v),min(vv[1] for vv in v),max(vv[2] for vv in v))
assert b==tuple(F(x,P) for x in (136087,266049,3423))
assert b[0]>F(130000,P) and b[1]>F(130000,P)
theta=F(7,64); ztop=F(115000,P); X0=F(130000,P)
for i in range(115000,3000000,311):
 x=F(i,P)
 assert -x+2*theta*max(0,x-X0)<=-ztop
assert b[2]+theta-ztop==-F(2202,P)
print(b,'whole dyadic tail envelope',-ztop,'final exponent',b[2]+theta-ztop)
