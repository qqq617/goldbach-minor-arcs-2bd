#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from math import gcd
q=11;p=(13,17,19);P=p[0]*p[1]*p[2]
tests=integer=0
for d,w0,theta,h in product((5,7,8,9),range(1,5),(1,2,5,19,35,P-19,P-2,P-1),range(-4,16)):
    if w0>=d or gcd(d*theta,P)>1 or gcd(d,q)>1:continue
    x0=-w0*pow(d,-1,q)%q
    u=q*theta-h*P
    lhs=F((theta*w0*pow(d,-1,P))%P,P)+F((h*x0)%q,q)
    rhs=F((u*w0*pow(d,-1,q*P))%(q*P),q*P)
    assert (lhs-rhs).denominator==1
    rr=F(u*w0,d*q*P)-F((u*w0*pow(q*P,-1,d))%d,d)
    assert (rhs-rr).denominator==1
    assert bool(u%q)==bool(h%q)
    if h%q==0:
        tc=theta-h//q*P
        assert tc*q==u and tc and gcd(tc,P)==1
        integer+=1
    tests+=1
sig,B=F('.300185'),F('.2899')
assert 3*sig/4-B==F('-.06476125')
assert sig/4-B/2==F('-.06990375')
print(tests,integer,'signed exact clock phases and integral tests')
