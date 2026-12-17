#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
ME=10**6
cap=(146161,147033,147325,499179,60769,147650)
worst=[[],[],[],[]]
for signs in product((-5,5),repeat=6):
    a,b,c,pi,eta,s=(F(x+y,ME) for x,y in zip(cap,signs))
    u=a+b+c;q=pi+eta;h=u+q+s-1;f=u-q+s;r=2*s-h
    # All logarithmic exponents affine in the true 6-corner box and the
    # (gamma-.287,x) polygon. This includes the two old integration faces.
    for beta,x in ((F(0),F(0)),(F(0),F(540000,ME)),
                   (F(64000,ME),F(112000,ME)),(F(64000,ME),F(540000,ME))):
        gamma=F(287000,ME)+beta
        alpha=F(100000,ME)-F(3,4)*beta
        assert F(52000,ME)<=alpha<=F(100000,ME)<F(143000,ME)
        for i,v in enumerate((
            F(5,2)*gamma+6*s-r-1-(1+F(144000,ME)-f)/2+alpha-x,
            F(3,2)*gamma+4*s-r+f-1,
            gamma+2*s+(1-q+s+F(1600,ME))-1-r/2-alpha-x,
            gamma+4*s-1-2*x,
        )):
            worst[i].append(v)
out=tuple(max(w) for w in worst)
assert tuple(v*2*ME for v in out)==(-3235,-3624,-3929,-244760),out
tax=(F(1000,ME),F(1000,ME),F(0),F(0))
m=max(v+t+F(101,10*ME) for v,t in zip(out,tax))
assert m==-F(6074,10**7), m
print(tuple(v*2*ME for v in out),m)
