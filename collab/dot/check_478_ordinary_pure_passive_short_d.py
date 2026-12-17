#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
P=10**6; z=F(0)
base=(146161,147033,147325,499179,60769,147650)
res=[]
for i,j,lo,hi,t0 in ((1,0,0,10000,10500),(0,1,97000,155000,59500)):
    vals=[]
    for ds in product((-5,5),repeat=6):
        a,b,c,pi,eta,s=(F(x+y,P) for x,y in zip(base,ds))
        h=a+b+c+pi+eta+s-1; f=a+b+c-pi-eta+s
        R=2*s-h; ymax=4*s-h+F(3200,P)
        L=(2+i+j)*s; Pa=(1+j)*s; tau=F(t0,P)
        for d in (F(lo,P),F(hi,P)):
            e0=-F(1,2)+L-F(28000,2*P)+F(200,P)+max(z,ymax-d-L)/2
            ec=e0+max(z,Pa-d)/2
            loss_h=max(-R,-tau,2*(h-s)-tau)/2
            log_x_f=tau-d+s-F(168800,P)+F(200,P)
            vals.append((ec+loss_h,ec+log_x_f/2,e0,d+f-Pa,log_x_f))
    res.append(tuple(max(v[k] for v in vals)*2*P for k in range(5)))
print(res)
assert res[0][:3]==(-823,-1702,-138912)
assert res[1][:3]==(-1876,-1805,-141670)
assert all(x[3]<0 and x[4]<0 for x in res)
for e in range(1,121):  # terminal B => column 1 divided
    for start in (0,1):
        curr=start; count=[0,0]
        for _ in range(e):
            count[curr]+=1
            curr=1-curr
        if curr==1:
            assert count[0]
